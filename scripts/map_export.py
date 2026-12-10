#!/usr/bin/env python3
"""Map a build 37 23andMe export to UCSC's hg19 GENCODE v19 and GWAS tables."""

import argparse
from collections import Counter, defaultdict
from contextlib import contextmanager
import gzip
import hashlib
import heapq
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory

GWAS_FIELDS = (
    "bin chrom chromStart chromEnd name pubMedID author pubDate journal title trait "
    "initSample replSample region genes riskAllele riskAlFreq pValue pValueDesc "
    "orOrBeta ci95 platform cnv"
).split()


def markers(path):
    with path.open(encoding="utf-8") as source:
        for line in source:
            if line.startswith("#") or not line.strip():
                continue
            marker, chrom, position, call = line.rstrip("\r\n").split("\t")
            yield marker, chrom, int(position), call


def validate_build(path):
    with path.open(encoding="utf-8") as source:
        for line in source:
            if not line.startswith("#"):
                break
            if "reference human assembly build 37 " in line:
                return
    raise ValueError("Expected a 23andMe header identifying reference human assembly build 37")


@contextmanager
def compressed_text(path):
    # Omit the timestamp and filename from the gzip header for repeatable output.
    with path.open("wb") as raw, gzip.GzipFile(
        filename="", fileobj=raw, mode="wb", compresslevel=6, mtime=0
    ) as compressed, io.TextIOWrapper(compressed, encoding="utf-8", newline="\n") as out:
        yield out


def checksum(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def placement(chrom, pos, catalog_chrom, start, end):
    if chrom == "MT" and catalog_chrom == "chrM":
        return "incompatible_mt_reference"
    if f"chr{chrom}" != catalog_chrom:
        return "other_chrom_or_contig"
    if start == pos - 1 and end == pos:
        return "same_base"
    if start <= pos - 1 < end:
        return "interval_contains_base"
    return "different_position"


def map_studies(raw_path, catalog_path, output_path):
    local = {}
    for marker, chrom, pos, call in markers(raw_path):
        if marker.startswith("rs") and marker[2:].isdigit():
            if marker in local:
                raise ValueError(f"Ambiguous duplicate rsID in export: {marker}")
            local[marker] = chrom, pos, call
    counts = Counter()
    colocated = Counter()
    statuses = Counter()
    catalog_chroms = set()
    studies, traits = set(), set()
    total = 0
    with gzip.open(catalog_path, "rt", encoding="utf-8") as source, compressed_text(output_path) as out:
        out.write("\t".join(["local_chrom", "local_pos_1based", "local_call", "coordinate_status", *GWAS_FIELDS]) + "\n")
        for line in source:
            fields = line.rstrip("\n").split("\t")
            if len(fields) != len(GWAS_FIELDS):
                raise ValueError("Unexpected UCSC gwasCatalog schema")
            total += 1
            _, catalog_chrom, start, end, marker = fields[:5]
            catalog_chroms.add(catalog_chrom)
            if marker not in local:
                continue
            chrom, pos, call = local[marker]
            status = placement(chrom, pos, catalog_chrom, int(start), int(end))
            counts[marker] += 1
            statuses[status] += 1
            if status in {"same_base", "interval_contains_base"}:
                colocated[marker] += 1
            studies.add(fields[5])
            traits.add(fields[10])
            out.write(f"{chrom}\t{pos}\t{call}\t{status}\t{line}")
    details = dict(source_rows=total, matched_rows=sum(counts.values()), distinct_matched_rsids=len(counts),
                   matched_rsids_with_colocated_rows=len(colocated), matched_pubmed_ids=len(studies),
                   distinct_trait_strings=len(traits), matched_coordinate_status=dict(statuses),
                   source_contigs=sorted(catalog_chroms))
    return counts, colocated, details


def merge_per_gene(intervals):
    # Take unions across a gene's transcript isoforms. Preserve gaps between
    # disjoint intervals (including gaps between exons of the same gene).
    by_chrom = defaultdict(list)
    for (chrom, gene), blocks in intervals.items():
        blocks.sort()
        left, right = blocks[0]
        for start, end in blocks[1:]:
            if start <= right:
                right = max(right, end)
            else:
                by_chrom[chrom].append((left, right, gene))
                left, right = start, end
        by_chrom[chrom].append((left, right, gene))
    return {chrom: sorted(blocks) for chrom, blocks in by_chrom.items()}


def load_genes(path, needed_chroms):
    transcripts, exons = defaultdict(list), defaultdict(list)
    count = 0
    covered = set()
    with gzip.open(path, "rt", encoding="utf-8") as source:
        for line in source:
            fields = line.rstrip("\n").split("\t")
            if len(fields) != 16:
                raise ValueError("Unexpected UCSC GENCODE genePredExt schema")
            count += 1
            chrom, gene = fields[2], fields[12]
            covered.add(chrom)
            if chrom not in needed_chroms:
                continue
            key = (chrom, gene)
            transcripts[key].append((int(fields[4]), int(fields[5])))
            starts = fields[9].rstrip(",").split(",")
            ends = fields[10].rstrip(",").split(",")
            if len(starts) != len(ends) or len(starts) != int(fields[8]):
                raise ValueError(f"Invalid exon count for {fields[1]}")
            exons[key].extend((int(start), int(end)) for start, end in zip(starts, ends))
    return merge_per_gene(transcripts), merge_per_gene(exons), covered, count


class IntervalSweep:
    """List overlaps for increasing positions on one chromosome."""

    def __init__(self, intervals):
        self.intervals = iter(intervals)
        self.next_block = next(self.intervals, None)
        self.active = []
        self.previous = -1

    def genes_at(self, pos):
        if pos < self.previous:
            raise ValueError("Marker coordinates must be sorted within each chromosome")
        self.previous = pos
        while self.next_block and self.next_block[0] <= pos:
            _, end, gene = self.next_block
            heapq.heappush(self.active, (end, gene))
            self.next_block = next(self.intervals, None)
        while self.active and self.active[0][0] <= pos:
            heapq.heappop(self.active)
        return sorted(gene for _, gene in self.active)


def map_markers(raw_path, genes_path, counts, colocated, output_path):
    # 23andMe uses rCRS for MT. Only an explicit chrMT can be used here.
    needed = {f"chr{chrom}" for _, chrom, _, _ in markers(raw_path)}
    spans, exons, covered, transcript_count = load_genes(genes_path, needed)
    span_scans = {chrom: IntervalSweep(spans.get(chrom, [])) for chrom in needed}
    exon_scans = {chrom: IntervalSweep(exons.get(chrom, [])) for chrom in needed}
    totals, regions, chromosomes = Counter(), Counter(), Counter()
    with compressed_text(output_path) as out:
        out.write("marker_id\tchromosome\tposition_1based\tgenotype\tcall_status\tgene_context"
                  "\ttranscript_span_genes\texon_genes\tgwas_exact_id_rows\tgwas_colocated_rows\n")
        for marker, chrom, pos, call in markers(raw_path):
            ref = f"chr{chrom}"
            genes = span_scans[ref].genes_at(pos - 1)
            exonic = exon_scans[ref].genes_at(pos - 1)
            if ref not in covered:
                region = "chromosome_uncovered"
            elif exonic:
                region = "exonic"
            elif genes:
                region = "transcript_span_only"
            else:
                region = "outside_annotated_transcripts"
            called = call != "--"
            is_rs = marker.startswith("rs") and marker[2:].isdigit()
            totals["rows"] += 1
            totals["rsid_rows"] += is_rs
            totals["called"] += called
            totals["no_call"] += not called
            totals["with_studies"] += marker in counts
            totals["called_with_studies"] += called and marker in counts
            totals["with_colocated_studies"] += marker in colocated
            totals["called_with_colocated_studies"] += called and marker in colocated
            chromosomes[chrom] += 1
            regions[region] += 1
            out.write("\t".join([marker, chrom, str(pos), call, "called" if called else "no_call",
                                 region, ",".join(genes), ",".join(exonic), str(counts[marker]),
                                 str(colocated[marker])]) + "\n")
    return dict(**totals, gene_context=dict(regions), chromosomes=dict(chromosomes),
                gencode_source_transcripts=transcript_count, gencode_source_contigs=sorted(covered))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", type=Path, default=Path("deanome.txt"))
    parser.add_argument("--gencode", type=Path, required=True, help="hg19 wgEncodeGencodeCompV19.txt.gz")
    parser.add_argument("--gwas", type=Path, required=True, help="hg19 gwasCatalog.txt.gz")
    parser.add_argument("--out", type=Path, default=Path("data"))
    args = parser.parse_args()
    validate_build(args.export)
    args.out.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.out) as temp:
        stage = Path(temp)
        counts, colocated, studies = map_studies(args.export, args.gwas, stage / "gwas.tsv.gz")
        summary = map_markers(args.export, args.gencode, counts, colocated, stage / "markers.tsv.gz")
        summary["gwas"] = studies
        summary["sha256"] = {name: checksum(path) for name, path in [
            ("export", args.export), ("wgEncodeGencodeCompV19.txt.gz", args.gencode),
            ("gwasCatalog.txt.gz", args.gwas), ("markers.tsv.gz", stage / "markers.tsv.gz"),
            ("gwas.tsv.gz", stage / "gwas.tsv.gz")]}
        (stage / "summary.json").write_text(json.dumps(summary, sort_keys=True, indent=2) + "\n", encoding="utf-8")
        for name in ("markers.tsv.gz", "gwas.tsv.gz", "summary.json"):
            (stage / name).replace(args.out / name)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Index GRCh37 ClinVar SNVs at the coordinates of a plus-strand 23andMe export.

Usage: python3 scripts/map_clinvar.py /path/to/clinvar_20261208.vcf.gz
The input reference is a public download; this program only reads local files.
"""
import argparse
from collections import Counter, defaultdict
import gzip
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from map_export import checksum, compressed_text, markers


SOURCE_ROOT = "https://ftp.ncbi.nlm.nih.gov/pub/clinvar/vcf_GRCh37/"
SOURCE_SHA256 = "736f9ad658eb013b8798387fe9206a312667e09bc4c6e43096a4a80f5a104cba"
NUCLEOTIDES = set("ACGT")
HEADER = (
    "marker chrom pos_1based call ref alt call_status ref_count alt_count other_count "
    "match_basis clinvar_rsids variation_id variation_url geneinfo "
    "germline_classification germline_review"
).split()


def check_export(path):
    with path.open(encoding="utf-8") as source:
        header = []
        for line in source:
            if not line.startswith("#"):
                break
            header.append(line.lower())
    text = " ".join(header)
    if "assembly build 37" not in text or "plus strand" not in text:
        raise ValueError("Expected a 23andMe export declaring build 37 and plus strand")


def call_counts(call, ref, alt):
    if call == "--":
        return "no_call", ".", ".", "."
    if not 1 <= len(call) <= 2 or set(call) - NUCLEOTIDES:
        return "unsupported_call", ".", ".", "."
    refs, alts = call.count(ref), call.count(alt)
    others = len(call) - refs - alts
    categories = [label for value, label in ((refs, "ref"), (alts, "alt"), (others, "other")) if value]
    return "_and_".join(categories), refs, alts, others


def clinvar_rsids(field):
    if field == ".":
        return []
    values = re.split(r"[|,]", field)
    if not all(value.isdecimal() for value in values):
        raise ValueError(f"Unexpected ClinVar RS field: {field}")
    return ["rs" + value for value in values]


def map_variants(export, source_path, output, source_sha256):
    check_export(export)
    source_hash = checksum(source_path)
    if source_hash != source_sha256:
        raise ValueError(f"Expected VCF SHA-256 {source_sha256}, found {source_hash}")
    loci = defaultdict(list)
    for marker, chromosome, position, call in markers(export):
        loci[(chromosome, position)].append((marker, call))

    stats, call_states, match_types = Counter(), Counter(), Counter()
    local_matched, variant_matched = set(), set()
    source_headers = {}
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as tmp:
        staged = Path(tmp) / output.name
        with gzip.open(source_path, "rt", encoding="utf-8") as vcf, compressed_text(staged) as out:
            for line in vcf:
                if not line.startswith("##"):
                    break
                name, _, value = line.rstrip("\n").partition("=")
                if name in {"##reference", "##fileDate", "##source"}:
                    source_headers[name[2:]] = value
            if source_headers.get("reference") != "GRCh37" or source_headers.get("source") != "ClinVar":
                raise ValueError(f"Expected a GRCh37 ClinVar VCF; got {source_headers}")
            if line.rstrip("\n").split("\t") != "#CHROM POS ID REF ALT QUAL FILTER INFO".split():
                raise ValueError("Unexpected ClinVar VCF schema")

            out.write("\t".join(HEADER) + "\n")
            for line in vcf:
                chrom, pos, var_id, ref, alt, _, _, info = line.rstrip("\n").split("\t")
                stats["source_records"] += 1
                if ref not in NUCLEOTIDES or alt not in NUCLEOTIDES or ref == alt:
                    continue
                stats["source_snv_records"] += 1
                hits = loci.get((chrom, int(pos)))
                if not hits:
                    continue
                attrs = dict(token.split("=", 1) for token in info.split(";") if "=" in token)
                if chrom == "MT" and not attrs.get("CLNHGVS", "").startswith("NC_012920.1:"):
                    stats["skipped_mt_unverified_reference"] += 1
                    continue
                refs = clinvar_rsids(attrs.get("RS", "."))
                for marker, call in hits:
                    if marker.startswith("rs") and refs:
                        if marker not in refs:
                            stats["skipped_rsid_disagreement_pairs"] += 1
                            continue
                        basis = "coordinate_and_rsid"
                    else:
                        basis = "coordinate_only"
                    state, nref, nalt, nother = call_counts(call, ref, alt)
                    local_matched.add(marker)
                    variant_matched.add(var_id)
                    stats["rows"] += 1
                    match_types[basis] += 1
                    call_states[state] += 1
                    row = [marker, chrom, pos, call, ref, alt, state, nref, nalt, nother, basis,
                           ",".join(refs) or ".", var_id, f"https://www.ncbi.nlm.nih.gov/clinvar/variation/{var_id}/",
                           attrs.get("GENEINFO", "."), attrs.get("CLNSIG", "."), attrs.get("CLNREVSTAT", ".")]
                    out.write("\t".join(map(str, row)) + "\n")
        staged.replace(output)
    date = source_headers["fileDate"].replace("-", "")
    return dict(source=SOURCE_ROOT + f"clinvar_{date}.vcf.gz", source_header=source_headers,
                source_sha256=source_hash, export_sha256=checksum(export), output_sha256=checksum(output),
                distinct_markers=len(local_matched), distinct_variation_ids=len(variant_matched),
                counts=dict(stats), call_status=dict(call_states), match_basis=dict(match_types))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vcf", type=Path, help="Downloaded, compressed GRCh37 ClinVar VCF")
    parser.add_argument("--export", type=Path, default=Path("deanome.txt"))
    parser.add_argument("--output", type=Path, default=Path("data/clinvar.tsv.gz"))
    parser.add_argument("--source-sha256", default=SOURCE_SHA256, help="Override only for an intentional release change")
    args = parser.parse_args()
    if args.output.resolve() in {args.vcf.resolve(), args.export.resolve()}:
        parser.error("Choose an output path distinct from the inputs")
    report = map_variants(args.export, args.vcf, args.output, args.source_sha256)
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

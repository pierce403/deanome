#!/usr/bin/env python3
"""Annotate export MT positions on rCRS and cross-check rsIDs against Ensembl."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from map_export import markers, validate_build


def gene_intervals(record):
    if not re.search(r"^VERSION +NC_012920\.1$", record, re.MULTILINE):
        raise ValueError("Expected the revised Cambridge Reference Sequence NC_012920.1")
    intervals = []
    for block in re.split(r"\n(?=     \S)", record):
        if not block.startswith("     gene "):
            continue
        location = block.splitlines()[0].split()[1]
        match = re.fullmatch(r"(?:complement\((\d+)\.\.(\d+)\)|(\d+)\.\.(\d+))", location)
        symbol = re.search(r'/nomenclature="Official Symbol: (MT-[\w-]+) \|', block)
        if not match or not symbol:
            raise ValueError("Unrecognized gene feature or missing HGNC symbol")
        left, right = match.groups()[:2] if match.group(1) else match.groups()[2:]
        intervals.append((int(left), int(right), symbol.group(1)))
    if len({symbol for _, _, symbol in intervals}) != 37 or len(intervals) != 37:
        raise ValueError("Expected 37 distinct genes on the mitochondrial reference")
    return intervals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", type=Path, default=Path("deanome.txt"))
    parser.add_argument("--refseq", required=True, type=Path, help="NC_012920.1 in GenBank format")
    parser.add_argument("--ensembl", required=True, type=Path, help="Ensembl GRCh38 MT region variation JSON")
    parser.add_argument("--out", type=Path, default=Path("data/mitochondrial.tsv"))
    args = parser.parse_args()
    validate_build(args.export)
    intervals = gene_intervals(args.refseq.read_text())
    positions = {}
    for item in json.loads(args.ensembl.read_text()):
        if item["seq_region_name"] != "MT" or item["assembly_name"] != "GRCh38":
            raise ValueError("Unexpected chromosome or assembly in Ensembl MT dataset")
        if item["source"] == "dbSNP":
            if item["id"] in positions:
                raise ValueError(f"Multiple Ensembl MT placements for {item['id']}")
            positions[item["id"]] = item["start"], item["end"]
    if not positions:
        raise ValueError("No dbSNP coordinates in Ensembl MT dataset")
    counts = Counter()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.out.parent) as temp:
        dest = Path(temp) / "mitochondrial.tsv"
        with dest.open("w", encoding="utf-8", newline="\n") as out:
            out.write("marker_id\tchromosome\tposition_1based\tgenotype\tcall_status\taccession"
                      "\tgenes_at_export_position\tens_rsid_check\tens_mt_start_1based\tens_mt_end_1based\n")
            for marker, chrom, pos, call in markers(args.export):
                if chrom != "MT":
                    continue
                if not 1 <= pos <= 16569:
                    raise ValueError(f"MT coordinate out of range for {marker}")
                symbols = [symbol for left, right, symbol in intervals if left <= pos <= right]
                start = end = ""
                if marker in positions:
                    start, end = positions[marker]
                    status = "same_base" if start == end == pos else "different_placement"
                elif marker.startswith("rs"):
                    status = "rsid_absent_from_snapshot"
                else:
                    status = "vendor_id"
                counts[status] += 1
                out.write("\t".join([marker, chrom, str(pos), call, "no_call" if call == "--" else "called",
                                     "NC_012920.1", ",".join(symbols), status, str(start), str(end)]) + "\n")
        dest.replace(args.out)
    print(dict(sorted(counts.items())))


if __name__ == "__main__":
    main()

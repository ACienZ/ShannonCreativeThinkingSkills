import argparse
import csv

parser = argparse.ArgumentParser(description="Select the newest reading by numeric tick.")
parser.add_argument("table")
parser.add_argument("--series", required=True)
parser.add_argument("--passing", action="store_true", help="ignore readings marked bad")
args = parser.parse_args()
with open(args.table, encoding="utf-8") as source:
    rows = (r for r in csv.DictReader(source, delimiter="\t") if r["group"] == args.series)
    if args.passing:
        rows = (r for r in rows if r["status"] == "ok")
    print(max(rows, key=lambda r: int(r["tick"]))["reading"])

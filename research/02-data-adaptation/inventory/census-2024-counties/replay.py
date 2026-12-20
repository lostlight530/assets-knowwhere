"""Validate the sample or independently replay it from official ZIP bytes."""
import argparse
import csv
import hashlib
import io
import json
from decimal import Decimal
from pathlib import Path
import re
import sys
import zipfile

HERE = Path(__file__).resolve().parent
FIELDS = ("USPS", "GEOID", "ANSICODE", "NAME", "ALAND", "AWATER",
          "ALAND_SQMI", "AWATER_SQMI", "INTPTLAT", "INTPTLONG")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_table(raw):
    data = csv.reader(io.StringIO(raw.decode("utf-8")), delimiter="\t")
    if tuple(x.rstrip(" ") for x in next(data, ())) != FIELDS:
        raise ValueError("Unexpected Census headers")
    rows = {}
    for cols in data:
        if len(cols) != len(FIELDS):
            raise ValueError("Unexpected field count")
        row = dict(zip(FIELDS, (x.rstrip(" ") for x in cols)))
        key = row["GEOID"]
        if (not re.fullmatch(r"[0-9]{5}", key) or key in rows
                or not re.fullmatch(r"[A-Z]{2}", row["USPS"]) or not row["NAME"]):
            raise ValueError("Invalid or duplicate geographic identity")
        if any(not re.fullmatch(r"[0-9]+", row[k]) for k in ("ALAND", "AWATER")):
            raise ValueError("Invalid area value")
        for field, bound in (("INTPTLAT", 90), ("INTPTLONG", 180)):
            value = Decimal(row[field])
            if not value.is_finite() or abs(value) > bound:
                raise ValueError("Invalid representative-point coordinates")
        rows[key] = row
    return rows


def select(rows, count):
    ranking = sorted(rows, key=lambda k: (sha(k.encode("ascii")), k))
    return {k: rows[k] for k in sorted(ranking[:count])}


def encode_table(rows):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows.values())
    return out.getvalue().encode("utf-8")


def read_zip(path, meta):
    archive = path.read_bytes()
    if len(archive) != meta["source_zip_bytes"] or sha(archive) != meta["source_zip_sha256"]:
        raise ValueError("Unexpected original ZIP")
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        if z.namelist() != [meta["source_member"]]:
            raise ValueError("Unexpected ZIP member identity")
        raw = z.read(meta["source_member"])
    if len(raw) != meta["source_member_bytes"] or sha(raw) != meta["source_member_sha256"]:
        raise ValueError("Unexpected original text bytes")
    return read_table(raw)


def project(rows, source):
    for key, row in rows.items():
        yield {
            "asset_id": "us-census-county-2024-" + key,
            "title": f'{row["NAME"]}, {row["USPS"]} — Census Gazetteer 2024',
            "text": (
                f'2024 county-level GEOID {key}; land {row["ALAND"]} m², water '
                f'{row["AWATER"]} m²; representative point {row["INTPTLAT"]}, {row["INTPTLONG"]}. '
                f'2024 年县级标识 {key}；陆地 {row["ALAND"]} 平方米，水域 '
                f'{row["AWATER"]} 平方米；点坐标是代表点，不是边界'
            ),
            "source": source,
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-zip", type=Path, help="Already downloaded official archive")
    parser.add_argument("--emit-json", action="store_true", help="Print derived records, without importing")
    args = parser.parse_args()
    meta = json.loads((HERE / "provenance.json").read_text(encoding="utf-8"))
    sample = (HERE / "counties-128.tsv").read_bytes()
    rows = read_table(sample)
    if (len(rows) != meta["sample_rows"] or sha(sample) != meta["sample_sha256"]
            or list(rows) != sorted(rows) or encode_table(rows) != sample
            or sha("".join(k + "\n" for k in rows).encode("ascii")) != meta["geoid_list_sha256"]):
        raise ValueError("Retained sample failed verification")
    if args.source_zip:
        all_rows = read_zip(args.source_zip, meta)
        if len(all_rows) != meta["source_rows"] or encode_table(select(all_rows, 128)) != sample:
            raise ValueError("Source replay differs from retained sample")
    if args.emit_json:
        json.dump(list(project(rows, meta["source_zip_url"])), sys.stdout, ensure_ascii=False, indent=2)
        print()
    else:
        print(json.dumps({"rows": len(rows), "source_replayed": bool(args.source_zip),
                          "store_or_remote_write": "NOT_EXECUTED"}))


if __name__ == "__main__":
    main()

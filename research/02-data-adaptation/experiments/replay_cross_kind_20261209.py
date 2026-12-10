"""Replay the exact-string cross-kind SPDX join with two pinned local input files."""
import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

PIN = {
    "licenses": "47d1cc681abe31166b342b6cc4aab13a6ba8ea5c48794697fe3bf8b1dbaf509a",
    "exceptions": "59ee7c150de521d635cbf9367b8cf543b8da6781ea3ac1c073d305524f84ada2",
}


def load(path, kind):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != PIN[kind]:
        raise ValueError("input digest mismatch: " + kind)
    return json.loads(raw)[kind]


def index(rows, id_field):
    out = defaultdict(set)
    occurrences = 0
    for row in rows:
        for url in row.get("seeAlso", []):
            out[url].add(row[id_field])
            occurrences += 1
    return out, occurrences


def replay(licenses, exceptions):
    l, ln = index(licenses, "licenseId")
    e, en = index(exceptions, "licenseExceptionId")
    common = sorted(l.keys() & e.keys())
    counts = (len(licenses), len(exceptions), ln, en, len(l), len(e), len(common), len(l.keys() | e.keys()))
    assert counts == (740, 86, 997, 128, 910, 124, 4, 1030), counts
    assert all(len(l[u]) == len(e[u]) == 1 for u in common)
    return {"counts": counts, "intersection": [
        {"url": u, "license_ids": sorted(l[u]), "exception_ids": sorted(e[u])} for u in common
    ]}


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("licenses", type=Path)
    p.add_argument("exceptions", type=Path)
    args = p.parse_args()
    print(json.dumps(replay(load(args.licenses, "licenses"), load(args.exceptions, "exceptions")), indent=2))

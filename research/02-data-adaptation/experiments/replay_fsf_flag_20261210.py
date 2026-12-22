"""Replay SPDX 3.29.0 isFsfLibre three-state counts from a pinned source file."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

EXPECTED_SHA256 = "47d1cc681abe31166b342b6cc4aab13a6ba8ea5c48794697fe3bf8b1dbaf509a"
EXPECTED_ALL = {True: 127, False: 20, "missing": 593}
EXPECTED_ACTIVE = {True: 109, False: 20, "missing": 579}
EXPECTED_DEPRECATED = {True: 18, False: 0, "missing": 14}


def counts(rows: list[dict]) -> Counter:
    # Seed explicit zeros so a Counter compares correctly with a three-state dict.
    output = Counter({True: 0, False: 0, "missing": 0})
    output.update(row["isFsfLibre"] if "isFsfLibre" in row else "missing" for row in rows)
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("licenses_json", type=Path)
    args = parser.parse_args()

    raw = args.licenses_json.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == EXPECTED_SHA256, f"unexpected source digest: {digest}"

    rows = json.loads(raw)["licenses"]
    active = [row for row in rows if not row["isDeprecatedLicenseId"]]
    deprecated = [row for row in rows if row["isDeprecatedLicenseId"]]

    assert len(rows) == 740
    assert len({row["licenseId"] for row in rows}) == 740
    assert counts(rows) == EXPECTED_ALL
    assert len(active) == 708
    assert counts(active) == EXPECTED_ACTIVE
    assert len(deprecated) == 32
    assert counts(deprecated) == EXPECTED_DEPRECATED

    print("all_rows", dict(counts(rows)))
    print("nondeprecated_rows", dict(counts(active)))
    print("deprecated_rows_removed", dict(counts(deprecated)))
    print("status=PASS")


if __name__ == "__main__":
    main()

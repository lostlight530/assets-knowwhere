"""Offline consumer-side fixture replay, not a vendor adapter."""
import json
import re
from pathlib import Path

FIXTURES = Path(__file__).resolve().parents[1] / "materials" / "2026-12-05.json"


def stitch(shards):
    if not shards or any(s["count"] != len(shards) for s in shards):
        return {"error": "inventory"}
    if sorted(s["index"] for s in shards) != list(range(len(shards))):
        return {"error": "inventory"}
    out = ""
    for shard in sorted(shards, key=lambda s: (s["offset"], s["index"])):
        offset, text = shard["offset"], shard["text"]
        if not text.isascii() and text:
            return {"error": "ascii"}
        if offset < 0 or offset > len(out):
            return {"error": "gap"}
        overlap = min(len(text), len(out) - offset)
        if out[offset:offset + overlap] != text[:overlap]:
            return {"error": "overlap"}
        out += text[overlap:]
    return out


def prefix(successes):
    return next((i for i, ok in enumerate(successes) if not ok), len(successes))


def page_index(value):
    page = value["ref"].get("page", "0")
    if not isinstance(page, str) or not re.fullmatch(r"0|[1-9][0-9]*", page):
        return {"error": "page"}
    index = int(page)
    return index if index < value["count"] else {"error": "page"}


def identity(value):
    expected, actual = value["expected"], value["actual"]
    return len(expected) == len(actual) == 4 and all(
        isinstance(a, str) and bool(a) and a == b for a, b in zip(expected, actual)
    )


def calculate(operation, value):
    return {"stitch": stitch, "prefix": prefix, "page": page_index, "identity": identity}[operation](value)


def replay():
    data = json.loads(FIXTURES.read_text(encoding="utf-8"))
    cases = data["fixture_execution"]["fixtures"]
    results = []
    for case in cases:
        actual = calculate(case["operation"], case["input"])
        results.append({"id": case["id"], "operation": case["operation"],
                        "expected": case["expected"], "actual": actual,
                        "matched": actual == case["expected"] == case["independent_js_result"]})
    return results


if __name__ == "__main__":
    results = replay()
    print(json.dumps({"cases": len(results), "matched": sum(r["matched"] for r in results),
                      "results": results, "live_service": "NOT_EXECUTED"}, indent=2))
    raise SystemExit(0 if all(r["matched"] for r in results) else 1)

"""Local-only CLI; no network client is bundled."""
import argparse
import csv
import json
import sys

from .bridge import BridgeError, export, publish, query, sdk_plan, prepare_native


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    p = commands.add_parser("export", help="stage allowlisted release documents locally")
    for flag in ("atlas", "output", "version"):
        p.add_argument("--"+flag, required=True)
    p = commands.add_parser("publish", help="publish to a local REPLAY store only (no network)")
    for flag in ("bundle", "store", "namespace"):
        p.add_argument("--"+flag, required=True)
    p = commands.add_parser("query", help="query current or historical local replay data")
    for flag in ("store", "namespace"):
        p.add_argument("--"+flag, required=True)
    p.add_argument("terms")
    p.add_argument("--release")
    p.add_argument("--limit", type=int, default=10)
    p = commands.add_parser("sdk-plan", help="generate (never execute) a reviewed Knowhere SDK plan")
    p.add_argument("--bundle", required=True)
    p.add_argument("--namespace", required=True)
    p.add_argument("--entry", action="append", required=True)
    p = commands.add_parser("prepare-native", help="prepare selected verified cards in shared SQLite store")
    for flag in ("bundle", "db", "namespace"):
        p.add_argument("--"+flag, required=True)
    p.add_argument("--entry", action="append", required=True)
    a = parser.parse_args()
    try:
        if a.action == "export":
            m = export(a.atlas, a.output, a.version)
            result = {k:m[k] for k in ("schema","version","release_id","document_count")}
        elif a.action == "publish":
            result = {"mode":"LOCAL_REPLAY","release_id":publish(a.bundle,a.store,a.namespace)}
        elif a.action == "prepare-native":
            from .assets import AssetStore
            result = prepare_native(a.bundle, AssetStore(a.db, create=True), a.namespace, a.entry)
        elif a.action == "sdk-plan":
            result = sdk_plan(a.bundle,a.namespace,a.entry)
        else:
            result = {"mode":"LOCAL_REPLAY","results":query(a.store,a.namespace,a.terms,a.release,a.limit)}
    except (BridgeError, csv.Error, OSError, ValueError) as exc:
        print(f"assets-knowwhere atlas: {exc}",file=sys.stderr)
        return 2
    print(json.dumps(result,ensure_ascii=True,indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

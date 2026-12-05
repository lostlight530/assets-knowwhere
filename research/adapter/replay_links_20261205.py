"""Explicit offline SPDX seeAlso research replay; not a runtime adapter."""
import argparse
import json
import re
from pathlib import Path

def index(data, kind):
    field, key = ("licenses", "licenseId") if kind == "license" else ("exceptions", "licenseExceptionId")
    out = {}
    for row in data[field]:
        ident = row[key]
        links = row.get("seeAlso")
        if not isinstance(ident, str) or ident in out or not isinstance(links, list) or not all(isinstance(x, str) for x in links):
            raise ValueError("invalid typed ID or links")
        out[ident] = links
    return out

def measure(rows):
    owners, authorities = {}, set()
    schemes = dict(http=0, https=0, other=0)
    occurrences = repeats = empty = 0
    for ident, links in rows.items():
        empty += not links
        occurrences += len(links)
        repeats += len(links) - len(set(links))
        for link in links:
            owners.setdefault(link, set()).add(ident)
            m = re.match(r"^(https?)://([^/?#]+)(?:[/?#]|$)", link, re.I)
            if m:
                schemes[m[1].lower()] += 1
                authorities.add(m[2].lower())
            else:
                schemes["other"] += 1
    return dict(records=len(rows), records_empty_links=empty, link_occurrences=occurrences,
                distinct_exact_links=len(owners), repeated_within_record=repeats,
                links_shared_by_multiple_ids=sum(len(v)>1 for v in owners.values()),
                distinct_http_authorities=len(authorities), scheme_counts=schemes)

def compare(old, new):
    common = old.keys() & new.keys()
    ordered = membership = only = added = removed = 0
    for ident in common:
        a, b = old[ident], new[ident]
        diff = a != b
        plus, minus = set(b)-set(a), set(a)-set(b)
        ordered += diff
        membership += bool(plus or minus)
        only += bool(diff and not plus and not minus)
        added += len(plus)
        removed += len(minus)
    return dict(common=len(common), changed_order_sensitive=ordered, changed_membership=membership,
                order_or_multiplicity_only=only, added_exact_links_on_common_ids=added,
                removed_exact_links_on_common_ids=removed)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--kind", choices=("license","exception"), required=True)
    p.add_argument("--old", type=Path, required=True)
    p.add_argument("--new", type=Path, required=True)
    a = p.parse_args()
    old, new = (index(json.loads(f.read_text(encoding="utf-8")), a.kind) for f in (a.old,a.new))
    print(json.dumps(dict(old=measure(old), new=measure(new), comparison=compare(old,new)), indent=2))

if __name__ == "__main__":
    main()

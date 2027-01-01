# Build and verification scripts / 构建与验证入口

| Existing owner | Responsibility |
|---|---|
| [maintain.py](maintain.py) | Local tests, explicit source ZIP link preflight, source manifest, generated site and discovery verification |
| [build_release.py](build_release.py) | Deterministic offline wheel / explicit allowlisted source ZIP; caller-selected external output directory |
| [build_site.py](build_site.py) and [site.css](site.css) | Authoritative static site builder and stylesheet; generated docs/ is downstream output; the bilingual overview uses native HTML disclosures and a local revision diagram, without runtime JavaScript |
| [discovery.py](discovery.py) | Local product discovery representation and publisher-origin predicates |
| [check_ui.py](check_ui.py) | Optional browser checks, not accessibility certification |
| [geo_ledger.py](geo_ledger.py), [observe.py](observe.py) | Operator-run observation ledger and separate legacy JSONL compatibility interface |

The [maintenance contract](../contracts/maintenance.md) is authoritative. Use approved isolated inputs and output paths, do not treat a tool entrypoint as external execution authorization, and keep credentials, private observations and temporary artifacts outside tracked source. Scripts change only on a reviewed contract/implementation need. Keep the source ZIP allowlist unchanged; this README is Git-only.

中文：脚本归属构建、验证与显式操作者观测，生成产物从权威源重建，私有数据及临时结果不入仓

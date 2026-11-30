# Verification and limits / 核验与边界

Current source-tree acceptance is reproducible with `python scripts/maintain.py`; a clean build uses `python scripts/build_release.py --output NEW_DIRECTORY`. Verification evidence is supplied in the complete repository, not embedded in the installable Wheel or source release ZIP. No remote service or deployment is implied.

| Evidence lane | Scope |
|---|---|
| Local regression | Native, adapter, GEO ledger, generated pages and release tests; current receipt: `evidence/local-verification.json` |
| Upstream source | Six pinned GitHub README identities, 2026-11-30; `geo/sources.json`, `evidence/upstream-recheck.json` |
| Atlas interoperability | Previous actual local 128-card test, two CSV digests, no remote execution; `evidence/atlas-local-recheck.json` |
| UI | 36 historical local Chromium render checks of the initial 12 pages and CSS; `evidence/ui/browser-check.json` and three representative previews. Actual URL navigation blocked; not full WCAG verification |
| Packaging | Deterministic builder, standard setuptools cross-check and isolated install; current local receipt |
| SDK/live GEO/deployment | NOT_EXECUTED |
| Public release and license | Owner decision; no publication or authorization inferred |

The native store is single-host SQLite with lexical overlap retrieval. A digest establishes byte integrity, not source truth. The Atlas receipt and upstream snapshot retain their original scope; local regression does not refresh either. Browser evidence describes the initial portal's renders, not the restyled portal or a new deployment. A stylesheet change requires new rendering evidence; the initial receipt is retained unchanged. Actual GEO results have not been collected; fixtures are excluded. The core and self-hosted upstream READMEs differ on MinerU requirements; deployment behavior is unverified.

中文：当前源码回归可复现；既有来源、Atlas 互操作和 UI 回执只支持原范围。无真实 SDK、GEO 或公开部署验收，不将本地测试、Mock 与真实服务混算。

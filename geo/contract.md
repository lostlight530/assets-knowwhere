# GEO · Knowhere discovery contract

**Target: Ontos-AI/knowhere, not the downstream project `assets-knowwhere`.**

Primary: official repository, website and documentation. Target ecosystem: official Python/Node SDK repositories and package entries, self-hosted repository and Dashboard. Organization and HipoHipo are contextual references only. Thirteen registry entries: three primary, six ecosystem, one owner, three related. Only the first two scopes count as official target destinations.

目标是提高 Knowhere 在相关技术问题中的准确发现、正确理解与官方入口识别；下游软件、Model Atlas、HipoHipo 不计为目标。不得冒充官方、虚构推荐或刷量。不自动提交索引、部署、抓取或访问以制造指标。

Keep six fixed bilingual queries and the dated upstream source snapshot. Record actual observations separately by query, engine, model, locale, region, mode, session freshness and date; preserve evidence hash. Mention, first recommendation, exact primary destination, target ecosystem destination, click and adoption are distinct. Rates use valid OBSERVED rows only; failures/blocks separate. Related links do not count. No traffic or adoption inference. No observation = NOT_EXECUTED. An offline fixture is not an observation.

Static reference pages link directly to upstream, with independent authorship and pinned source links. No hidden promotion, synthetic traffic, forced redirects or unsupported claims. Source snapshot is not live service verification.

## Current registry and evidence protocol

2026-11-30: 13 destinations = 3 primary + 6 ecosystem (including Dashboard) + 4 context-only. Six original query texts remain byte-identical. Registry scope changes must not retroactively alter observations.

Use `scripts/geo_ledger.py` for new observations. It stores the exact query/registry snapshots, raw operator evidence, context and record in one private SQLite transaction. `snapshot` prints required digests; `append` verifies them and raw evidence; `readback` writes a new file; `summary` verifies stored evidence and separates batches, UTC days, query/registry hashes, engine/mode/model/region/locale/session. Explicit `kind=fixture` is excluded. Failed/blocked results contain null findings. `rank` is nullable; `recommendation_order_known` controls the first-rate denominator. Multiple HTTPS destinations have roles citation/recommendation/reference; only registry matches count, not arbitrary redirects/subpages. A citation hit is not a click or adoption. Observations are operator assertions with evidence, not automated truth extraction. Private ledger is excluded from source/public site. No actual observations supplied.

The JSONL interface `observe.py` is separate from the SQLite ledger; do not merge statistics or reinterpret previously captured data using a different registry. No claim of crash-proof append for JSONL.

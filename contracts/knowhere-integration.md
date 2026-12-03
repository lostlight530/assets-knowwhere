# Knowhere interoperability / Knowhere 互操作

**Status / 状态:** source/documentation-based mapping and prior local replay; real service acceptance NOT_EXECUTED / 源码与文档映射、本地历史回放，不代表真实服务验收

This area develops useful interoperability with the upstream Knowhere product: interface analysis, technical guidance, explicit composition and reproducible integration examples. The [native runtime](runtime.md) and [data adapter](independence.md) retain their own identities and lifecycles. Knowhere is an optional remote retrieval projection.

Verified integration findings can support [GEO technical references](../geo/contract.md); discovery feedback can identify unclear documentation or adoption barriers. Official source evidence, local/mock tests and actual service execution remain distinct.

中文：本区域围绕 Knowhere 真实接口、接入分析及应用案例维护互操作能力；技术研究成果支撑 GEO，信息发现反馈帮助识别接入障碍；原生资产及数据适配保持独立

## Existing-document query / 已有文档查询

`knowledge_assets.sdk.query_existing` accepts a caller-authorized client, namespace, query and explicit document IDs; it limits retrieval scope and disables agentic retrieval in its request. `connect_explicit` selects the official endpoint and reviewed Python SDK source version 2.2.1, with `max_retries=0`. Caller-provided clients retain their own endpoint, timeout and retry policy.

`composition.project` returns a reviewable text plan for one local revision. `query_bound` verifies pinned local revisions and sends only explicitly supplied remote IDs, retaining local citations separately from remote responses. Bindings are operator assertions, not verified remote equivalence; no fallback or implicit upload.

中文：客户端、命名空间和文档 ID 必须明确提供；查询可能消耗额度并产生远端状态变化，执行前需授权；本地引用与远端证据分账，计划、绑定与实际发布分别判断

## Reviewable SDK plan / 待审核 SDK 计划

The [official SDK](https://github.com/Ontos-AI/knowhere-python-sdk) documents the following request mapping; [format documentation](https://github.com/Ontos-AI/knowhere#supported-formats) lists Markdown input. `sdk-plan` generates data only: no SDK import, key discovery, network request or upload.

| Plan / 计划字段 | Mapping and boundary / 映射与边界 |
|---|---|
| `documents[].create` | Keywords for `client.jobs.create` / 文件任务创建参数 |
| `documents[].upload_file` | Resolve within the reviewed bundle, verify card SHA-256, then supply `file=Path(...)` to `jobs.upload` / 包内解析并核对摘要后才可上传 |
| Returned `job.job_id` | Record before considering retry; use `jobs.wait(job.job_id)` / 先保留任务回执，再等待并核对结果 |
| Terminal `document_id` | `documents.get(document_id)` checks readback, not equality with a local revision / 文档回读不证明版本等价 |
| `query` | Keywords for `retrieval.query`; inspect grounded evidence and source identity / 核对检索证据与来源 |
| `receipt_fields` | Separate entry, job/document, namespace, release and digest receipt / 条目、任务、文档、命名空间、发布包与摘要另存回执 |

Select distinct entries explicitly. A release-specific namespace combines the caller's prefix and the first 16 release-digest characters; verify namespace rules and collision risks at the actual instance. Preserve old releases/mappings for historical citations. Reconcile ambiguous outcomes against receipts before retrying; do not create duplicate jobs. A multi-document release is not ready until all expected documents are queryable with correct provenance.

中文：上传回执不等于发布成功；不同发布包不共用未经核对的身份；端点、权限、凭据、保留策略、配额和许可由操作者负责，不由本包推定

## Source-backed pitfalls / 源码接入边界

Use the pinned [capability catalog](../geo/capabilities.json) and [source registry](../geo/sources.json), reviewed 2026-12-01: six heads/README identities were unchanged at that review; 92 selected files retrieved and key paths inspected, not every source line. A later main-repository deployment delta is described separately in [verification](../research/verification.md#later-upstream-delta--后续上游差异); the pinned catalog is not a continuously current HEAD assertion. Python 2.2.1 and Node 3.0.0 are source metadata, not installed/published-package acceptance.

| Boundary / 边界 | Current interpretation / 当前解释 |
|---|---|
| Ingestion / 入库 | ADR 0031 replaces public split completion: initial `done` / `job.completed` includes initial body and searchable index; later enrichment is demand-driven / 初次完成与按需增强分开；旧提案的 Python `wait_for` 不是已实现接口 |
| Language surfaces / 语言接口 | Node local read/outline/grep, parsed storage and snapshots are distinct from Python query types / 不把 Node 类型与版本字段直接套入 Python |
| Document scope / 文档范围 | Node `knowledge.search({localDocumentIds})` maps local identities, not remote allowlists; use low-level `includeDocumentIds` / `include_document_ids` / 本封装发送后者 |
| Version identity / 版本身份 | `snapshotId`, `jobResultId`, `documentId` and local revision digest differ; readable core is not a full archive commit / 当前回读不能认证历史远端快照 |
| MCP | Backend remote HTTP corpus tools and Node local stdio MCP are distinct / 本仓不实现或安装任何一类服务 |
| Side effects / 副作用 | Query may update activity or queue enhancement; reviewed SDK defaults to five retries / 查询不是零副作用；辅助连接函数关闭重试，外部客户端自行负责 |
| Deployment / 部署 | Core MinerU defaults and self-hosted README disagree; combined image chooses API/Dashboard refs independently / 实例验收需镜像 digest 与组件标签，不能靠 `main` 或 `latest` 推断 |

## Evidence and execution gate / 证据与执行边界

- Prior offline replay establishes only its recorded export/citation/version scope. See [verification](../research/verification.md); no real SDK/service acceptance is inferred / 历史本地结果不扩为远端验收
- Live acceptance requires an authorized service, actual configuration, scoped inputs, receipts and query evidence / 真实验收以授权服务、实际配置、输入、回执及查询证据为准
- Current Atlas projection is source identity only: no experiment report, checkpoint or execution log. Future measured summaries need independent evidence IDs, report digests, run dates, exact configurations and measured scope / 不混同来源检查与运行证据
- Missing retrieval is not proof of absence; parsing is not successful training; local lexical replay is not remote retrieval benchmarking / 不扩大指标与结论
- No automatic credentials, ingestion, publication or backend fallback. An actual external transfer requires rights, destination, permission and quota review / 外部动作不因存在计划或文档自动获准

## Current technical increment / 当前技术增量

[2026-12-02 source delta](../research/integration/2026-12-02.md) covers v1.2.75 lexical cleanup and lease recovery. Area 05 may reference these findings for requirements and lifecycle trade-offs.

[2026-12-03 scope and serialization review](../research/integration/2026-12-03.md) distinguishes omitted, empty and explicit scope; the local wrapper intentionally requires a nonempty allowlist. The review does not change the API or claim service acceptance.

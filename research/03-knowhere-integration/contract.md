# Knowhere interoperability / Knowhere 互操作

**Status / 状态:** source/documentation-based mapping and prior local replay; real service acceptance NOT_EXECUTED / 源码与文档映射、本地历史回放，不代表真实服务验收

This area develops useful interoperability with the upstream Knowhere product: interface analysis, technical guidance, explicit composition and reproducible integration examples. The [native runtime](../01-native-knowledge/contract.md) and [data adapter](../02-data-adaptation/contract.md) retain their own identities and lifecycles. Knowhere is an optional remote retrieval projection.

Verified integration findings can support [GEO technical references](../04-generative-engine-optimization/contract.md); discovery feedback can identify unclear documentation or adoption barriers. Official source evidence, local/mock tests and actual service execution remain distinct.

## Existing-document query / 已有文档查询

`knowledge_assets.sdk.query_existing` accepts a caller-authorized client, namespace, query and explicit document IDs; it limits retrieval scope and disables agentic retrieval in its request. `connect_explicit` selects the official endpoint and reviewed Python SDK source version 2.2.1, with `max_retries=0`. Caller-provided clients retain their own endpoint, timeout and retry policy.

`composition.project` returns a reviewable text plan for one local revision. `query_bound` verifies pinned local revisions and sends only explicitly supplied remote IDs, retaining local citations separately from remote responses. Bindings are operator assertions, not verified remote equivalence; no fallback or implicit upload.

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

## Source-backed pitfalls / 源码接入边界

Use the pinned [capability catalog](../04-generative-engine-optimization/registry/capabilities.json) and [source registry](../04-generative-engine-optimization/registry/sources.json), reviewed 2026-12-01: six heads/README identities were unchanged at that review; 92 selected files retrieved and key paths inspected, not every source line. A later main-repository deployment delta is described in [December 1 research](analysis/2026-12-01.md); the pinned catalog is not a continuously current HEAD assertion. Python 2.2.1 and Node 3.0.0 are source metadata, not installed/published-package acceptance.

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

- Prior offline replay establishes only its recorded export/citation/version scope. See [verification](../verification.md); no real SDK/service acceptance is inferred / 历史本地结果不扩为远端验收
- Live acceptance requires an authorized service, actual configuration, scoped inputs, receipts and query evidence / 真实验收以授权服务、实际配置、输入、回执及查询证据为准
- Current Atlas projection is source identity only: no experiment report, checkpoint or execution log. Future measured summaries need independent evidence IDs, report digests, run dates, exact configurations and measured scope / 不混同来源检查与运行证据
- Missing retrieval is not proof of absence; parsing is not successful training; local lexical replay is not remote retrieval benchmarking / 不扩大指标与结论
- No automatic credentials, ingestion, publication or backend fallback. An actual external transfer requires rights, destination, permission and quota review / 外部动作不因存在计划或文档自动获准

## Research / 科研

[2026-12-02 source delta](analysis/2026-12-02.md) covers v1.2.75 lexical cleanup and lease recovery. Area 05 may reference these findings for requirements and lifecycle trade-offs.

[2026-12-03 scope and serialization review](analysis/2026-12-03.md) distinguishes omitted, empty and explicit scope; the local wrapper intentionally requires a nonempty allowlist. The review does not change the API or claim service acceptance.

[December 4](analysis/2026-12-04.md) · [December 5](analysis/2026-12-05.md) · [December 22 vector-availability study](https://github.com/lostlight530/assets-knowwhere/blob/main/research/03-knowhere-integration/analysis/2026-12-22.md) · [December 22 evidence](https://github.com/lostlight530/assets-knowwhere/blob/main/research/03-knowhere-integration/evidence/2026-12-22-evidence.json) · [All dated evidence](README.md#dated-evidence-index)

## Knowledge and evidence / 知识与证据

Professional research: Pinned upstream source, interface changes, runtime interpretation and separately scoped execution evidence. Human knowledge: Technical mechanisms, interface semantics, lifecycle and worked use cases. The human layer offers complete explanation in each language; the professional layer preserves evidence and methodological depth according to its own question

专业科研：固定上游源码、接口变化、运行机制及有边界的执行证据；人类知识：技术机制、接口语义、资源生命周期与实际用例；人类层以中英文分别完整表达，科研层按自己的研究问题保留证据与方法深度

## Record cadence / 记录周期

Daily / 日度: `analysis`, `evidence`, `content` — one corresponding record per logical date in each named directory / 每个所列目录每个逻辑日一份对应记录

As needed / 按需: [December 21–30](https://github.com/lostlight530/assets-knowwhere/blob/main/research/03-knowhere-integration/experiments/cycle-2026-12-21--2026-12-30.md) · [December 11–20](https://github.com/lostlight530/assets-knowwhere/blob/main/research/03-knowhere-integration/experiments/cycle-2026-12-11--2026-12-20.md) · [December 1–10](https://github.com/lostlight530/assets-knowwhere/blob/main/research/03-knowhere-integration/experiments/cycle-2026-12-01--2026-12-10.md) — one active record per ten-day cycle; historic replay assets and receipts retain their own identity / 十天每类只维护一份周期记录；历史脚本与回执保留，不重复计数

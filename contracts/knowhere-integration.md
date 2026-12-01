# Knowhere integration contract / 接入合同

**Status: documentation-based request mapping; local replay verified; service
execution NOT_EXECUTED.** Model Atlas is an independent product and the
canonical holder of versioned model source and experiment records. Knowhere is
an optional retrieval projection, not the canonical store, execution runner,
or authority on the Atlas release state.

## Public API surface

The [official Python SDK](https://github.com/Ontos-AI/knowhere-python-sdk)
documents file job creation, presigned upload, terminal job wait, document
lifecycle and retrieval. [Knowhere format documentation](https://github.com/Ontos-AI/knowhere#supported-formats)
lists Markdown as an input format. A selected entry in `sdk-plan` maps as follows:

| Plan field | Documented SDK call / usage |
|---|---|
| `documents[].create` | Pass as keyword arguments to `client.jobs.create` |
| `documents[].upload_file` | Resolve against the reviewed bundle and check the card SHA-256; pass as `file` to `client.jobs.upload(job, file=Path(...))` |
| returned `job.job_id` | Record it before retrying. Await via `client.jobs.wait(job.job_id)` |
| terminal `document_id` | Confirm successful result and usable document readback with `client.documents.get(document_id)` |
| `query` | Pass as keyword arguments to `client.retrieval.query`; inspect grounded evidence, referenced chunks and source identity |
| `receipt_fields` | Persist Atlas entry, job/document IDs, namespace, release ID and original digest in a separate receipt |

The plan scopes uploads to selected entry IDs only and derives a different
namespace per release from a user-selected prefix and the first 16 digest
characters. Check namespace rules and prevent prefix collisions at the target
instance before any real use. Keep the old release and mapping for citation
readback. Reconcile ambiguous job outcomes against actual receipts before
retrying; do not create duplicate jobs or claim an upload receipt alone proves
that documents are published. Do not mark a multi-document release ready until
all expected documents are queryable with the expected provenance. Root
ownership, environment, endpoint, quota, permissions, credentials and license
review are operator responsibilities and are not decided by this package.

## Acceptance gate / 验收边界

- The offline loop proves export integrity, stable local citations, version
  separation, and the absence of implicit external transfer
- A real pilot, if later authorized, should start with two approved cards in
  a dedicated namespace and capture SDK version, target, exact receipts, query
  evidence, nonmatching results and prior-release citation readback
- The local corpus is **source-identity only**. No experiment report, checkpoint,
  or execution log is ingested. An eventual measured evidence lane should
  publish a separately reviewed summary tied to its own immutable evidence ID,
  report hash, run date, exact configuration and measured scope; link it to
  the Atlas release without merging `SOURCE_IDENTITY_CHECKED` and
  `RUNTIME_VERIFIED` or using a model card as the proof of a successful run
- A missing result is not a verified negative; a parsing success is not a model
  training success; a lexical replay is not a remote retrieval benchmark
- Catalog CLI SDK plan only: no API keys, network calls or publication. Optional query library below.

## 中文完整合同

**状态：请求映射依据官方文档，本地回放已验证，真实服务未执行（NOT_EXECUTED）**；Model Atlas 是独立产品，也是带版本的模型来源和实验记录的正式保管方；Knowhere 是可选的检索副本，不是正式记录库、运行器或 Atlas 发布状态的裁决方

### 公开 API 映射

[官方 Python SDK](https://github.com/Ontos-AI/knowhere-python-sdk) 文档描述了文件任务创建、预签名上传、等待任务结束、文档生命周期及检索接口；[Knowhere 格式说明](https://github.com/Ontos-AI/knowhere#supported-formats)列出 Markdown 为支持的输入格式；`sdk-plan` 中所选条目的映射：

| 计划字段 | 官方 SDK 调用或用法 |
|---|---|
| `documents[].create` | 作为关键字参数传给 `client.jobs.create` |
| `documents[].upload_file` | 从已审核的导出包解析此路径，核对卡片 SHA-256，再作为 `file` 传给 `client.jobs.upload(job, file=Path(...))` |
| 返回的 `job.job_id` | 重试前先记录；用 `client.jobs.wait(job.job_id)` 等待 |
| 终态的 `document_id` | 核对结果成功，并用 `client.documents.get(document_id)` 回读文档可用性 |
| `query` | 作为关键字参数传给 `client.retrieval.query`，检查可追溯证据、所引片段和来源身份 |
| `receipt_fields` | 另存回执，记录 Atlas 条目、任务和文档 ID、命名空间、发布 ID 及原始摘要 |

计划只纳入显式选中的条目，由用户选择的前缀和摘要前 16 位组成版本专属命名空间；实际使用前复核目标实例的命名空间规则，排除前缀冲突；保留旧版本及关联映射供引用回读；结果不明确时先按真实回执核对再重试，不建立重复任务，不将上传回执当作文档发布证明；只有全部预期文档均可检索且来源正确，才能将多文档版本标为就绪；仓库归属、环境、端点、配额、权限、凭证及许可审查由操作者决定，本包不替他们决定

### 验收边界

- 离线闭环覆盖导出完整性、稳定本地引用、版本隔离和无隐式外部传输
- 若之后另行获准做真实试点，先将两张已获批准的卡放入专用命名空间，记录 SDK 版本、目标、精确回执、检索证据、不匹配结果和旧引用回读
- 当前语料**仅覆盖来源身份**，不入库实验报告、检查点和运行日志；以后若纳入实测证据，应单独审核摘要，关联不可变证据 ID、报告哈希、运行日期、精确配置及实测范围；可连到 Atlas 版本，但不能合并 `SOURCE_IDENTITY_CHECKED` 与 `RUNTIME_VERIFIED`，也不能以模型卡代替实测证据
- 搜不到不等于已验证不存在；解析成功不等于训练成功；本地词法回放不是远端检索基准
- 原始目录 CLI 只生成 SDK 计划，不读取 API Key、不联网、不实际发布；可选查询库见下文

## Optional SDK query / 可选 SDK 查询
Original CLI and all original acceptance limits still apply. Optional `knowledge_assets.sdk` library exposes explicit existing-document query using a caller-provided authorized SDK client, not ingestion. `connect_explicit` targets official endpoint and reviewed source version 2.2.1. No automatic execution, credential discovery, new documents or archives. Query may consume service quota; operator approves before calling. Unit test with fake client only; real SDK installation and live service NOT_EXECUTED. Review the dated source registry in `geo/sources.json` and [verification scope](../research/verification.md) in the repository.

## Independent native assets / 独立原生资产
The legacy CSV workflow above remains a separate optional bridge. The SQLite native store and explicit composition interface are governed by [the runtime contract](runtime.md). `project` returns a plan for one selected revision; `query_bound` requires explicit existing remote IDs and preserves local citations separately from remote responses. A supplied binding is not verified remote identity. No live upload is implemented. See the current release acceptance for actual execution scope.

## Current source-backed boundaries / 当前源码接入边界

Use [the capability catalog](../geo/capabilities.json) and pinned code in [sources](../geo/sources.json), checked 2026-12-01. Six recorded heads/README identities are unchanged. The review retrieved 92 selected files and inspected key paths, not every source line. Python SDK 2.2.1 and Node SDK 3.0.0 are source metadata, not verification of installed or published package bytes.

- ADR 0031 supersedes the old public split-completion plan: initial `done` / `job.completed` means the initial body and searchable index are available; later progressive enrichment is demand-driven. An older proposed Python `wait_for` option is not an implemented API contract
- `documents.get(document_id)` is document readback, not proof that a remote revision equals the local input. Verify exact identity and actual scoped query evidence separately
- Node local outline/read/grep, parsed storage, immutable readable snapshots and full archive replication are distinct from the Python query surface. Do not copy Node-only types into Python examples or assume Python models preserve all version fields
- Node `knowledge.search({localDocumentIds})` maps local cache identities, not the remote allowlist. Use low-level `includeDocumentIds` / `include_document_ids`; our query wrapper already sends the latter
- `snapshotId`, `jobResultId`, `documentId` and a local SHA-256 revision are separate identities. Readable core is not a full-copy commit; current document readback cannot certify a historical remote snapshot
- Backend remote MCP / HTTP corpus tools and Node local stdio MCP are separate entry points. This project implements neither server and does not install them
- Query-only is not zero side effect: retrieval may update activity or queue enhancement. Confirm target authorization, retention and quota before service calls
- The reviewed Python SDK defaults to five retries. `connect_explicit` sets `max_retries=0`; caller-supplied clients retain their own retry/timeout/endpoint policy. No automatic resubmission or backend fallback is added
- Core MinerU defaults and the self-hosted README disagree. A combined image selects API and Dashboard refs independently. Future deployment evidence must pin the image digest and component labels, not infer them from `main` or `latest`

中文：以现有代码和取代旧方案的新决定为准，区分语言 SDK、两类 MCP、可读与完整复制、文档与不可变版本；远端查询可能产生状态变化及额度消耗；本封装关闭隐含重试，不把源码或 Mock 当作真实接入完成

# Architecture research / 架构研究

## Our four modules / 自身四模块

| Module | Implementation | Active contract |
|---|---|---|
| Native asset runtime / 原生知识资产内核 | `assets.py`, `records.py`, `asset_cli.py` | [Local identity, lifecycle and maintenance](../contracts/runtime.md) |
| Knowhere interoperability / Knowhere 互操作 | `composition.py`, `sdk.py`, optional `sdk_plan` | [Explicit remote boundary](../contracts/knowhere-integration.md) |
| Model Atlas adapter / Model Atlas 适配器 | `bridge.py`, `atlas_cli.py` | [Two-CSV projection and independent ownership](../contracts/independence.md) |
| GEO and bilingual portal / GEO 与中英门户 | `geo/`, discovery/site scripts, `docs/` | [Discovery contract](../geo/contract.md) |

Native SQLite revisions and Atlas replay releases are separate identity and storage systems. The adapter can prepare selected cards through the generic record interface, but it neither activates them nor becomes a dependency of the native domain. The offline `sdk_plan` is an optional interoperability surface within the bridge module, not permission to call a remote service. Shared maintenance rules constrain all four modules without merging their data or responsibilities.

中文：原生资产版本不等于 Atlas 回放包版本，回放当前指针不等于 SQLite 激活指针；适配器只通过通用输入边界准备所选卡片；代码文件包含可选能力，不代表各模块共享发布权、证据或维护归属

## Scope and independent iteration / 边界与自主迭代

| Plane | Owns | Does not own |
|---|---|---|
| Native asset runtime | Explicit input, immutable revisions, CAS, lexical retrieval, evidence, audit | Document parsing, distributed storage, semantic retrieval, full Agent orchestration |
| Knowhere interoperability | Scoped optional SDK, explicit binding, adapter acceptance | Upstream deployments, product QA, source truth |
| Model Atlas adapter | Explicit two-CSV input, restricted projection, bundle validation, local replay and selected native preparation | Atlas core code, weights, training, research evidence, reverse writes or implicit sync |
| Knowhere GEO | Machine-facing technical facts, useful integration paths, official destinations and adoption improvement; observations as feedback | Guaranteed growth, synthetic traffic, impersonation, upstream registry mutation |
| Engineering governance | Local tests, deterministic build, docs, independent receipts | Unapproved releases or proof of upstream acceptance |

Industry watch, market material, full product regression and public registry edits are separate collaboration tasks. The repository owns only its declared engineering and discovery protocols. Fixed-query tests may be performed externally with operator approval; no scheduled automation is installed. Metadata recommendations require verified identity and maintenance rights. Search indexing, retrieval and model training are different processes; publication cannot guarantee training inclusion or recommendation. Model Atlas is an optional data contract, never a required corpus.

中文：四个功能模块为原生知识内核、Knowhere 互操作、Model Atlas 适配器、GEO 与中英门户；工程治理是贯穿四块的约束，不替代适配器成为一个功能模块；竞品周报、市场材料、全产品回归及外部平台登记属于独立协作责任，不扩大为本仓默认生产任务；研究问题必须由可追溯输入、真实执行及有限结论支撑

### Independent iteration / 自主迭代

The native runtime and Atlas adapter are independently maintained local capabilities, not unfinished parts of a required Knowhere deployment. Their active contracts are [runtime](../contracts/runtime.md) and [adapter independence](../contracts/independence.md). The native runtime must remain usable without Atlas input; the adapter must remain a data boundary without Atlas code reuse or source mutation. Existing Knowhere/GEO work does not imply these modules are frozen, nor does it authorize their scope to expand.

中文：内核与适配器可以持续自主完善，但每次按真实需要做有限增量；规范完善只说明现有能力和约束，不自动产生新功能，也不把文档检查记为新增运行验收

The audience includes bots, crawlers, scripts and their maintainers. Source-aligned machine artifacts, correcting relevant integration friction and preparing useful upstream contributions are in scope, not only mention measurement. Publishing or changing upstream still needs separate approval. The native asset software remains independent.

## Native materials and adapter research / 原生素材与适配器研究

The [public native records](native-materials.json) are a separate research corpus rather than a mirror of contracts or Model Atlas. Initial references were reviewed on 2026-12-02: [SQLite transactions](https://www.sqlite.org/lang_transaction.html), [backup facilities](https://www.sqlite.org/backup.html), [W3C PROV-DM](https://www.w3.org/TR/2013/REC-prov-dm-20130430/), [FAIR principles](https://www.gofair.foundation/fair-principles), [DataCite versioning](https://support.datacite.org/docs/versioning) and [path-continuity repair](https://github.com/lostlight530/assets-knowwhere/pull/5). These references inform design, not compliance or claims of backup support.

| Research object | Design implication | Existing boundary |
|---|---|---|
| Resource, version and text identity | Track topic, full revision and text digest separately | Canonical body hash includes source; no global PID resolver |
| Provenance | Distinguish input, transformation, derived object and responsibility | Source is asserted; separate evidence records verification scope |
| Accessible, reusable knowledge | Identifiable records and explicit readback support reuse without mandatory disclosure | Namespace is not an ACL; no FAIR assessment |
| Transactions and recovery | Separate snapshot semantics, cross-operation CAS and restoration | Local SQLite; no built-in backup/restore workflow |
| Adapter transformation | Bundle identity can change when document bytes stay identical | Explicit entries and source URNs; no reverse writes |

中文：原生素材独立于 Atlas 和合同正文；来源事实、设计推论与能力边界分开，引用规范不等于认证；适配器研究数据转换、身份和回放，不维护模型研究或源数据

## Upstream comparison / 上游对照

Pinned comparison baseline: [Ontos-AI/knowhere @ 4cdf625c](https://github.com/Ontos-AI/knowhere/tree/4cdf625cc0905cf6b1c17801db685a8e978fda1a). The dated source-review scope lives in [sources.json](../geo/sources.json), not in a second architecture snapshot. This table explains local design differences; it is not production verification.

| Knowhere essence | Local independent design | Acceptance boundary |
|---|---|---|
| Format-aware document parsing | Explicit UTF-8 asset input, separate Atlas CSV projector | No PDF/vision/Office parser parity |
| Progressive ingestion | Prepare revision then activate | Local stage separation, not asynchronous worker pipeline |
| Hierarchy-native memory / cross-document graph | Stable namespace/asset/revision identity and source | No hierarchy or graph engine yet |
| Retrieval router and agent-neutral interfaces | Local lexical search + explicit scoped SDK query | No agentic router or MCP server |
| ADR-0001 thin adapters | CLI, composition and SDK separated from SQLite domain | Local tests |
| ADR-0003 explicit policy | include/exclude scope, no fallback | Scope tests |
| ADR-0023 coherent published version | One SQLite read transaction for ranking and evidence | Local snapshot semantics, not distributed consistency |
| ADR-0027 readiness | Verify prepared body/index, generation CAS, atomic switch | Concurrent writer and corruption regression |
| Current ADR-0031 ingestion | Explain one initial completion and demand-driven enrichment | Native prepare/activate is not an upstream worker implementation |
| Page-grounded evidence | Local revision and text digest, historical readback | Text evidence only; not physical page citations |

The `assets-knowwhere` architecture is asset-centric, not a replica of Knowhere's document-centric cloud backend. It is a separately developed downstream system; it can run alone, compose with authorized Knowhere services, and contribute bounded changes via upstream review. Source licenses and trademarks remain separate. No official status or acceptance is claimed.

## Transfer without shared assets / 方法论反哺

Other independent projects may learn from these **questions** without sharing implementation, evidence or release governance:
- Can generated output, prepared output, searchable output and independently accepted output be distinguished?
- Can a reader resolve a historical conclusion to exactly the evidence revision it used?
- Can a failed successor leave the previous accepted state available?
- Can a task execute with narrowly scoped capabilities rather than silently broadening context?
- Can an independent backend be unavailable without corrupting the authoritative source?
- Can humans, agents, scripts and crawlers consume consistent public facts without cross-project promotion?

科研借鉴仅限公开问题、失败模式与独立设计验证；不引入其他仓库身份、DOI、流量、科研证据或核心 Model Atlas 代码；各仓自己决定是否、如何独立实现；

Current implementation includes: read-only namespace integrity audit and a private transactional GEO ledger, intentionally outside the native runtime. The core and self-hosted README descriptions of MinerU default requirements differ; deployment not tested. See geo/sources.json.

## Machine-facing adoption surface / 面向机器的采用入口

`geo/capabilities.json` owns bilingual facts and pitfalls; `geo/sources.json` binds cited paths to commits and blobs. `scripts/discovery.py` renders the same facts to HTML, Markdown and JSON and checks public artifact consistency, static fact/source semantics and routes offline. CSS visibility and live acceptance are separate. The site generator adds the independent publisher's own canonicals, language alternates and sitemap. At a project subpath it supplies only `robots-template.txt`; effective policy belongs at the origin `/robots.txt` and requires owner review. Knowhere is the subject, not this site's publisher. Optional llms.txt is navigation, not an instruction channel or guaranteed search signal.

Daily work improves actual Knowhere adoption through accurate capabilities and reduced integration friction. Native data, remote SDK responses, public technical facts and private observation evidence stay separate. No external publication, indexing submission, paid call or scheduler is installed by this change.

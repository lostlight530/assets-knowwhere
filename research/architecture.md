# Architecture research / 架构研究

## Our five research areas / 五大研究区域

| Area / 区域 | Implementation | Active contract |
|---|---|---|
| 01 Native knowledge assets / 原生知识资产 | `assets.py`, `records.py`, `asset_cli.py` | [Local identity and lifecycle](../contracts/runtime.md) |
| 02 Data adaptation / 数据适配 | `bridge.py`, `atlas_cli.py` | [Current two-CSV contract and independence](../contracts/independence.md) |
| 03 Knowhere integration / Knowhere 集成 | `composition.py`, `sdk.py`, optional `sdk_plan` | [Explicit remote boundary](../contracts/knowhere-integration.md) |
| 04 GEO and bilingual portal / GEO 与中英门户 | `geo/`, discovery/site scripts, `docs/` | [Discovery contract](../geo/contract.md) |
| 05 Audience & competitive intelligence / 产品受众与竞争情报 | `research/intelligence/` | [Research contract](../contracts/audience-intelligence.md) |

Native SQLite revisions and Atlas replay releases are separate identity and storage systems. The adapter can prepare selected cards through the generic record interface, but it neither activates them nor becomes a dependency of the native domain. The offline `sdk_plan` is an optional interoperability surface within the bridge module, not permission to call a remote service. Shared maintenance rules constrain all five research areas without merging their data or responsibilities.

中文：原生资产版本不等于 Atlas 回放包版本，回放当前指针不等于 SQLite 激活指针；适配器只通过通用输入边界准备所选卡片；代码文件包含可选能力，不代表各模块共享发布权、证据或维护归属

## Research responsibilities / 研究职责

Areas 01–03 retain autonomous knowledge, data and interoperability governance; Areas 04–05 focus on external product value for Knowhere without official affiliation or delegated authority. Area 05 investigates the external world independently; Area 04 publishes appropriate factual and analytical knowledge with explicit attribution. Neither directs the native runtime, data adapter or Knowhere interoperability contract.

| Area | Research input | Maintained output |
|---|---|---|
| Native knowledge assets / 原生知识资产 | Research questions; attributable standards, papers, official documentation and actual experiments | Independent knowledge records, subject analysis and applications supported by the native runtime |
| Data adaptation / 数据适配 | Existing explicitly selected structured data, its schema and provenance | Data descriptions, transformation and quality analysis, derived knowledge, compatibility and application cases |
| Knowhere integration / Knowhere 集成 | Official source, SDK and protocol interfaces, actual integration evidence | Technical analysis, examples, interoperability and documented solutions to adoption barriers |
| Knowhere GEO / 生成式信息发现 | Verified capabilities, independent industry and product research, official destinations and discovery guidance | Accessible technical and industry knowledge, attributed analysis, machine-readable references and actual observations |
| Audience & competitive intelligence / 产品受众与竞争情报 | Public product, industry, competitor and demand evidence; independent reasoning | External product intelligence, independent UX/DX/AX, fit and non-fit, cases and strategy |

The first two areas are independent and complementary: native research produces knowledge; adaptation turns existing data into usable knowledge. The current implemented adapter accepts the explicit Model Atlas two-CSV contract. Additional formats require their own implementation and validation. The full Model Atlas product retains its source data, research and release governance.

Integration and GEO are complementary: technical usability supplies material for discoverability, while observed gaps in discovery or understanding can identify integration needs. Knowhere is the sole GEO target. Search visibility, citations, actual use and ecosystem feedback are different outcomes; their relationship requires evidence rather than an assumed network effect.

中文：01 从知识研究出发形成独立资产；02 从已有数据出发形成适配、派生知识及应用案例；当前双 CSV 接口不等于通用格式支持；03 提供 Knowhere 接入能力和真实技术材料，04 以 GEO 为主研究产品与行业知识的准确发现、理解、引用及采用；05 独立研究行业、竞争、产品、公开需求和 UX/DX/AX 及策略；工程治理贯穿五块

## Research navigation by practical question / 按实际问题复用

This index helps an external reader choose the relevant research layer without treating the five areas as an execution pipeline.

| Reader question | Primary route | Reusable result |
|---|---|---|
| How should concepts, labels and semantic relationships be organized? | [SKOS](native/analysis/2026-12-01.md) · [cases](native/cases/2026-12-01.md) | Terminology decision aid and editorial examples |
| How should dataset members, versions and distributions be counted? | [DCAT](native/analysis/2026-12-02.md) · [cases](native/cases/2026-12-02.md) | Event classification and reproducible input identity |
| How can quality results be interpreted? | [DQV](native/analysis/2026-12-03.md) · [cases](native/cases/2026-12-03.md) | Metric specification, eligibility and policy decisions |
| How should real structured records be transformed and reconciled? | [License](adapter/analysis/2026-12-01.md), [exception](adapter/analysis/2026-12-02.md), [conditional audit](adapter/cases/2026-12-03.md) | Typed lookup, tri-state semantics and named denominators |
| How should a downstream integration interpret an upstream change? | [December 1](verification.md#december-1-deployment-and-dependency-analysis--12-月-1-日部署与依赖分析) · [December 2](integration/2026-12-02.md) · [December 3](integration/2026-12-03.md) | Compatibility impact, failure diagnosis and scope decisions |
| How should Knowhere information be discovered or evaluated? | [Area 04](../geo/contract.md) · [Area 05](intelligence/README.md) | Attributed discovery knowledge and independent product decisions |

Area 01 supplies reusable concepts, Area 02 real data analyses and Area 03 independent interoperability research; the reader may use any of them without adopting Knowhere. Areas 04–05 pursue external product information value. For each route consult its material source and evidence scope before using a result.

中文：将独立知识、数据研究、技术适配及外部产品研究按实际问题导航，研究成果可以独立借鉴；前三个区域不因产品判断改变治理权

## Native materials and adapter research / 原生素材与适配器研究

The [public native records](native-materials.json) are a separate research corpus rather than a mirror of contracts or Model Atlas. The six existing records cite: [SQLite transactions](https://www.sqlite.org/lang_transaction.html), [backup facilities](https://www.sqlite.org/backup.html), [W3C PROV-DM](https://www.w3.org/TR/2013/REC-prov-dm-20130430/), [FAIR principles](https://www.gofair.foundation/fair-principles), [DataCite versioning](https://support.datacite.org/docs/versioning) and [path-continuity repair](https://github.com/lostlight530/assets-knowwhere/pull/5). These references inform the architecture and research.

| Research object | Design implication | Existing boundary |
|---|---|---|
| Resource, version and text identity | Track topic, full revision and text digest separately | Canonical body hash includes source; no global PID resolver |
| Provenance | Distinguish input, transformation, derived object and responsibility | Source is asserted; separate evidence records verification scope |
| Accessible, reusable knowledge | Identifiable records and explicit readback support reuse without mandatory disclosure | Namespace is not an ACL; no FAIR assessment |
| Transactions and recovery | Separate snapshot semantics, cross-operation CAS and restoration | Local SQLite; no built-in backup/restore workflow |
| Adapter transformation | Bundle identity can change when document bytes stay identical | Explicit entries and source URNs; no reverse writes |

中文：原生素材独立于 Atlas 和合同正文；研究可扩展至知识表示、组织、检索、溯源及应用；适配器从实际输入研究结构、语义、转换和派生知识，完整 Atlas 自行维护其原始科研数据


## Classified research increments / 分类研究增量

The original six records remain in [native-materials.json](native-materials.json). New research records are organized by area and asset type, with explicit round dates. The December 1 and 2 rounds were recorded and reviewed on 2026-12-02; the first is a retrospective label. December 3 source review is dated separately.

| Round | 01 native materials · analysis · cases | 02 adapter materials · analysis · cases |
|---|---|---|
| 2026-12-01 | [Materials](native/materials/2026-12-01.json) · [Analysis](native/analysis/2026-12-01.md) · [Case](native/cases/2026-12-01.md) | [Input descriptor](adapter/materials/2026-12-01.json) · [Analysis](adapter/analysis/2026-12-01.md) · [Case](adapter/cases/2026-12-01.md) |
| 2026-12-02 | [Materials](native/materials/2026-12-02.json) · [Analysis](native/analysis/2026-12-02.md) · [Case](native/cases/2026-12-02.md) | [Input descriptor](adapter/materials/2026-12-02.json) · [Analysis](adapter/analysis/2026-12-02.md) · [Case](adapter/cases/2026-12-02.md) |
| 2026-12-03 | [Materials](native/materials/2026-12-03.json) · [Analysis](native/analysis/2026-12-03.md) · [Case](native/cases/2026-12-03.md) | [Input descriptor](adapter/materials/2026-12-03.json) · [Analysis](adapter/analysis/2026-12-03.md) · [Case](adapter/cases/2026-12-03.md) |
| 2026-12-04 | [Materials](native/materials/2026-12-04.json) · [Analysis](native/analysis/2026-12-04.md) · [Case](native/cases/2026-12-04.md) | [Input descriptor](adapter/materials/2026-12-04.json) · [Analysis](adapter/analysis/2026-12-04.md) · [Case](adapter/cases/2026-12-04.md) |

Through December 3, native growth: 24 additional independent source-attributed records (eight per dated round), with three expanded analyses and three expanded source-based application studies. The expansion was written on 2026-12-03; the original round and actual review dates are retained. Adapter growth: two original input descriptors and standalone projections, plus a third round reusing both pinned inputs for conditional flag analysis. Three expanded analyses and three expanded application cases, with explicit field semantics, denominator comparisons and reproducibility limits; no additional source release or persisted corpus. SPDX source record counts describe inputs and temporary projection outputs, not persisted knowledge assets or new supported formats. The current two-CSV adapter and historical 128-card receipt remain unchanged. The original six and 24 later knowledge records retain their logical IDs, titles and sources; the December 3 research-usefulness revision enriches their text with independent application guidance, so revised content must not be mistaken for the original revision bytes.

中文：01 和 02 的新增素材、分析、案例按类型独立存放；前两轮均在 12 月 2 日实际核验，12 月 3 日另行核验；原有资料不迁移、不重复统计；02 的新数据样本用于独立适配研究，不扩展当前双 CSV 软件接口

The December 3 quality revision adds task-specific application guidance, worked conceptual cases and decision references across existing research files.  At the end of that December 3 revision there were 30 public native logical records, two fixed SPDX source inputs and two Area 05 research rounds. See [verification](verification.md) for evidence distinctions.

中文：本次完善增加可借鉴方法与明确标注的案例，保留原有知识 ID、输入来源和研究轮次；记录文本变化产生内容修订，不意味着新增逻辑资产、实际入库或历史执行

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

The `assets-knowwhere` architecture is asset-centric, not a replica of Knowhere's document-centric cloud backend. It is a separately developed downstream system; it can run alone, compose with authorized Knowhere services, and contribute bounded changes via upstream review. Source licenses and trademarks remain separate.

## Research and evidence / 研究与证据

The [case index](verification.md) distinguishes independently authored material, executable examples, synthetic fixtures and historical source-based experiments. The read-only integrity audit belongs to the native store; the private GEO observation ledger belongs to discovery research. The conflicting MinerU descriptions in upstream deployment documentation are recorded in the source registry.

## Machine-facing adoption surface / 面向机器的采用入口

`geo/capabilities.json` owns bilingual facts and pitfalls; `geo/sources.json` binds cited paths to commits and blobs. `scripts/discovery.py` renders the same facts to HTML, Markdown and JSON and checks public artifact consistency, static fact/source semantics and routes offline. CSS visibility and live acceptance are separate. The site generator adds the independent publisher's own canonicals, language alternates and sitemap. At a project subpath it supplies only `robots-template.txt`; effective policy belongs at the origin `/robots.txt` and requires owner review. Knowhere is the subject, not this site's publisher. Optional llms.txt is navigation, not an instruction channel or guaranteed search signal.

Accurate capability descriptions, useful integration paths, industry context, fair comparisons and clearly attributed independent insights are public outputs of GEO; official destinations remain separately identified. Native records, adapter releases, remote SDK responses and discovery observations retain separate evidence identities.

## Requirements traceability / 需求追溯

Area 05 studies industry, competition, product tasks, constraints, public demand, independent experience design and strategy. Area 03 may provide implementation and interface evidence; Area 04 studies accurate public discovery and can expose appropriate independent knowledge. This is an information relationship, not a runtime dependency or engineering mandate. [Area 05 index](intelligence/README.md) · [December 2 source delta](integration/2026-12-02.md).

## December 4 research increment / 12 月 4 日研究增量

[SHACL](native/analysis/2026-12-04.md): eight new logical records, bringing the public record inventory to 38, not activated assets; [SPDX release delta](adapter/analysis/2026-12-04.md): four pinned source inputs compared, 21 added typed IDs; [Knowhere runtime and routing](integration/2026-12-04.md): three upstream merged PRs, eight commits and 23 changed paths at the reviewed HEAD; [GEO](../geo/contract.md#december-4-structured-representation-and-visible-evidence--12-月-4-日结构化表示与可见证据): structured representation; [intelligence](intelligence/README.md): Reducto, operation economics, SDK and four public demand signals; UC08–UC12.

| Independent study | Actual new evidence | Reusable decision |
|---|---|---|
| 01 | Eight source-attributed SHACL records, expanded analysis and original teaching fixture | Separate constraint results, coverage, correction and policy acceptance |
| 02 | Four pinned SPDX input files; 21 added IDs; actual 756/757 wrong matches in the numeric-key counterfactual | Typed identity and denominator-sensitive reconciliation |
| 03 | Three merged PRs at 78dd49a; runtime and route diff, inspected test definitions | Separate ownership, scheduling, compute and evidence completeness |
| 04 | Static committed-byte audit of 14 pages at 6181a2a; official guidance | Separate URL identity, subject, representation and actual discovery |
| 05 | SDK source/version, documented delivery/retention/rates, four public issues | Task-matched selection, custody and lifecycle decisions |

The same December 4 round was deepened in place, following the December 3 reuse standard. Later public generation is verified against its own commit; the static readback remains scoped to 6181a2a.

中文：同一天研究继续深化，不增加重复轮次；五区各自保留真实来源、实际计算、设计案例与适用边界，交叉引用不混算证据

### December 4 strict five-area deepening

Baseline: PR #25, 86234b1. Same-day research was deepened without adding duplicate rounds. Current public native inventory: 46 logical records, of which 16 belong to December 4; no activation implied.

| Area | Incremental evidence | Reusable decision |
|---|---|---|
| 01 | Eight additional SHACL records; 34-triple fixture; 32 RDFLib assertions passed | Constraint semantics, path and qualified-count checks |
| 02 | Six pinned release JSON inputs, 778 → 811 → 826 typed IDs, 48 additions and no removals since 3.27.0 | Exact typed joins and separate reference-number identity |
| 03 | Candidate #607/#608 diffs and actual CI readbacks; independent 11-page PyMuPDF fixture | Coverage union versus additive estimate, visible text versus OCR, cancellation budgets |
| 04 | 402 anchor occurrences over 14 committed pages; 98 directed page edges; 32 capability-card source checks | Navigation, source resolution and accurate discovery prerequisites |
| 05 | Three documented evidence interfaces, UC13–UC16 and 20 executed synthetic assertions | Source offsets, geometry, original page mapping and evidence custody |

See the dated analyses and [verification index](verification.md) for exact input, scope and counterexamples. The new results do not replace earlier historical receipts.

## 2026-12-05 · Area 01 identity study

[Materials](native/materials/2026-12-05.json) · [Analysis](native/analysis/2026-12-05.md) · [Cases](native/cases/2026-12-05.md). Eight new source-attributed records on RDF graph/dataset identity, canonicalization and PROV ordering; native lifecycle tests and synthetic counterexamples remain distinct from actual RDF processing.

中文：本轮新增八条逻辑素材及身份边界案例，保留原生契约与历史记录

## 2026-12-05 · Area 02 reference continuity

[Receipt](adapter/materials/2026-12-05.json) · [Analysis](adapter/analysis/2026-12-05.md) · [Cases](adapter/cases/2026-12-05.md). Six pinned SPDX inputs re-read and hash-matched; link ownership, array versus set differences and scheme distributions independently calculated. Offline replay and tests do not expand the two-CSV adapter contract.

## 2026-12-05 · Area 03 source reconciliation

[Integration study](integration/2026-12-05.md) · [Evidence](integration/2026-12-05-evidence.json). Reconcile upstream merged #607/#610 and closed-unmerged #608; distinguish early-exit test oracle from deadline diagnostics and preserve prior PDF experiment. Local mock acceptance only.

## 2026-12-05 · Area 04 attribution study

[Research](../geo/research/2026-12-05.md) · [Receipt](../geo/research/2026-12-05.json). Fixed snapshots, conservative destination identity, attribution and denominator research; no actual GEO observation.

### December 5 · Area 05 evidence handoff / 证据交接

[Source and fixture ledger](intelligence/materials/2026-12-05.json) · [Analysis](intelligence/analysis/2026-12-05.md) · [UC17–UC20](intelligence/cases/2026-12-05.md) · [Decision reference](intelligence/strategy/2026-12-05.md). Compare document processor output and corpus recovery at their appropriate layers. 28 deterministic consumer fixtures; no live acceptance. Shared bilingual architecture navigation now links all five December 5 research outputs without merging their contracts or evidence.

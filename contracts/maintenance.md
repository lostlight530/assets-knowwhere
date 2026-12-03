# Repository maintenance / 仓库维护

The five areas have distinct research responsibilities and share source quality, reproducibility and evidence requirements.

| Area / 区域 | Maintained assets / 维护对象 | Existing authority / 现有载体 |
|---|---|---|
| 01 Native knowledge assets / 原生知识资产 | Source-attributed materials, independent subject analysis, practical knowledge applications and lifecycle behavior | [Native records](../research/native-materials.json), [runtime](runtime.md), [architecture](../research/architecture.md), native examples and tests |
| 02 Data adaptation / 数据适配 | Actual input descriptions, data quality and semantic analysis, transformations, derived knowledge and application cases | [Data contract](independence.md), bridge implementation, adapter cases and evidence |
| 03 Knowhere integration / Knowhere 集成 | Official interface analysis, SDK/MCP guidance, useful examples, verified integration results and corrections | [Integration contract](knowhere-integration.md), SDK/composition implementation, source registry, integration example |
| 04 GEO / 生成式信息发现 | Accurate capability facts, official destinations, industry context, fair comparisons, attributed independent analysis, public artifacts and discovery research | [GEO contract](../geo/contract.md), [practice references](../geo/practices.json), shared catalog and generated portal |
| 05 Audience & competitive intelligence / 产品受众与竞争情报 | Public industry, competitive and demand evidence; product understanding, UX/DX/AX, cases, opportunities and independent strategy | [Research contract](audience-intelligence.md), [classified research](../research/intelligence/README.md) |

Native research produces knowledge from attributable sources. Data adaptation starts from existing explicitly selected inputs and maintains the transformation and derived knowledge independently of the source product. Knowhere integration and GEO share verified technical findings; GEO focuses on accurate discovery, understanding and adoption of the upstream Knowhere product.

中文：01 自主生产知识，02 从已有数据提取与转换知识；03 完善 Knowhere 技术互操作，04 以 GEO 为主改善产品与行业知识发现、理解与采用，05 以公开来源和独立思考研究行业、竞争、产品、需求与体验；各自维护素材、分析及案例，工程实现按实际需要演进

## Living native materials and adapter cases / 原生知识素材与适配器案例持续维护

The [public native records](../research/native-materials.json) use the existing four-field record format. The [case index](../research/verification.md#native-and-adapter-case-index--原生与适配器案例索引) locates existing executable examples, synthetic fixtures and historical interoperability evidence. The 128-card case establishes the current adapter's compatibility baseline; it is not the current inventory of a persistent database. Data adaptation can research useful existing inputs without depending on a new Model Atlas release. The implemented input format remains the two-CSV contract.

Maintain useful content in its authoritative source; distinguish a new logical asset, changed text, changed provenance, transformed output and observed result. Derived material must retain input identity and applicable reuse rights. Public records are explicitly supplied to the runtime; installation does not ingest them.

中文：保持素材、分析、应用案例的独立价值；已有来源数据、派生知识和实际结果各有身份；历史 128 卡不是当前持久库总量；不把重复转换计为新增原始知识

## Technical guidance and discovery / 技术接入与信息发现

The [integration contract](knowhere-integration.md) describes current supported operations and upstream interface boundaries. The [discovery contract](../geo/contract.md) owns target identity, public facts and the observation protocol. The bilingual portal, Markdown and JSON are generated from shared maintained sources. Correct inaccurate or unclear guidance and preserve the source identity of each claim. Search indexing, retrieval, citation, access, training and actual adoption are distinct outcomes.

中文：真实技术资料与接入案例支撑 GEO 内容；准确发现与实际采用分别评价；保持生成产物与权威来源一致

## Read-only maintenance and evidence boundaries / 只读巡检与证据边界

For each requested maintenance round, establish the reviewed repository ref and actual review time; inspect the five area contracts, authoritative research indexes, latest applicable increments and available verification records. Distinguish the round label from the actual review or execution date. Record the reviewed scope, material discrepancies, deferred work and evidence references. A read-only review does not itself authorize a new research increment, a database mutation, an external service call, or publication. Correct confirmed maintenance-document errors in their original authoritative location only when authorized; leave area assets, pinned source identities and historical receipts unchanged unless separately authorized. An unchanged result needs no commit.

Separate a source/document readback from a fresh execution: a prior CI success is evidence for its recorded commit and run, not a new run. Record actual run identity and scope when execution is performed; use NOT_EXECUTED for operations not performed and UNKNOWN or BLOCKED for unresolved or inaccessible evidence. Do not renew historical receipts merely because a maintenance review occurred.

Repository traffic, internal maintenance/CI activity, GEO observations, integration acceptance and actual adoption are separate evidence lanes. Preserve platform traffic aggregates and observation windows as raw observations. Exclude known owner-controlled development and maintenance activity from external-activity attribution; if the aggregate cannot be independently decomposed, do not subtract estimates or label it verified external net traffic. Do not count unique cloner observations as identified people or use downstream traffic as evidence of upstream Knowhere discovery or adoption. No private traffic ledger or raw observation evidence is published by this maintenance contract.

中文：每轮记录实际核验时间、源码身份、五区审阅范围、问题与证据；轮次标签不等于执行日期；只读不自动授权科研增量、数据库写入、外部服务调用或发布；经授权只在原权威位置纠正确认的维护文档问题，不改写五区资产、固定来源及历史回执；既有 CI 成功只属于原提交及运行；未执行、未知、受阻分别记录；仓库原始流量、自有维护、GEO 观测、真实接入及采用独立分账；已知自有活动不归为外部活动，无法拆分聚合值时不估算扣减、不宣称外部净流量，不将下游流量当作上游采用证据；无实质变化不提交

## Verification and contribution / 核验与贡献

- Update the maintained source, check facts and links, and refresh the source checksum manifest; regenerate public outputs when their sources change
- Run `python scripts/maintain.py` for code or generated-site changes; verify affected languages and viewports for visual changes; build release artifacts in a new directory outside the repository
- Preserve original scope and identity of historical receipts; distinguish source review, mock verification, local execution and live acceptance; retain substantive failures and unknowns
- Maintain meaningful increments; an unchanged result does not require a commit. External service operations and publication require appropriate rights, permissions and destination authorization
- Publish product documentation, reusable examples and appropriately scoped evidence; protect credentials, private inputs and private observations

See [Contributing](../CONTRIBUTING.md), [verification](../research/verification.md), [Diátaxis](https://diataxis.fr/), [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and [PyPA metadata](https://packaging.python.org/en/latest/specifications/core-metadata/). External guidance informs design and does not constitute certification.

## Area 05 research maintenance / 第五区域维护

Maintain meaningful changes under `research/intelligence/`. Area 05 selects questions independently; reuse Area 03 evidence without directing its engineering. Area 04 exposes appropriate industry, technical and independent product knowledge without recasting opinion as capability fact. Preserve Areas 01–03 contracts and autonomous governance and the fixed Area 04 observation protocol. Lead with findings, cite evidence once at appropriate scope, review counterevidence and revise stale interpretations. Content scale is a resource reference, not a quota; no material change needs no invented increment. Update research indexes and generated navigation when useful.

Chinese prose in maintained research, documentation and generated public pages uses line breaks or semicolons instead of Chinese full stops; preserve verbatim historical evidence and source identities.

中文：维护中的科研内容、文档与公开生成页面不使用中文句号，采用换行、分号等组织表达；原始历史执行证据和固定来源身份保持不变

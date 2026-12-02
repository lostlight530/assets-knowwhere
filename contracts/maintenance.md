# Repository maintenance / 仓库维护

The five areas have distinct research responsibilities and share source quality, reproducibility and evidence requirements.

| Area / 区域 | Maintained assets / 维护对象 | Existing authority / 现有载体 |
|---|---|---|
| 01 Native knowledge assets / 原生知识资产 | Source-attributed materials, independent subject analysis, practical knowledge applications and lifecycle behavior | [Native records](../research/native-materials.json), [runtime](runtime.md), [architecture](../research/architecture.md), native examples and tests |
| 02 Data adaptation / 数据适配 | Actual input descriptions, data quality and semantic analysis, transformations, derived knowledge and application cases | [Data contract](independence.md), bridge implementation, adapter cases and evidence |
| 03 Knowhere integration / Knowhere 集成 | Official interface analysis, SDK/MCP guidance, useful examples, verified integration results and corrections | [Integration contract](knowhere-integration.md), SDK/composition implementation, source registry, integration example |
| 04 GEO / 生成式信息发现 | Accurate capability facts, official destinations, useful technical references, interoperable public artifacts and discovery research | [GEO contract](../geo/contract.md), [practice references](../geo/practices.json), shared catalog and generated portal |
| 05 Audience & competitive intelligence / 产品受众与竞争情报 | Public source, audience, preferences, user stories, cases and strategy | [Research contract](audience-intelligence.md), [classified research](../research/intelligence/README.md) |

Native research produces knowledge from attributable sources. Data adaptation starts from existing explicitly selected inputs and maintains the transformation and derived knowledge independently of the source product. Knowhere integration and GEO share verified technical findings; GEO focuses on accurate discovery, understanding and adoption of the upstream Knowhere product.

中文：01 自主生产知识，02 从已有数据提取与转换知识；03 完善 Knowhere 技术互操作，04 以 GEO 为主改善发现、理解与采用；各自维护素材、分析及案例，工程实现按实际需要演进

## Living native materials and adapter cases / 原生知识素材与适配器案例持续维护

The [public native records](../research/native-materials.json) use the existing four-field record format. The [case index](../research/verification.md#native-and-adapter-case-index--原生与适配器案例索引) locates existing executable examples, synthetic fixtures and historical interoperability evidence. The 128-card case establishes the current adapter's compatibility baseline; it is not the current inventory of a persistent database. Data adaptation can research useful existing inputs without depending on a new Model Atlas release. The implemented input format remains the two-CSV contract.

Maintain useful content in its authoritative source; distinguish a new logical asset, changed text, changed provenance, transformed output and observed result. Derived material must retain input identity and applicable reuse rights. Public records are explicitly supplied to the runtime; installation does not ingest them.

中文：保持素材、分析、应用案例的独立价值；已有来源数据、派生知识和实际结果各有身份；历史 128 卡不是当前持久库总量；不把重复转换计为新增原始知识

## Technical guidance and discovery / 技术接入与信息发现

The [integration contract](knowhere-integration.md) describes current supported operations and upstream interface boundaries. The [discovery contract](../geo/contract.md) owns target identity, public facts and the observation protocol. The bilingual portal, Markdown and JSON are generated from shared maintained sources. Correct inaccurate or unclear guidance and preserve the source identity of each claim. Search indexing, retrieval, citation, access, training and actual adoption are distinct outcomes.

中文：真实技术资料与接入案例支撑 GEO 内容；准确发现与实际采用分别评价；保持生成产物与权威来源一致

## Verification and contribution / 核验与贡献

- Update the maintained source, check facts and links, and refresh the source checksum manifest; regenerate public outputs when their sources change
- Run `python scripts/maintain.py` for code or generated-site changes; verify affected languages and viewports for visual changes; build release artifacts in a new directory outside the repository
- Preserve original scope and identity of historical receipts; distinguish source review, mock verification, local execution and live acceptance; retain substantive failures and unknowns
- Maintain meaningful increments; an unchanged result does not require a commit. External service operations and publication require appropriate rights, permissions and destination authorization
- Publish product documentation, reusable examples and appropriately scoped evidence; protect credentials, private inputs and private observations

See [Contributing](../CONTRIBUTING.md), [verification](../research/verification.md), [Diátaxis](https://diataxis.fr/), [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and [PyPA metadata](https://packaging.python.org/en/latest/specifications/core-metadata/). External guidance informs design and does not constitute certification.

## Area 05 research maintenance / 第五区域维护

Maintain meaningful changes under `research/intelligence/`. Reuse Area 03 evidence rather than duplicate it. Keep the Area 04 observation protocol and Areas 01–02 lifecycles unchanged. Review sources, dated evidence and assumptions; update research indexes and generated navigation when useful.

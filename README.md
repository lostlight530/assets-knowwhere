# assets-knowwhere

**Independent knowledge asset infrastructure & Knowhere research**  
独立知识资产基础设施与 Knowhere 专项研究

A local, standard-library Python runtime for immutable knowledge revisions, guarded activation, scoped lexical retrieval and historical citations. Optional Knowhere integration and an attributable technical discovery surface for bots, crawlers and scripts. The GEO goal is correct discovery and adoption of Knowhere; observation is feedback, not growth itself. Independent MIT-licensed research software.

`assets-knowwhere` is the project, distribution and canonical CLI name; `knowledge_assets` is the Python import. `Knowhere` is the upstream product and the sole GEO target. Model Atlas is a separate research software product; its explicitly selected CSV inputs are the current optional data-adapter contract, and no Atlas dataset is required by the native runtime.

## Research navigation / 研究导航

Areas 01–03 retain autonomous knowledge, data and interoperability governance; Areas 04–05 focus on external product value for Knowhere without official affiliation or delegated authority. For independent inquiry, read the relevant area rather than every contract. For industry context, alternatives, public demand signals, independent UX/DX/AX and strategy, start with [Area 05](research/intelligence/README.md); for discoverable product knowledge use [Area 04](geo/contract.md) and the [bilingual intelligence portal](docs/intelligence.html). The sole GEO target remains Ontos-AI/knowhere.

中文：01—03 自主治理不变；04—05 面向 Knowhere 产品价值；外部读者和 Bot 可按需获取公开资料，独立研究行业、竞争、受众及体验，不代表官方或正式合作

## Start / 快速开始

Python 3.10+; no third-party dependency for the native runtime.

```sh
python scripts/maintain.py
python -m examples.native_demo --db demo.sqlite
python -m knowledge_assets --db notes.sqlite --namespace notes prepare guide --title Guide --file README.md --source urn:example:guide
python -m knowledge_assets --db notes.sqlite --namespace notes head guide
```

Use the actual revision and generation returned above with `activate guide REVISION --expected-generation GENERATION`. Then `search knowledge`, `read guide REVISION`, `audit`, or `archive guide --expected-generation GENERATION`. Preparation does not activate a revision; archive preserves history. The installed command is `assets-knowwhere`; `knowhere-assets` remains an alias.

For the native store, `prepare` and `atlas prepare-native` are the only CLI operations that may initialize a missing database. `head`, `read`, `search`, and `audit` require an existing database and open it read-only; `activate` and `archive` require an existing database and open it read/write without initializing it. A missing or misspelled path fails instead of becoming an empty store.

通用输入接受明确的 `asset_id`、`title`、`text`、`source`；准备、激活、检索、归档分离；不扫描目录、不抓取来源、不自动激活；审计是只读检查，不自动修复；原生存储仅由 `prepare` 和 `atlas prepare-native` 初始化；`head`、`read`、`search`、`audit` 对已有数据库只读打开，`activate`、`archive` 对已有数据库读写打开但不建库或补建表；路径不存在或拼写错误会失败，不会生成空数据库；

## Capabilities / 能力

| Area / 区域 | Purpose and implementation / 职责与实现 |
|---|---|
| 01 Native knowledge assets / 原生知识资产 | Source-attributed knowledge materials, analysis and applications; SQLite revisions, guarded activation, lexical retrieval and audit |
| 02 Data adaptation / 数据适配 | Existing-data-driven transformation and application; current two-CSV Model Atlas contract, validated bundles, local replay and selected native preparation |
| 03 Knowhere integration / Knowhere 集成 | Explicit local projection, scoped SDK queries, technical guidance and integration cases |
| 04 GEO / 生成式信息发现 | Accurate discovery of Knowhere through technical facts, industry context, fair comparisons, independent insights and official destinations; observations guide improvement |
| 05 Audience & competitive intelligence / 产品受众与竞争情报 | External product, industry and competitive intelligence; public demand signals, independent UX/DX/AX, task selection, opportunities and strategy |

The bilingual portal and machine-readable catalog serve discovery; verification, evidence and deterministic packaging support all five areas.

## Documentation / 文档

- **Portal:** [English](docs/index.html) · [中文](docs/zh/index.html)
- **Contracts:** [Runtime](contracts/runtime.md) · [Independence](contracts/independence.md) · [Knowhere integration](contracts/knowhere-integration.md) · [Maintenance](contracts/maintenance.md)
- **Research:** [Architecture and scope](research/architecture.md) · [Public native knowledge records](research/native-materials.json) · [Local case index](research/verification.md#native-and-adapter-case-index--原生与适配器案例索引)
- **Audience & competitive intelligence:** [Research contract](contracts/audience-intelligence.md) · [Materials, analysis, stories and strategy](research/intelligence/README.md)
- **GEO:** [Contract](geo/contract.md) · [Observation guide](geo/observation-guide.md) · [Source registry](geo/sources.json)
- **Bots and scripts:** [JSON](docs/knowhere.json) · [English Markdown](docs/knowhere.md) · [中文 Markdown](docs/zh/knowhere.md) · [Capability source](geo/capabilities.json) · [Public practice references](geo/practices.json)
- **Quality:** [Evidence and limits](research/verification.md) · [Contributing](CONTRIBUTING.md) · [Agent guidance](AGENTS.md)

The native runtime and Model Atlas adapter have separate active specifications: [native lifecycle and maintenance](contracts/runtime.md), and [adapter input, replay and independence](contracts/independence.md). Local asset revisions, Atlas release IDs and remote document IDs are distinct. Preparing data is not activation; local replay publication is not external publication. These modules can evolve independently without expanding Knowhere/GEO authority or importing Atlas core code.

中文：内核与适配器是我们自主维护的两块能力；分别完善自身规范，保持身份、存储与职责独立；规范描述不等于新增实现或运行验收

Native knowledge production starts from research questions and attributable primary sources. Data adaptation starts from existing, explicitly supplied data and develops useful transformations, derived knowledge, analysis and application cases. The two areas share the native record interface while keeping their inputs and identities distinct. The current adapter accepts only the documented two-CSV format; the historical 128-card run is a compatibility baseline, not a shipped corpus.

Knowhere integration develops usable technical paths and evidence. GEO makes those findings and upstream capabilities accurately discoverable through useful bilingual references, official links and machine-readable artifacts. Knowhere remains the sole GEO target. Area 05 independently studies the external product environment and may use Area 03 evidence without directing its engineering. Area 04 makes suitable findings discoverable while separating independent analysis from product facts.

中文：原生知识由研究问题和一手资料驱动，数据适配由已有数据驱动；两者分别积累素材、分析与应用案例；当前适配合同为双 CSV，128 卡属于历史互操作实测；Knowhere 集成提供可用技术路径，GEO 以准确发现、理解及真实采用为目标

## Repository map / 全仓分类

Files are classified by responsibility, not moved merely to make the tree look tidy. Each topic has one maintained contract; generated/public representations and immutable evidence are separate assets, not disposable duplicates.

| Category / 分类 | Files and responsibility / 文件与职责 |
|---|---|
| Entry and collaboration / 入口与协作 | `README.md` navigation; `AGENTS.md` agent boundaries; `CONTRIBUTING.md` contributor workflow |
| Area contracts / 区域契约 | `contracts/runtime.md` native; `contracts/independence.md` Atlas adapter; `contracts/knowhere-integration.md` remote interoperability; `geo/contract.md` GEO/portal; `contracts/audience-intelligence.md` audience and competitive intelligence |
| Cross-module design / 跨模块设计 | `research/architecture.md` five-area design and research analysis; `contracts/maintenance.md` maintenance responsibilities; `research/verification.md` case and evidence index; `research/native-materials.json` public native records |
| Native implementation / 原生实现 | `knowledge_assets/assets.py`, `records.py`, `asset_cli.py` |
| Optional boundaries / 可选边界 | `knowledge_assets/bridge.py`, `atlas_cli.py` for Atlas; `composition.py`, `sdk.py` for Knowhere; `__init__.py`, `__main__.py` package entry points |
| GEO source data / GEO 来源数据 | `geo/entities.json`, `sources.json`, `capabilities.json`, `practices.json`, `queries.json`; `observation.schema.json` and `observation-guide.md` operator format and steps |
| Build and maintenance / 构建与维护 | `scripts/build_site.py`, `discovery.py`, `site.css` generate/check public content; `maintain.py`, `build_release.py`, `check_ui.py` verification/build utilities |
| Observation tools / 观测工具 | `scripts/geo_ledger.py` private SQLite ledger; `observe.py` retained legacy JSONL compatibility, not a second interchangeable ledger |
| Public output / 公开产物 | `docs/`: 14 bilingual HTML pages, CSS, two Markdown references, JSON catalog/registries, navigation index, sitemap and origin-robots template; regenerate rather than hand-edit |
| Examples / 示例 | `examples/native_demo.py` local demo; `query_existing.py` explicit optional service example, not automatically executed |
| Regression / 回归资料 | `tests/test_assets.py`, `test_records.py` native; `test_bridge.py`, `test_atlas_boundary.py` Atlas; `test_interfaces.py`, `test_merge.py` boundaries; `test_quality.py`, `test_discovery.py`, `test_sdk_policy.py`, `test_release.py` supporting checks |
| Evidence / 证据 | `evidence/` scoped local, Atlas, upstream and machine-discovery receipts; `evidence/ui/` historical browser receipt and three supporting previews |
| Packaging and repository controls / 打包与仓库控制 | `pyproject.toml`, `SHA256SUMS.txt`, `.gitattributes`, `.gitignore`, `.github/workflows/verify.yml` |

中文：手写来源与生成副本分开，当前规范与历史证据分开；相同信息的发布格式不是垃圾，旧证据不冒充当前验收；不把缓存、安装包、私有账本或备份副本放入源码树

## Build and verify / 构建与验证

`python scripts/maintain.py` runs offline regression and compares generated site bytes. `python scripts/build_release.py --output NEW_DIRECTORY` builds deterministic Wheel and source ZIP outside the repository. Optional UI verification: `python scripts/check_ui.py --output NEW_DIRECTORY --chromium /path/to/chromium` with caller-installed Playwright/Chromium. Generate the site with `python scripts/build_site.py --output NEW_DIRECTORY`; replace `docs/` only after review.

GEO observations require actual operator-captured evidence and a private ledger; no observation, indexing, ranking or traffic result is claimed. The SDK is optional and live calls have not been exercised. No full parser, semantic retrieval, distributed storage or Agent orchestration is claimed. Original software and documentation are [MIT licensed](LICENSE); package publication remains an owner decision.

## Knowhere adoption loop / Knowhere 采用完善闭环

Serve people, bots, crawlers and scripts with useful technical facts, clear official destinations and reproducible integration guidance. Integration and discovery reinforce each other: verified technical improvements support useful public references, while observed information gaps identify opportunities for better guidance. Search visibility, citation, access and actual adoption are distinct outcomes.

面向人、开发者及机器消费者，以真实技术能力、行业知识、竞争对照、独立体验观点及官方入口促进 Knowhere 的准确发现和理解；观测用于发现信息缺口

`python scripts/discovery.py --site docs` checks public artifacts, static visible fact/source associations, canonical/language routes and sitemap offline against the trusted local catalog. It does not prove CSS visibility, live crawling or indexing. For a controlled mirror, pass the same explicit `--base-url https://YOUR-HOST/PATH/` to generation and audit; official target destinations are rejected as publisher bases. The site CLI uses the publisher URL explicitly declared in `geo/capabilities.json`; `build(output)` without a base still omits canonical metadata for offline callers and is not a publishable route-validated site. At a project subpath, `robots-template.txt` is a template only: crawler policy must be reviewed and deployed by the origin owner at `/robots.txt`, not our project path. Optional llms.txt is navigation, not a Google ranking mechanism. External service operations require destination-specific authorization.

## License / 许可

[MIT](LICENSE) applies to original repository software and documentation. Referenced third-party sources retain their respective licenses.

中文：本仓原创软件与文档采用 MIT，外部引用资料遵循原许可

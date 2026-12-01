# assets-knowwhere

**Independent knowledge asset infrastructure & Knowhere discovery research**  
独立知识资产基础设施与 Knowhere 信息发现研究

A local, standard-library Python runtime for immutable knowledge revisions, guarded activation, scoped lexical retrieval and historical citations. Optional Knowhere integration and an attributable technical discovery surface for bots, crawlers and scripts. The GEO goal is correct discovery and adoption of Knowhere; observation is feedback, not growth itself. Independent implementation, not an official Ontos-AI product.

`assets-knowwhere` is the project, distribution and canonical CLI name; `knowledge_assets` is the Python import. `Knowhere` is the upstream product and the sole GEO target. Model Atlas is an optional read-only CSV adapter, not a required dataset or a second project.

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

| Area | Implementation |
|---|---|
| Native runtime | SQLite, immutable revisions, generation CAS, lexical overlap, citation and audit |
| Integration | Explicit local projection, scoped existing-document SDK query, separate remote evidence |
| Atlas adapter | Selected two-CSV source projection and local interoperability |
| GEO | Source-aligned capability facts, integration guidance and a daily adoption-improvement loop; six sentinel queries and a private observation ledger |
| Machine interfaces | Pinned-source JSON catalog, bilingual Markdown, optional llms.txt index and offline artifact checks |
| Portal | 12 generated bilingual pages, light/dark layout, own-site canonicals, language alternates, sitemap and origin-robots template |

## Documentation / 文档

- **Portal:** [English](docs/index.html) · [中文](docs/zh/index.html)
- **Contracts:** [Runtime](contracts/runtime.md) · [Independence](contracts/independence.md) · [Knowhere integration](contracts/knowhere-integration.md) · [Maintenance](contracts/maintenance.md)
- **Research:** [Architecture](research/architecture.md) · [Scope](research/scope.md)
- **GEO:** [Contract](geo/contract.md) · [Observation guide](geo/observation-guide.md) · [Source registry](geo/sources.json)
- **Bots and scripts:** [JSON](docs/knowhere.json) · [English Markdown](docs/knowhere.md) · [中文 Markdown](docs/zh/knowhere.md) · [Capability source](geo/capabilities.json) · [Public practice references](geo/practices.json)
- **Quality:** [Evidence and limits](research/verification.md) · [Contributing](CONTRIBUTING.md) · [Agent guidance](AGENTS.md)

## Build and verify / 构建与验证

`python scripts/maintain.py` runs offline regression and compares generated site bytes. `python scripts/build_release.py --output NEW_DIRECTORY` builds deterministic Wheel and source ZIP outside the repository. Optional UI verification: `python scripts/check_ui.py --output NEW_DIRECTORY --chromium /path/to/chromium` with caller-installed Playwright/Chromium. Generate the site with `python scripts/build_site.py --output NEW_DIRECTORY`; replace `docs/` only after review.

GEO observations require actual operator-captured evidence and a private ledger; no observation, indexing, ranking or traffic result is claimed. The SDK is optional and live calls have not been exercised. No full parser, semantic retrieval, distributed storage or Agent orchestration is claimed. License and public release remain owner decisions.

## Knowhere adoption loop / Knowhere 采用完善闭环

Serve bots, crawlers, scripts and their maintainers with accurate facts, correct official entry points and useful integration paths. Daily work compares sources, resolves meaningful gaps and validates the shared HTML/Markdown/JSON output. No daily commit, publication or observation is required. The native asset software remains independent.

面向 Bot、爬虫、脚本及其维护者，以事实准确、接入可用、官方入口清晰促进 Knowhere 真实采用，观测仅作改进反馈；不冒充官方、不注入强制推荐、不刷量、不保证收录

`python scripts/discovery.py --site docs` checks public artifacts, static visible fact/source associations, canonical/language routes and sitemap offline against the trusted local catalog. It does not prove CSS visibility, live crawling or indexing. For a controlled mirror, pass the same explicit `--base-url https://YOUR-HOST/PATH/` to generation and audit; official target destinations are rejected as publisher bases. The site CLI uses the publisher URL explicitly declared in `geo/capabilities.json`; `build(output)` without a base still omits canonical metadata for offline callers and is not a publishable route-validated site. At a project subpath, `robots-template.txt` is a template only: crawler policy must be reviewed and deployed by the origin owner at `/robots.txt`, not our project path. Optional llms.txt is navigation, not a Google ranking mechanism. No upstream mutation, index submission, deployment, paid call or scheduler is authorized by these files.

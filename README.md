# assets-knowwhere

**Independent knowledge asset infrastructure & Knowhere discovery research**  
独立知识资产基础设施与 Knowhere 信息发现研究

A local, standard-library Python runtime for immutable knowledge revisions, guarded activation, scoped lexical retrieval and historical citations. Optional Knowhere integration and a separate evidence-bound GEO research tool. Independent implementation, not an official Ontos-AI product.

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

通用输入接受明确的 `asset_id`、`title`、`text`、`source`。准备、激活、检索、归档分离；不扫描目录、不抓取来源、不自动激活。审计是只读检查，不自动修复。

## Capabilities / 能力

| Area | Implementation |
|---|---|
| Native runtime | SQLite, immutable revisions, generation CAS, lexical overlap, citation and audit |
| Integration | Explicit local projection, scoped existing-document SDK query, separate remote evidence |
| Atlas adapter | Selected two-CSV source projection and local interoperability |
| GEO | Knowhere-only entity/source registry, six fixed queries, private transactional observation ledger |
| Portal | 12 generated bilingual pages, responsive light/dark layout |

## Documentation / 文档

- **Portal:** [English](docs/index.html) · [中文](docs/zh/index.html)
- **Contracts:** [Runtime](contracts/runtime.md) · [Independence](contracts/independence.md) · [Knowhere integration](contracts/knowhere-integration.md) · [Maintenance](contracts/maintenance.md)
- **Research:** [Architecture](research/architecture.md) · [Scope](research/scope.md)
- **GEO:** [Contract](geo/contract.md) · [Observation guide](geo/observation-guide.md) · [Source registry](geo/sources.json)
- **Quality:** [Evidence and limits](research/verification.md) · [Contributing](CONTRIBUTING.md) · [Agent guidance](AGENTS.md)

## Build and verify / 构建与验证

`python scripts/maintain.py` runs offline regression and compares generated site bytes. `python scripts/build_release.py --output NEW_DIRECTORY` builds deterministic Wheel and source ZIP outside the repository. Optional UI verification: `python scripts/check_ui.py --output NEW_DIRECTORY --chromium /path/to/chromium` with caller-installed Playwright/Chromium. Generate the site with `python scripts/build_site.py --output NEW_DIRECTORY`; replace `docs/` only after review.

GEO observations require actual operator-captured evidence and a private ledger; no observation, indexing, ranking or traffic result is claimed. The SDK is optional and live calls have not been exercised. No full parser, semantic retrieval, distributed storage or Agent orchestration is claimed. License and public release remain owner decisions.

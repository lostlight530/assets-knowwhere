# assets-knowwhere

**Independent knowledge asset infrastructure & Knowhere research**  
独立知识资产基础设施与 Knowhere 专项研究

Local, standard-library Python software for versioned knowledge, explicit data adaptation and optional Knowhere interoperability; five research areas produce reusable knowledge, technical evidence and independent product intelligence

**[按问题学习 / Learn by question → HUMAN.md](https://github.com/lostlight530/assets-knowwhere/blob/main/HUMAN.md)** — 五区最新知识、独立文章与实践 / Latest knowledge, standalone articles and practice across five areas

Research peers, Agents, Bots, Crawlers and Scripts: use the research index below. The human guide is available online in the repository, separate from the offline software distribution.

## Research / 科研

| Area | Focus |
|---|---|
| [01 Native knowledge](research/01-native-knowledge/README.md) | Knowledge identity, organization, lifecycle and application / 原生知识 |
| [02 Data adaptation](research/02-data-adaptation/README.md) | Existing data, transformation and derived knowledge / 数据适配 |
| [03 Knowhere integration](research/03-knowhere-integration/README.md) | Interfaces, interoperability and technical experiments / 技术接入 |
| [04 GEO](research/04-generative-engine-optimization/README.md) | Accurate discovery and adoption of Knowhere / 信息发现 |
| [05 Audience & competitive intelligence](research/05-audience-competitive-intelligence/README.md) | Industry, competition, UX/DX/AX and strategy / 产品情报 |

Areas 01–03 retain autonomous governance; 04–05 create external product value for Knowhere through independent research

[Research index](research/README.md) · [Architecture](research/architecture.md) · [Evidence](research/verification.md) · [English portal](docs/index.html) · [中文门户](docs/zh/index.html)

## Run / 使用

Python 3.10+, no native third-party dependencies

```sh
python scripts/maintain.py
python -m examples.native_demo --db demo.sqlite
python -m knowledge_assets --db notes.sqlite --namespace notes prepare guide --title Guide --file README.md --source urn:example:guide
python -m knowledge_assets --db notes.sqlite --namespace notes head guide
```

Use the returned revision and generation with `activate guide REVISION --expected-generation GENERATION`, then `search knowledge`, `read guide REVISION`, `audit` or `archive guide --expected-generation GENERATION` 

The installed command is `assets-knowwhere` (alias `knowhere-assets`); Python imports use `knowledge_assets`. Model Atlas interoperability currently accepts its two explicit CSV inputs. Optional Knowhere SDK: `knowhere-python-sdk==2.2.1`

## Repository map / 全仓分类

| Path | Responsibility |
|---|---|
| `research/` | Five area contracts, materials, analysis, cases and experiments |
| `knowledge_assets/` | Native runtime, adapter and SDK boundary |
| `contracts/` | Shared maintenance |
| `docs/` | Generated bilingual portal and machine-readable references |
| `evidence/` | Historical execution receipts |
| `scripts/`, `tests/`, `examples/` | Build, validation and applications |
| `.github/workflows/` | CI |

## Build / 构建

`python scripts/maintain.py` checks tests, generated content and the source manifest. `python scripts/build_release.py --output NEW_DIRECTORY` builds a Wheel and source ZIP. `python scripts/build_site.py --output NEW_DIRECTORY` generates the portal. Optional browser checks: `python scripts/check_ui.py --output NEW_DIRECTORY --chromium /path/to/chromium`

[Agent guidance](AGENTS.md) · [Contributing](CONTRIBUTING.md) · [Code of Conduct](CODE_OF_CONDUCT.md) · [Security](SECURITY.md) · [Accessibility](ACCESSIBILITY.md) · [Maintenance](contracts/maintenance.md) · [MIT](LICENSE)

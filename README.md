# assets-knowwhere

**Independent knowledge asset infrastructure & Knowhere research**  
独立知识资产基础设施与 Knowhere 专项研究

Local, standard-library Python software for versioned knowledge, explicit data adaptation and optional Knowhere interoperability; five research areas produce reusable knowledge, technical evidence and independent product intelligence

**[按问题学习 / Learn by question → HUMAN.md](https://github.com/lostlight530/assets-knowwhere/blob/main/HUMAN.md)** — 五区最新知识、独立文章与实践 / Latest knowledge, standalone articles and practice across five areas

Research peers, Agents, Bots, Crawlers and Scripts: use the evidence-first research index below. Human readers can explore standalone bilingual knowledge and practical works through HUMAN. The human guide is available online in the repository, separate from the offline software distribution. Both layers share reliable sources, not an obligation to duplicate each other's outputs

科研复核从证据优先的五区入口进入，人类读者从 HUMAN 按专业问题阅读独立双语知识与实践，两层共享可靠来源而不强制逐项同步

## Research / 科研

See the [daily and ten-day record matrix](contracts/maintenance.md#daily-and-ten-day-records--日度与十天周期) for the two publication cadences / 日度与十天按需记录分开，见维护矩阵

| Area | Focus |
|---|---|
| [01 Native knowledge](research/01-native-knowledge/README.md) | Knowledge identity, organization, lifecycle and application / 原生知识 |
| [02 Data adaptation](research/02-data-adaptation/README.md) | Existing data, transformation and derived knowledge / 数据适配 |
| [03 Knowhere integration](research/03-knowhere-integration/README.md) | Interfaces, interoperability and technical experiments / 技术接入 |
| [04 GEO](research/04-generative-engine-optimization/README.md) | Accurate discovery and adoption of Knowhere / 信息发现 |
| [05 Audience & competitive intelligence](research/05-audience-competitive-intelligence/README.md) | Industry, competition, UX/DX/AX and strategy / 产品情报 |

Areas 01–03 retain autonomous governance; 04–05 create external product value for Knowhere through independent research

[Research index](research/README.md) · [Architecture](research/architecture.md) · [Evidence](research/verification.md) · [English portal](docs/index.html) · [中文门户](docs/zh/index.html)

The [public portal](https://lostlight530.github.io/assets-knowwhere/) and [中文门户](https://lostlight530.github.io/assets-knowwhere/zh/index.html) offer two audience routes, expandable five-area navigation and four local lifecycle explanations. These native HTML disclosures open documentation rather than executing commands; the generated site remains a projection of its builder and the authoritative records.

公开门户从人类阅读与科研复核双入口展开五区导航和四类本地生命周期操作说明，展开内容仅用于阅读，不触发运行或外部服务；由既有生成器与权威文档维护

The [January 2 increment](research/README.md#january-2-professional-and-human-increment--1-月-2-日专业科研与人类知识) links the five separately scoped research receipts and 21 new dated owners, including seven independent bilingual human works. The cumulative archive is 693 dated owners. The [January 1 baseline](research/README.md#january-1-professional-and-human-increment--1-月-1-日专业科研与人类知识) retains its own observed cutoff of 672. Neither archive count establishes external execution, acceptance or a live GEO observation.

## Run / 使用

Python 3.10+, no third-party dependencies for the native runtime / 原生运行时不依赖第三方包

### Installed CLI / 安装后使用

With an existing local Wheel, install it in an isolated environment from any directory. The example needs only a text file you create, not a repository checkout / 用已有的本地 Wheel 在虚拟环境中安装，示例无需克隆仓库

```sh
python -m pip install /path/to/assets_knowwhere-0.1.0-py3-none-any.whl
printf '%s\n' 'A local knowledge asset' > guide.txt
assets-knowwhere --db notes.sqlite --namespace notes prepare guide --title Guide --file guide.txt --source urn:example:guide
assets-knowwhere --db notes.sqlite --namespace notes head guide
```

On a new database, use the revision from `prepare` and generation `0` from `head`:

```sh
assets-knowwhere --db notes.sqlite --namespace notes activate guide REVISION --expected-generation 0
assets-knowwhere --db notes.sqlite --namespace notes search knowledge
assets-knowwhere --db notes.sqlite --namespace notes audit
```

`read guide REVISION` retrieves a specific old revision by identifier even after the active head changes. The alias is `knowhere-assets`; Python imports use `knowledge_assets` / 历史版本按修订标识读取，不随活跃版本切换而消失

### Native CLI result and store boundaries / 原生命令结果与存储边界

- `prepare` is the only native command that initializes a missing store. `head`, `read`, `search` and `audit` open an existing database read-only; `activate` and `archive` open it for updates without creating it / 仅 prepare 可初始化缺失库，读取与审计使用只读方式，激活与归档仅更新现有库
- `activate` and `archive` require the explicitly observed generation; stale generations fail, and an unchanged head does not advance its generation. Archiving removes the active head revision without deleting retained revisions / 激活与归档要求明确世代号，过期世代拒绝，目标不变时不增加世代；归档保留历史修订
- Search is lexical, with `--empty-scope` returning no results and `--exclude` taking precedence over an inclusion list. Namespace is a logical filter, not a filesystem security boundary / 搜索为词项匹配，空范围无结果且排除优先，命名空间不是文件访问安全边界
- The native CLI returns 1 for an audit JSON with `status: FAILED` and 2 on caught input/store errors. Audit checks the local namespace snapshot without repair; status PASS is not proof of external evidence authenticity / 本地审计失败返回1，捕获输入或存储错误返回2；审计不自动修复，也不验证外部证据真伪

See [native runtime](knowledge_assets/assets.py), [command adapter](knowledge_assets/asset_cli.py) and [store regressions](tests/test_assets.py) / 原生实现、CLI 与既有回归路径

### Source checkout / 源码目录

```sh
python scripts/maintain.py
python -m examples.native_demo --db demo.sqlite
```

Model Atlas interoperability takes two explicit CSV inputs; it does not import or activate data automatically. The Knowhere integration is optional and declares `knowhere-python-sdk==2.2.1` / Model Atlas 适配以两份显式 CSV 为输入；Knowhere 接入不是本地运行的前置条件

## Release and archive identity / 版本与归档身份

The repository's archived software family is [10.5281/zenodo.25039826](https://doi.org/10.5281/zenodo.25039826). The [2026-12-31 knowledge snapshot](https://github.com/lostlight530/assets-knowwhere/releases/tag/knowledge-snapshot-2026-12-31) has the version DOI [10.5281/zenodo.25827828](https://doi.org/10.5281/zenodo.25827828). It is a dated research repository archive, not a Python distribution upgrade. [CITATION.cff](https://github.com/lostlight530/assets-knowwhere/blob/531a6c44e6b93441ec792a23ee321a575c026aac/CITATION.cff) preserves the v0.1.0 software release citation.

软件家族与日期归档版本分别使用概念 DOI 和版本 DOI；12 月 31 日知识快照不是 Python 软件包升级，既有 v0.1.0 引用保持不变

## Repository map / 全仓分类

| Path | Responsibility |
|---|---|
| `research/` | Five area contracts, materials, analysis, cases and experiments |
| `knowledge_assets/` | Native runtime, adapter and SDK boundary |
| `contracts/` | Shared maintenance |
| `docs/` | Generated bilingual portal and machine-readable references |
| `evidence/` | Initial fixed verification, interoperability and browser receipts; [historical evidence index](research/verification.md#historical-receipts) (not the dated five-area research evidence) |
| `scripts/`, `tests/`, `examples/` | Build, validation and applications |
| `.github/workflows/` | CI |

### Directory routes and maintenance boundary / 目录入口与边界

- [Historical evidence](https://github.com/lostlight530/assets-knowwhere/blob/main/evidence/README.md) and [browser witnesses](https://github.com/lostlight530/assets-knowwhere/blob/main/evidence/ui/README.md) explain fixed initial receipts
- [Examples](https://github.com/lostlight530/assets-knowwhere/blob/main/examples/README.md) distinguishes local demonstration and explicit optional remote query
- [Scripts](https://github.com/lostlight530/assets-knowwhere/blob/main/scripts/README.md), [tests](https://github.com/lostlight530/assets-knowwhere/blob/main/tests/README.md) and [GitHub infrastructure](https://github.com/lostlight530/assets-knowwhere/blob/main/.github/INDEX.md) explain the existing engineering entrypoints
- [Shared maintenance](contracts/maintenance.md) and the [five-area index](research/README.md) own research, package and verification boundaries. Existing area guides explain dated folders, and independent on-demand directories have Git-only landing guides

Generated docs/ and Chinese projections derive from reviewed registry facts and the site builder; knowledge_assets/, scripts/, tests/ and .github/ remain engineering-controlled namespaces. Keep unrelated navigation out of generated, package, fixture and dated-record directories. Update owners on material contract or content changes, not merely elapsed time.

## Build / 构建

`python scripts/maintain.py` checks tests, generated content and the source manifest. `python scripts/build_release.py --output NEW_DIRECTORY` builds the deterministic offline Wheel, an allowlisted research source ZIP, and their SHA-256 checksums outside the checkout. The research ZIP is not the standard Python sdist / 离线 Wheel 用于安装，研究源码 ZIP 按白名单保留材料，标准 sdist 用于重建 Python 包

Run the full maintenance gate from a full Git checkout, not the research ZIP. The ZIP can rebuild the allowlisted release artifacts, but its omitted GitHub-only research pages and `HUMAN.md` are still targets of the checkout-wide navigation check. A byte-identical rebuild does not certify offline availability of every GitHub link

全仓维护应在完整 Git 检出中执行，不在研究 ZIP 中判定通过；研究 ZIP 能重建白名单内的产物，但不包含全仓链接检查会访问的部分 GitHub 专属档案与 `HUMAN.md`；重建字节一致不表示 GitHub 链接都可离线访问

`python scripts/build_site.py --output NEW_DIRECTORY` generates the bilingual portal independently. Optional browser checks: `python scripts/check_ui.py --output NEW_DIRECTORY --chromium /path/to/chromium`

[Package verification / Python 包验证](research/verification.md#python-package-verification) covers the offline and standard installation paths. Building these artifacts does not publish them to a registry / 本地构建不等于公开发布

[Agent guidance](AGENTS.md) · [Contributing](CONTRIBUTING.md) · [Code of Conduct](CODE_OF_CONDUCT.md) · [Security](SECURITY.md) · [Accessibility](ACCESSIBILITY.md) · [Maintenance](contracts/maintenance.md) · [MIT](LICENSE)

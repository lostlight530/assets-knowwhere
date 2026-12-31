# Maintenance / 全仓维护

## Research and ownership

The five areas maintain their own contracts and research assets; [architecture](../research/architecture.md) defines their relationships. Use the [research index](../research/README.md) to locate materials, analysis, cases, experiments and evidence. Research depth follows the evidence; archive cadence follows the classification below

## Evidence and review

Identify source/version, actual review or execution date, method, result and material limits. Preserve historical receipts and original source identities. Separate documented facts, inference, fixture execution and live acceptance. Read-only review does not authorize mutations; an unchanged review needs no commit. Use NOT_EXECUTED, UNKNOWN or BLOCKED where appropriate

Repository traffic, owner-controlled activity, GEO observations, integration acceptance and adoption have separate denominators and attribution. Keep raw aggregates intact; do not estimate external net traffic or identify people from unique-cloner counts

## Record responsibilities / 记录职责

| Record / 记录 | Public purpose / 公开职责 |
|---|---|
| Analysis / 分析 | Research question, method, source-bound reasoning, results and limitations / 研究问题、方法、来源关联分析、结果与边界 |
| Materials and evidence / 材料与证据 | Original source identity, version, observation or replay fields and provenance / 原始来源身份、版本、观测或复算字段及溯源 |
| Cases and strategy / 个案与策略 | Bounded examples, alternatives, counterevidence and decision implications / 有界案例、替代解释、反证与决策含义 |
| Content / 人类知识 | Self-contained bilingual explanation, concepts, mechanisms, examples and applicability / 中英文独立完整表达、概念、机制、实例与适用范围 |
| Practice / 人类实践 | Usable application or worksheet with explicit inputs, method, results and evidence status / 可使用的实际应用或工作表，明确输入、方法、结果与证据状态 |
| Experiments, registry and observation / 实验、注册表与观测 | Owning cycle records for material evidence, actual execution or source reconciliation / 归属实质证据、真实执行或来源对账的周期主记录 |

Professional research serves researchers and machine-assisted review with concise, source-bound questions, methods, data, calculations, findings and their limits. Human knowledge serves independent reading and practical application: each Chinese and English treatment should be complete in its own right, explain relevant mechanisms and examples, and distinguish actual execution from illustrative or unexecuted work. The two layers may develop independently and need not mirror each other

专业科研面向研究者与机器辅助复核，重视来源、方法、数据、计算、发现和边界的充分证据表达；人类知识面向独立阅读和实际应用，中文与英文各自完整表达，结合适用机制与实例，区分真实执行、教学示例和待执行事项；两层可以独立发展，不要求内容逐项同步

Review the record against its own purpose and actual evidence, not against another layer's format or length. Preserve dated originals and distinguish content extension from additional scientific execution / 按各自职责和实际证据核验，不以另一层格式或篇幅代替质量；保留历史记录，区分内容扩展与新增科研执行

## Engineering

- Update authoritative sources and relevant tests; regenerate public output and refresh the allowlisted SHA-256 manifest
- For changes to an allowlisted Markdown owner, verify destination closure in both Git and the source ZIP before pushing: relative links must resolve to a member or directory of the explicit allowlist; links to Git-only daily/cycle records use the correct absolute repository URL (fixed commit for frozen evidence). Check the current Git target separately; an absolute URL is not a release member. Run the existing `python -m unittest discover -s tests -p test_quality.py` and `python -m unittest discover -s tests -p test_release.py` before the complete maintenance check; do not add files to the allowlist to conceal missing targets
- Run `python scripts/maintain.py --preflight` to classify source ZIP relative links and verify the exact source manifest before opening a PR. `GIT_ONLY_TARGET` identifies a repository member outside the release allowlist; `MISSING_REPOSITORY_TARGET` and `OUTSIDE_RELEASE_ROOT` remain blocking errors. Use the corresponding canonical locator, do not widen the release scope. The full maintenance command also runs this preflight before tests
- Run `python scripts/maintain.py`; verify affected languages/viewports for visual changes; build packages outside the source tree
- GitHub verification runs the Python 3.10–3.12 matrix on pull requests, pushes to main and explicit dispatch. Intermediate topic-branch pushes do not run a redundant matrix; pre-PR validation is local or explicitly dispatched
- Keep credentials, private inputs, observations, working databases and intermediate archives outside public sources
- External operations and publication require appropriate authorization; preserve source licenses
- Chinese maintained prose uses line breaks or semicolons; historical evidence remains verbatim

[Evidence index](../research/verification.md) · [Contribution workflow](../CONTRIBUTING.md)

## Daily and ten-day records / 日度与十天周期

| Area / 区域 | Daily, one record per directory / 日度每目录一份 | As-needed, one record per ten-day cycle / 按需每十天一份 |
|---|---|---|
| 01 | `analysis`, `materials`, `cases`, `content` | None / 无 |
| 02 | `analysis`, `materials`, `cases`, `content` | `experiments` |
| 03 | `analysis`, `evidence`, `content` | `experiments` |
| 04 | `analysis`, `materials`, `content`, `practice` | `registry`, `observation` |
| 05 | `analysis`, `materials`, `cases`, `strategy`, `content`, `practice` | `experiments` |

For actual cycle owners and dated coverage, see the [research index](../research/README.md#daily-and-ten-day-index--日度与十天周期索引) / 各周期主记录与截至日期的覆盖情况统一由科研索引维护

Use Asia/Shanghai logical dates. The first reconciled ten-day window is December 1–10 inclusive. For each subsequent ten-day window, use one owning record per listed as-needed area and category when there is material evidence; append within it instead of creating daily siblings. Empty or unexecuted work is not upgraded into a result

Year rollover retains the same five area directories and daily owner positions. A 2027 date enters the existing directory when its substantive record is ready, without relocating 2026 files. The ten-day sequence does not reset at midnight on January 1: 2026-12-31 to 2027-01-09 is one inclusive window, followed by 2027-01-10 to 2027-01-19. Keep the full start/end dates in the existing cycle filename, open an eligible category only when evidence warrants it, and retain previous owners at their actual states.

跨年仍使用原五区日度目录及职责，2027 日期文件按实际形成时间归档，不搬迁 2026 原件；十天周期不因 1 月 1 日重置，2026-12-31 至 2027-01-09 为同一窗口，随后 2027-01-10 至 2027-01-19；沿用包含完整起止日期的周期主档命名，按实质证据启用对应类别，保留此前主档原状态

Daily archive presence is not execution or acceptance. The dated record identifies the logical research date; preserve actual collection, execution, review and filing dates separately. Historical receipts, scripts, failures and registry sources remain available and do not multiply the cycle count

逻辑日期用北京时间，首个对账周期为 12 月 1–10 日（含首尾）；后续每十天，按需类有实质材料才启用对应周期记录，同一周期只维护这一份，不拆成日文件；未执行或无有效结果不写成完成

日度文件存在不代表执行或验收；逻辑日期与实际采集、执行、复核和归档时间分别保留；历史回执、脚本、失败和正式注册表原样留存，不重复计周期

A dated Markdown reading or worksheet is the daily owner. Existing companion scripts are supporting assets, not a second daily record / 日期对应的 Markdown 文章或工作表是日度主文件，已有辅助脚本不另计一份日度记录

# Maintenance / 全仓维护

## Research and ownership

The five areas maintain their own contracts and research assets; [architecture](../research/architecture.md) defines their relationships. Use the [research index](../research/README.md) to locate materials, analysis, cases, experiments and evidence. Research depth follows the evidence; archive cadence follows the classification below

## Evidence and review

Identify source/version, actual review or execution date, method, result and material limits. Preserve historical receipts and original source identities. Separate documented facts, inference, fixture execution and live acceptance. Read-only review does not authorize mutations; an unchanged review needs no commit. Use NOT_EXECUTED, UNKNOWN or BLOCKED where appropriate

Repository traffic, owner-controlled activity, GEO observations, integration acceptance and adoption have separate denominators and attribution. Keep raw aggregates intact; do not estimate external net traffic or identify people from unique-cloner counts

## Engineering

- Update authoritative sources and relevant tests; regenerate public output and refresh the allowlisted SHA-256 manifest
- For changes to an allowlisted Markdown owner, verify destination closure in both Git and the source ZIP before pushing: relative links must resolve to a member or directory of the explicit allowlist; links to Git-only daily/cycle records use the correct absolute repository URL (fixed commit for frozen evidence). Check the current Git target separately; an absolute URL is not a release member. Run the existing `python -m unittest discover -s tests -p test_quality.py` and `python -m unittest discover -s tests -p test_release.py` before the complete maintenance check; do not add files to the allowlist to conceal missing targets
- Run `python scripts/maintain.py`; verify affected languages/viewports for visual changes; build packages outside the source tree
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

Daily archive presence is not execution or acceptance. The dated record identifies the logical research date; preserve actual collection, execution, review and filing dates separately. Historical receipts, scripts, failures and registry sources remain available and do not multiply the cycle count

逻辑日期用北京时间，首个对账周期为 12 月 1–10 日（含首尾）。后续每十天，按需类有实质材料才启用对应周期记录，同一周期只维护这一份，不拆成日文件。未执行或无有效结果不写成完成

日度文件存在不代表执行或验收。逻辑日期与实际采集、执行、复核和归档时间分别保留；历史回执、脚本、失败和正式注册表原样留存，不重复计周期

A dated Markdown reading or worksheet is the daily owner. Existing companion scripts are supporting assets, not a second daily record / 日期对应的 Markdown 文章或工作表是日度主文件，已有辅助脚本不另计一份日度记录

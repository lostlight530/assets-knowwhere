# Contributing / 贡献

Choose the relevant [research area](research/README.md), identify a substantive improvement and update its authoritative source. Follow [maintenance](contracts/maintenance.md) for verification and publication, [agent guidance](AGENTS.md) for collaboration and the [pull request template](.github/pull_request_template.md) for review evidence

## Community standards

- Follow the [Code of Conduct](CODE_OF_CONDUCT.md)
- Report suspected vulnerabilities using the private route in the [Security Policy](SECURITY.md), not a public issue
- Report accessibility barriers through the Accessibility issue form and see [ACCESSIBILITY.md](ACCESSIBILITY.md)
- Use the issue forms for reproducible bugs and research proposals

## Research and evidence

Keep the five areas independently governed. Distinguish source material, derived analysis, human-facing knowledge, software behavior and external product acceptance. Pin source versions and commits, preserve denominators and negative results, and label synthetic examples or unexecuted work honestly

Review professional research for sufficiency and reproducibility of evidence. Review human works for independently readable Chinese and English explanations, useful examples and clearly labelled practice outcomes

科研层核验充分证据与可复现性，人类层核验中英文独立阅读价值、有效实例和明确的实践结果

In a contribution or review, name the changed area, knowledge layer and owning path. For an existing record use the [cadence matrix](contracts/maintenance.md#daily-and-ten-day-records--日度与十天周期) to find its daily or on-demand ten-day owner; a companion artifact is not another record. A proposed change does not imply an observation, execution or accepted result

Review at an exact revision and name the evidence actually checked. Separate contributor readback, independent review and any actual replay; a merged PR is not independent acceptance. If the change is visible on GitHub only, do not imply it was included in the allowlisted source ZIP or wheel

中文：提案和复核注明区域、层级、主文件及日度或按需周期归属；只报告实际检查，合并不代表独立验收，GitHub 可见不等于进入源码包或 Wheel

Do not add files merely to fill a date. Prefer a substantive correction or extension in the authoritative location, preserve earlier evidence and avoid duplicating historical records

## Changes and verification

Run the checks relevant to the changed paths. For changes covered by the repository-wide contract, run:

```sh
python scripts/maintain.py
```

For release-source changes, also verify the explicit source allowlist and SHA256SUMS.txt. For portal changes, inspect generated English and Chinese pages and relevant responsive or keyboard behavior

Original contributions use [MIT](LICENSE); cited third-party material retains its own license

中文：按领域贡献知识、实验、案例、工具或软件改进；在权威位置维护，按实际变更核验；不制造日期配额、虚假执行记录或未经授权的外部操作

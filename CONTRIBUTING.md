# Contributing / 贡献

Choose the relevant [research area](research/README.md), identify a substantive improvement and update its authoritative source. Follow [maintenance](contracts/maintenance.md) for verification and publication, [agent guidance](AGENTS.md) for collaboration and the [pull request template](.github/pull_request_template.md) for review evidence

## Community standards

- Follow the [Code of Conduct](CODE_OF_CONDUCT.md)
- Report suspected vulnerabilities using the private route in the [Security Policy](SECURITY.md), not a public issue
- Report accessibility barriers through the Accessibility issue form and see [ACCESSIBILITY.md](ACCESSIBILITY.md)
- Use the issue forms for reproducible bugs and research proposals

## Research and evidence

Keep the five areas independently governed. Distinguish source material, derived analysis, human-facing knowledge, software behavior and external product acceptance. Pin source versions and commits, preserve denominators and negative results, and label synthetic examples or unexecuted work honestly

Do not add files merely to fill a date. Prefer a substantive correction or extension in the authoritative location, preserve earlier evidence and avoid duplicating historical records

## Changes and verification

Run the checks relevant to the changed paths. For changes covered by the repository-wide contract, run:

```sh
python scripts/maintain.py
```

For release-source changes, also verify the explicit source allowlist and SHA256SUMS.txt. For portal changes, inspect generated English and Chinese pages and relevant responsive or keyboard behavior

Original contributions use [MIT](LICENSE); cited third-party material retains its own license

中文：按领域贡献知识、实验、案例、工具或软件改进；在权威位置维护，按实际变更核验；不制造日期配额、虚假执行记录或未经授权的外部操作

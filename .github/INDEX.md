# GitHub infrastructure / GitHub 基础设施

- [workflows/verify.yml](workflows/verify.yml) is the actual repository-local verification matrix and its event contract; it does not harvest research data or establish live GEO execution
- [ISSUE_TEMPLATE/](ISSUE_TEMPLATE/) contains repository issue forms and configuration, not research records
- [pull_request_template.md](pull_request_template.md) defines bounded review and evidence expectations

Follow the [contribution guide](../CONTRIBUTING.md) and [maintenance contract](../contracts/maintenance.md). Update this infrastructure only for an approved workflow or intake contract change; no new task, provider or schedule is implied. Do not place prose files inside workflow/form namespaces because those paths are machine-consumed. This landing page is Git-only and not a new source archive member.

中文：GitHub 目录负责验证与贡献入口，不在工作流或表单目录混放说明文件，不把 CI 结论替代科研验收

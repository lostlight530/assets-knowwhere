# Contributing / 贡献指引

Contributions to this MIT-licensed independent project may improve knowledge materials, data-adaptation analysis, integration examples, discovery references, audience and competitive research or software behavior. Start from a concrete contribution and its supporting evidence. Use the [repository map](README.md#repository-map--全仓分类), [agent boundaries](AGENTS.md) and [maintenance responsibilities](contracts/maintenance.md); module contracts own detailed requirements.

- Documentation: edit the maintained source, merge repeated explanations, check local links and affected checksum entries. Do not invent new test receipts
- Behavior: add meaningful positive/negative regression and run `python scripts/maintain.py`
- Public pages: change the generator/source data, regenerate output, and review affected languages/viewports; do not hand-edit generated copies
- Packages: build in a new directory outside the repository. Keep private documents, credentials, databases, raw GEO evidence and intermediate archives out of source
- External actions: verify rights and destination authorization before service calls, publication or upstream changes

中文：先明确实际需要，再改对应来源；规范集中维护，生成物按来源重建，历史证据保留原范围；文档整理不机械新增测试，行为变化才做相应回归；授权与许可不因贡献流程自动扩大

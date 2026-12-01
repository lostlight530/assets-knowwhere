# Contributing / 贡献指引

This is an independent project, not the official Knowhere product. Start with a reproducible issue, expected behavior, scope and evidence. Follow [AGENTS.md](AGENTS.md) and the [maintenance contract](contracts/maintenance.md).

Add positive and negative regression tests; run `python scripts/maintain.py`. Rebuild generated pages and verify both languages after UI changes. Build releases into a fresh external directory. Do not include private documents, credentials, runtime databases or private GEO evidence. No upstream registry changes or service calls without appropriate authorization. License selection remains with the owner; this document does not grant redistribution rights.

中文：先复现问题、明确边界与预期；补充正负测试，核验生成页面；外部操作需要授权，构建产物放在仓库外，许可证由所有者决定；

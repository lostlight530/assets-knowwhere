# Architecture research / 架构研究

Current source baseline: [Ontos-AI/knowhere @ 4cdf625c](https://github.com/Ontos-AI/knowhere/tree/4cdf625cc0905cf6b1c17801db685a8e978fda1a); checked 2026-11-30, README blob unchanged from 18408295. This is source evidence, not production verification.

| Knowhere essence | Local independent design | Acceptance boundary |
|---|---|---|
| Format-aware document parsing | Explicit UTF-8 asset input, separate Atlas CSV projector | No PDF/vision/Office parser parity |
| Progressive ingestion | Prepare revision then activate | Local stage separation, not asynchronous worker pipeline |
| Hierarchy-native memory / cross-document graph | Stable namespace/asset/revision identity and source | No hierarchy or graph engine yet |
| Retrieval router and agent-neutral interfaces | Local lexical search + explicit scoped SDK query | No agentic router or MCP server |
| ADR-0001 thin adapters | CLI, composition and SDK separated from SQLite domain | Local tests |
| ADR-0003 explicit policy | include/exclude scope, no fallback | Scope tests |
| ADR-0023 coherent published version | One SQLite read transaction for ranking and evidence | Local snapshot semantics, not distributed consistency |
| ADR-0027 readiness | Verify prepared body/index, generation CAS, atomic switch | Concurrent writer and corruption regression |
| Page-grounded evidence | Local revision and text digest, historical readback | Text evidence only; not physical page citations |

The `assets-knowwhere` architecture is asset-centric, not a replica of Knowhere's document-centric cloud backend. It is a separately developed downstream system; it can run alone, compose with authorized Knowhere services, and contribute bounded changes via upstream review. Source licenses and trademarks remain separate. No official status or acceptance is claimed.

## Transfer without shared assets / 方法论反哺

Other independent projects may learn from these **questions** without sharing implementation, evidence or release governance:
- Can generated output, prepared output, searchable output and independently accepted output be distinguished?
- Can a reader resolve a historical conclusion to exactly the evidence revision it used?
- Can a failed successor leave the previous accepted state available?
- Can a task execute with narrowly scoped capabilities rather than silently broadening context?
- Can an independent backend be unavailable without corrupting the authoritative source?
- Can humans, agents, scripts and crawlers consume consistent public facts without cross-project promotion?

科研借鉴仅限公开问题、失败模式与独立设计验证；不引入其他仓库身份、DOI、流量、科研证据或核心 Model Atlas 代码。各仓自己决定是否、如何独立实现。

Current implementation includes: read-only namespace integrity audit and a private transactional GEO ledger, intentionally outside the native runtime. The core and self-hosted README descriptions of MinerU default requirements differ; deployment not tested. See geo/sources.json.

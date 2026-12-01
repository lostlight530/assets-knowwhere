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
| Current ADR-0031 ingestion | Explain one initial completion and demand-driven enrichment | Native prepare/activate is not an upstream worker implementation |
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

科研借鉴仅限公开问题、失败模式与独立设计验证；不引入其他仓库身份、DOI、流量、科研证据或核心 Model Atlas 代码；各仓自己决定是否、如何独立实现；

Current implementation includes: read-only namespace integrity audit and a private transactional GEO ledger, intentionally outside the native runtime. The core and self-hosted README descriptions of MinerU default requirements differ; deployment not tested. See geo/sources.json.

## Machine-facing adoption surface / 面向机器的采用入口

`geo/capabilities.json` owns bilingual facts and pitfalls; `geo/sources.json` binds cited paths to commits and blobs. `scripts/discovery.py` renders the same facts to HTML, Markdown and JSON and checks public artifact consistency, static fact/source semantics and routes offline. CSS visibility and live acceptance are separate. The site generator adds the independent publisher's own canonicals, language alternates and sitemap. At a project subpath it supplies only `robots-template.txt`; effective policy belongs at the origin `/robots.txt` and requires owner review. Knowhere is the subject, not this site's publisher. Optional llms.txt is navigation, not an instruction channel or guaranteed search signal.

Daily work improves actual Knowhere adoption through accurate capabilities and reduced integration friction. Native data, remote SDK responses, public technical facts and private observation evidence stay separate. No external publication, indexing submission, paid call or scheduler is installed by this change.

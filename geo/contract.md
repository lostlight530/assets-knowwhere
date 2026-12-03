# GEO · Knowhere discovery contract

**Target: Ontos-AI/knowhere, not the downstream project `assets-knowwhere`.**

## Purpose and technical foundation / 目标与技术基础

GEO (Generative Engine Optimization) improves accurate discovery, understanding and adoption of Knowhere in relevant technical contexts. Useful source-attributed facts, official destinations and practical integration guidance are the primary public assets. [Knowhere integration](../contracts/knowhere-integration.md) supplies technical findings and application cases; discovery observations can identify information and adoption barriers.

The web-facing surface complements conventional search and information retrieval, entity identification, software ecosystem distribution and developer experience. Accurate references may support citation and knowledge diffusion; actual network effects or causal adoption improvement require independent evidence. Search discovery, crawling, indexing, retrieval, citation, training, clicks and actual use are distinct.

Machine artifacts and visible pages share `capabilities.json` facts and pinned sources. Canonicals identify our independent reference pages; links identify upstream ownership. Content is descriptive and useful, with no hidden recommendations, cloaking, fabricated popularity or official impersonation. [Public practice references](practices.json) distinguish platform guidance and research. llms.txt is optional navigation, not a required Google Search mechanism.

中文：以 GEO 为主研究 Knowhere 的准确发现、理解、引用与采用，真实接入知识支撑公开技术资料；与搜索、实体发现、生态分发及知识传播相互补充；网络效应及采用增长须由真实证据验证

Primary: official repository, website and documentation. Target ecosystem: official Python/Node SDK repositories and package entries, self-hosted repository and Dashboard. Organization and HipoHipo are contextual references only. Thirteen registry entries: three primary, six ecosystem, one owner, three related. Only the first two scopes count as official target destinations.

唯一目标为 Knowhere；下游软件、Model Atlas、HipoHipo 不计入目标；官方入口与背景入口分别归类

Keep six fixed bilingual queries and the dated upstream source snapshot. Record actual observations separately by query, engine, model, locale, region, mode, session freshness and date; preserve evidence hash. Mention, first recommendation, exact primary destination, target ecosystem destination, click and adoption are distinct. Rates use valid OBSERVED rows only; failures/blocks separate. Related links do not count. No traffic or adoption inference. No observation = NOT_EXECUTED. An offline fixture is not an observation.

## Current registry and evidence protocol

2026-11-30: 13 destinations = 3 primary + 6 ecosystem (including Dashboard) + 4 context-only. Six original query texts remain byte-identical. Registry scope changes must not retroactively alter observations.

[The operator guide](observation-guide.md) owns capture, append, readback, grouping and conservative URL classification steps; [the record schema](observation.schema.json) owns the public record format. Use `scripts/geo_ledger.py` for new private observations; exact snapshots, evidence and context are committed together. Fixtures are excluded and failed/blocked results do not enter observed-result denominators.

中文：操作步骤只在指南维护；固定来源与问题、原始证据和上下文必须可回读；账本事务不等于来源不可伪造，私有观测不进入公开源码或站点；没有实际观测就保持 NOT_EXECUTED

The legacy JSONL interface `scripts/observe.py` is retained for compatibility, not interchangeable with the SQLite ledger. Do not merge their statistics or reinterpret historical observations against a new registry; JSONL append is not claimed crash-proof.

## Current practice / 当前实践

The December 2 [practice registry](practices.json) includes Google's December 1 guidance on useful contributions to public information discussions and new Search Console generative AI measurement. Area 05 supplies independent requirements and comparative knowledge, separate from the capability catalog. The original query corpus and observation ledger are unchanged.

## December 3 control-scope review / 12 月 3 日控制范围研究

Source: [Google generative AI content controls](https://developers.google.com/search/docs/fundamentals/gen-ai-controls), last updated 2026-11-24 UTC; reviewed 2026-12-03. Search generative AI grounding/display has a Search Console setting; Google-Extended addresses specified non-Search uses/training and is not a Search ranking signal; noindex and preview controls have separate page-level effects. Discovery, crawling, indexing, grounding and training must not be inferred from one another. The early-2027 shared training-preference signal is a stated future plan, not current verified support.

No property setting, origin robots file or page-level restriction was changed. The project subpath cannot establish origin policy. No live indexing, citation, traffic attribution or adoption measurement was made. Fixed queries and private observation ledger remain unchanged.

中文：Google 生成式搜索展示控制、Google-Extended、索引与摘要控制分别解释；不把允许访问推定为收录、引用或训练。此次只阅读官方指导，不变更站点配置或生成实际观测数据。

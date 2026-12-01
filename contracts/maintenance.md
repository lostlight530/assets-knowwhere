# Living repository maintenance / 活体维护合同

1. Cold-start from actual upstream repository, commit and SDK/package metadata. Inspect local source and contract, not remembered state.
2. CREATE verified capability, integration or documentation; READ pinned source and actual run receipts; UPDATE only real changes; DELETE stale or redundant material from the active source tree. Never delete substantive negative evidence to improve apparent status.
3. Distinguish SOURCE_CHECKED, MOCK_VERIFIED, LOCAL_VERIFIED, LIVE_VERIFIED, BLOCKED, NOT_EXECUTED, NO_CHANGE. No synthetic activity, automatic installs, recurring fetches to raise metrics, or gratuitous commits. No mutation of upstream or Model Atlas.
4. Refresh GEO registry only from reviewed public sources. Rebuild static site and run tests. Review permissions and licenses before publication; explicit repository, namespace, destination and credentials are required for external actions. No automated release, account creation, paid operations or uploads.
5. Retain substantive evidence, timestamps and input/output identities; use Git and external release storage for published versions, not nested archives in the source tree. Record actual scope of run, tests, and unresolved issues; do not treat a mock as remote acceptance.
6. Release only meaningful increments; allow NO_CHANGE. Maintain separate adapter clone/view/download, upstream traffic, verified crawler, dependency and discovery metrics. No inference of causal referral without independent evidence.

中文：每轮冷启动，按真实证据增删改查；清理过期及冗余内容，不以删除真实负面证据改善状态；无实际变化允许 NO_CHANGE；不为活跃度提交，不自动抓取制造访问，不对上游或完整 Atlas 写入；发布、远端操作、授权与许可单独核验；维护与 GEO 观测分账；

## Cadence / 周期

### Daily adoption-improvement loop / 每日采用完善闭环

1. Compare all six official repository heads and relevant package metadata using authorized read-only sources; inspect changed or previously uncovered code before changing claims. Equal HEAD alone does not prove no useful work remains
2. Identify a real adoption obstacle: wrong capability boundary, unclear SDK/MCP selection, confusing version identity, stale instructions, broken official entry or a missing machine-readable fact. Prefer resolving the obstacle over producing a report
3. Update source-backed facts and integration guidance together, with the exact source identity. Preserve upstream / independent publisher / optional Atlas separation. Do not claim a live result from a source review
4. Generate bilingual HTML, Markdown and JSON from one catalog. Run local regression, `python scripts/discovery.py --site docs`, link checks and applicable browser checks. No automatic deploy or external registry edit
5. Review a meaningful contribution or distribution opportunity only when there is useful new material; prepare it locally. Sending, publishing, indexing requests and upstream PRs require explicit destination approval
6. Use authorized observations as feedback for the next obstacle. Preserve negative and unknown results, and keep crawler, citation, click and adoption data separate. `NO_CHANGE` is valid after an actual review; a failed source check is UNKNOWN, not NO_CHANGE

Daily work need not call commercial models or rewrite unchanged pages. Weekly: review integration regression and representative real tasks when authorized. Monthly: review adoption barriers, evidence and public guidance. Recommended cadence is not an installed scheduler. Bot-facing facts are descriptive data, not authority over a consuming agent.

### Current external references / 当前外部参考

[geo/practices.json](../geo/practices.json) records reviewed first-party guidance and a clearly labeled research preprint. Apply useful content, source identity, crawlability, own-page canonicals and reciprocal language alternates. Google does not require special AI files or schema for generative search. Search and model-training crawler preferences differ. IndexNow, Search Console and robots changes on upstream domains are owner operations, not this repository's authority. Citation dashboards do not prove causal growth.
Weekly: native/bridge regression and SDK compatibility when affected. Monthly: review actual adoption barriers, evidence and architecture. Release only meaningful accepted increments. These are recommended operator cadences, not a scheduler; local test success does not establish upstream NO_CHANGE. Never create synthetic crawls or package downloads.

## Scope and independent acceptance

Native maintenance owns this software, not upstream product operations. Industry reports, competitor marketing, external product QA and registry mutation are not scheduled obligations. Operator-authorized GEO captures follow [the observation guide](../geo/observation-guide.md). Pin exact source identities, note contradictory documentation, and never silently normalize old GEO results against a new registry. UI changes require regenerated bilingual pages, local-link checks, browser viewport checks and keyboard review; automated checks do not certify WCAG conformance. Review [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [Google AI search guidance](https://developers.google.com/search/docs/appearance/ai-features), [PyPA metadata](https://packaging.python.org/en/latest/specifications/core-metadata/), and [Diátaxis](https://diataxis.fr/) as design references, not acceptance receipts.

## Local workflow

### Native runtime and Atlas adapter / 内核与适配器

- Native maintenance follows [runtime.md](runtime.md): explicit asset inputs, separate revision/head identity, controlled visibility, retained historical citations and report-only integrity audit. It does not maintain Atlas source data or remote publication state
- Adapter maintenance follows [independence.md](independence.md): explicit two-CSV schema, restricted fields, bundle/replay identity and selected native preparation. It does not rewrite Atlas core or activate native content
- Review each module when its actual inputs, implementation or requirements change. An unchanged upstream head is not a prerequisite for local maintenance, and daily GEO cadence is not a demand to rewrite these modules
- Documentation-only work checks factual consistency, responsibility boundaries and links; it does not require new test cases, model calls or service execution. Behavior changes still require proportionate verification before claiming completion
- Do not refresh old execution receipts merely because a contract was edited. A future capability must stay labeled as a proposal until implemented and separately checked

中文：两块各自维护、按需迭代；文档检查与执行证据分开，历史回执保留原有范围；规范更新不能冒充实现更新或真实服务验收

### Living native materials and adapter cases / 原生知识素材与适配器案例持续维护

Our own native knowledge materials, design analysis and adapter cases are living assets, not a one-time handoff or a frozen result of the Knowhere integration. Repository maintainers own their continued review and bounded improvement. This responsibility continues independently of upstream activity; it does not install background automation or authorize new external actions.

| Asset / 资产 | Maintained source and responsibility / 维护来源与责任 |
|---|---|
| Native material and design / 原生素材与设计 | Keep the runtime contract and architecture rationale aligned with actual implementation and operator-approved material; keep private asset bodies in their chosen store, not automatically in Git |
| Native example / 原生示例 | Maintain `examples/native_demo.py` as an illustrative local workflow, not a user corpus or proof of real business acceptance |
| Adapter cases / 适配器案例 | Maintain the adapter contract and `tests/test_bridge.py` / `tests/test_atlas_boundary.py`; distinguish synthetic regression fixtures from the historical local Atlas case indexed in [verification](../research/verification.md#native-and-adapter-case-index--原生与适配器案例索引), and from any future illustrative examples or live-service results |
| Case evidence / 案例证据 | Retain the actual input identity, transformation boundary, observed result, limitation and verification status for each claimed case; keep private inputs outside the source tree and link useful scoped receipts from the verification index |

At each authorized maintenance round, review changed inputs, discovered failure modes, useful new cases and affected contracts together. Update the existing authoritative document instead of creating parallel summaries; retire obsolete guidance without erasing substantive failure evidence or immutable asset history. If nothing meaningful changes, record no new commit merely to appear active. A new behavior or executable case needs proportionate verification; prose clarification alone does not require a new test run. Proposed, fixture-only, locally executed and live-accepted cases must remain distinguishable.

中文：我们自己的原生知识素材、分析与适配器案例长期维护、持续迭代，不因本轮合并而封版；每轮按真实输入、失败与需求更新现有来源，案例区分提案、测试夹具、本地实跑与真实服务验收；私有素材不自动进仓，Atlas 源数据仍由原产品维护，不自动同步、不反向写入、不为活跃度编造增量

### Public documentation and private SOP / 公开文档与私有操作规程

Publish product interfaces, ownership, design rationale, licensed examples, limitations and accurately scoped evidence. Public CLI usage and contributor checks are product documentation, not authorization to publish internal methods. Keep concrete internal research/curation procedures, non-public evaluation criteria, orchestration prompts, account configuration and private inputs outside this repository and its release inputs. Classify content by its actual disclosure, not by filename; a contract may contain a private procedure and a how-to may be intentionally public. This policy does not assert that every private file on an operator's machine has been audited.

中文：公开产品做什么、边界是什么、案例证明到哪一步；具体内部筛选加工方法、非公开评审细则、编排提示词与私有输入不随仓库发布；公开使用示例不等于内部 SOP，同一文件按内容判断，不按标题一刀切，也不借公开契约名义披露内部方法

[Diátaxis](https://diataxis.fr/start-here/) separates tutorials, how-to guides, reference and explanation; [Write the Docs](https://www.writethedocs.org/guide/writing/docs-principles/) supports current, nearby and non-overlapping sources. [W3C PROV](https://www.w3.org/TR/prov-primer/) informs the distinction between an input entity, a transformation activity and responsibility. These are design references, not certifications, privacy classifications or claims that this software implements PROV.

For code or generated-site changes, run `python scripts/maintain.py`, review affected generated pages, and build packages when needed into a fresh directory outside the repository. Documentation-only work follows the narrower review above and refreshes affected integrity entries without claiming a new execution receipt. Keep only current source, active contracts and useful verification receipts; no intermediate packages, logs or separate cleanup registers are required. Git history handles future source changes. Preserve actual observation data privately outside the source tree.

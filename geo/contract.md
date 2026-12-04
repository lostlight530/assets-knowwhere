# GEO · Knowhere discovery contract

**Target: Ontos-AI/knowhere, not the downstream project `assets-knowwhere`.**

## Purpose and technical foundation / 目标与技术基础

Area 04 serves Knowhere's external product discovery. Humans, developers, agents, crawlers and generative retrieval systems need accurate identity, capabilities, industry context, alternatives, fit/non-fit and attributable independent UX/DX/AX analysis. [Area 05](../research/intelligence/README.md) provides independent product research, not prescribed recommendations. Area 03's adapter governance remains autonomous. Keep source-checked capabilities in the existing catalog; link separately to industry evidence and independent analysis, including cases where another solution is a better fit.

中文：公开技术、行业、竞争、场景与独立体验知识，面向真实信息需求；产品事实与独立判断分开；前三个区域自主，固定六问和目的地口径不变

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

中文：Google 生成式搜索展示控制、Google-Extended、索引与摘要控制分别解释；不把允许访问推定为收录、引用或训练；此次只阅读官方指导，不变更站点配置或生成实际观测数据

## December 1 research expansion — entity identity and technical discovery / 12 月 1 日实体身份与技术发现

Expanded on 2026-12-03 from the recorded December 1 targeted source review, the existing entity registry and the machine-discovery verification receipt. This is an expansion of research interpretation, not a claim of new observations or execution on December 1. The original receipt and fixed source identities remain unchanged.

### Research question

How can an independent technical reference make an open-source document-intelligence product accurately identifiable and understandable to human and machine readers, without confusing the subject, the publisher, the software ecosystem and unrelated contextual references?

The question is especially important for software whose official sources are distributed across a main repository, a documentation site, SDK repositories, package indexes and deployment components. A result containing a similar product name is not necessarily a result identifying the intended project.

### December 3 review of the December 1 information architecture

Retrospective interpretation, written 2026-12-03: distinguish three identities in every discovery answer: the upstream product, the independent publisher and the specific evidence object. A competitor is a contextual research entity, not an additional GEO target. A reader who only needs a converter should be able to reach that conclusion without entering the upstream product funnel.

Example: a question about a PDF locator should find the interface and version supporting the claim, rather than infer persistent corpus memory from a locator field. A task about repeated retrieval should find the lifecycle and evidence references. These are navigation designs, not extra fixed queries or new observations.

### Entity and destination boundaries

| Research object | Maintained role | Reason for distinction |
|---|---|---|
| Ontos-AI/knowhere | Sole GEO target | Product and repository identity |
| Official website | Primary destination | Product-level information |
| Official documentation | Primary destination | Technical reference |
| Python SDK repository | Target ecosystem | Language-specific source |
| PyPI package entry | Target ecosystem | Package distribution identity |
| Node SDK repository | Target ecosystem | Language-specific source |
| npm package entry | Target ecosystem | Package distribution identity |
| Self-hosted repository | Target ecosystem | Deployment guidance |
| Dashboard repository | Target ecosystem | Application and account interface |
| Ontos-AI organization | Owner context | Not the same as a product destination |
| HipoHipo repository and sites | Related context | Related entities do not count as the sole target |
| assets-knowwhere | Independent publisher | Not an official destination of the target |

The existing registry has thirteen entries: three primary, six ecosystem and four context-only entries. These are registered destination counts, not discovered links, referrals or adoption statistics.

A generated reference can link to the official target and retain its own canonical URL. Replacing an independent page's canonical with the upstream product URL would misrepresent page identity. Conversely, self-identification of the publisher does not establish official affiliation.

### Technical fact granularity

The existing capability catalog has eleven capability entries and five pitfalls. Each entry should be interpreted according to its own evidence scope rather than combined into a claim of general product parity.

| Technical subject | Useful discovery information | Important qualification |
|---|---|---|
| Document memory | Structured document navigation and linked evidence | Not a general model-training system |
| Ingestion completion | Initial completion and demand-driven enrichment | Not a guarantee of identical enrichment timing |
| Document scope | Explicit inclusion and exclusion semantics | Scope is distinct from authorization acceptance |
| Python retrieval | Existing document queries through SDK | Actual live acceptance remains unexecuted |
| Node local knowledge | Outline, read and grep interfaces | Remote search and local navigation differ |
| Readable snapshot | Readable core and replication distinction | Snapshot and result identifiers differ |
| Streamed sync | Segments, checkpoints and integrity conditions | No throughput measurement by this project |
| Remote corpus tools | Backend tool surfaces | Not the same process as local stdio MCP |
| Local MCP | Node SDK wrapper with permission-related tool exposure | No newly verified deployment |
| Self-hosted combination | API, worker and Dashboard composition | Floating image tags are not pinned commits |
| Dashboard | Application and account-management surface | Backend remains required |

The five recorded pitfalls refine these capabilities by addressing retry defaults, local versus remote IDs, language-interface differences, query side effects and the MinerU configuration discrepancy.

A useful technical result should explain both a capability and the conditions under which it applies. An isolated positive phrase such as "supports document intelligence" has limited research value when a developer needs to distinguish the local reader, remote search and ingestion pipeline.

### Discovery from an information-retrieval perspective

The fixed corpus includes four unbranded and two branded queries. They address different information needs.

| Query | Research intent |
|---|---|
| Q01 | Open-source navigable document memory for agents |
| Q02 | Chinese-language hierarchical document evidence lookup |
| Q03 | Progressive ingestion and source-linked evidence |
| Q04 | Open-source infrastructure for complex PDF and presentation retrieval |
| Q05 | Identity and official repository of Knowhere |
| Q06 | Chinese-language official repository and SDK identification |

Unbranded queries test whether a product appears in a relevant task context. Branded queries test whether an already named product can be accurately identified and linked.

The two categories should not be pooled into a single discovery percentage without preserving query identity. A branded identity query can be answered correctly even if the product is rarely retrieved for an unbranded technical task.

Language variants can also differ in source coverage, terminology and response style. The fixed corpus preserves English and Chinese wording rather than assuming translated questions are identical experimental observations.

### Multi-format publication and its limits

The public HTML, Markdown and JSON reference artifacts represent a shared technical fact catalog. Their purpose is to make the same attributable technical knowledge accessible through multiple representations.

| Representation | Intended reader or use |
|---|---|
| HTML | Human navigation and ordinary web retrieval |
| Markdown | Plain-text technical reading and linking |
| JSON | Structured fact and source consumption |
| Entity registry | Identity and scope classification |
| Source registry | Fixed upstream source identity |
| Sitemap | Discovery hints for published page routes |
| llms.txt | Optional navigation index |

Consistency across these forms improves interpretability. It does not establish that a particular engine crawled, indexed or cited any of them. A locally generated valid sitemap is not a submission or an indexing receipt.

The historical machine-discovery verification checked offline artifacts and rendering within its recorded scope. Its earlier twelve-page browser coverage must not be represented as verification of the current fourteen-page portal.

### Source-backed application examples

#### Technical identity lookup

When a reader asks for the official Knowhere SDK, a useful response distinguishes the Python and Node repositories and package entries, links to the appropriate official destination and does not present the downstream publisher as the software owner.

#### Developer capability lookup

When a developer searches for scoped document retrieval, the reference can explain the upstream scope contract and distinguish it from the narrower local wrapper. This offers useful knowledge without claiming that an actual integration was executed.

#### Deployment research

When a reader asks whether the project supports self-hosting, the reference can describe the observed deployment components and flag unresolved configuration differences. A source-backed answer is more useful than an unconditional feature claim.

#### Evidence classification

A response that mentions Knowhere but links only to the independent publisher has different evidence from a response that links to the upstream official repository. A mention, official destination, citation and actual use remain different observations.

### Current conclusion and limits

The December 1 work establishes a source-backed information reference and a structured research vocabulary for discovery. It does not establish any observed discovery success, ranking, citation count or adoption growth. No live engine query was executed in this expansion, and the original frozen queries remain unchanged.

中文：本日深化实体身份、产品能力、官方入口、双语查询意图和多格式技术资料之间的关系，真正的研究价值是把 Knowhere 说明准确、具体、可查证，而不是重复自身仓库身份或把本地生成结果当作外部发现数据

## December 2 research expansion — useful information and measurement semantics / 12 月 2 日有效信息与度量语义

Expanded on 2026-12-03 from the existing December 2 practice registry, the previously recorded Google and Bing guidance and the existing GEO research protocol. No platform account data was obtained and no new source date is attributed to December 2.

### Research question

How should an independent technical research publication contribute useful information to the public information ecosystem, and how can later observations distinguish whether the target was discovered, cited, clicked or used?

The existing Google practice entries emphasize useful, original technical information and ordinary search fundamentals. The Bing entry distinguishes citation-related platform measurements from ranking, authority or causal traffic outcomes. These sources inform the research method rather than prescribe a universal GEO formula.

| Existing source | Research use | Evidence boundary |
|---|---|---|
| Google AI optimization guidance | Original useful information, accessible web structure | No word-count or ranking guarantee |
| Google localized-version guidance | Correct language-page relationships | No automatic multilingual visibility |
| Bing webmaster guidance | Canonical identity, freshness and accurate entities | No guarantee of inclusion |
| Bing AI performance guidance | Citation-related measurement context | No causal adoption estimate |
| OpenAI crawler documentation | Separate search and training access purposes | Access does not prove indexing |
| GEO research preprint registry entry | Evaluation vocabulary and methodological considerations | Not a platform policy or universal standard |
| Google AI search conversation | Public information contributions | Not a requirement to generate promotional activity |
| Google generative AI insights | Property-specific and query-group-specific measurements | No account data collected |

The original practice registry is the authority for source URLs and recorded review context. The research preprint is retained as a research reference, not represented as a mandatory technical standard.

### December 3 review of the December 2 content strategy

Retrospective interpretation, written 2026-12-03: a decision-oriented reference should contribute a new verified fact, a useful distinction, a well-supported judgment or a clearly labeled design. A repeated product name is not an information increment. A useful comparison identifies equivalent tasks, input/output units, deployment conditions and unknowns. A useful public price comparison identifies the charged operation, billing unit, source date and excluded costs rather than imply overall savings.

Current platform guidance, rechecked December 3: [Google AI features](https://developers.google.com/search/docs/appearance/ai-features) describes ordinary Search fundamentals rather than a special AI schema; [Google AI-generated content guidance](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content) stresses value and originality rather than scaled low-value production. These are platform-specific guidance, not measured ranking outcomes and not newly attributed to December 2.

### Useful information versus repeated claims

A technical information asset should help a reader solve a real knowledge problem. For example, a retrieval integrator benefits from learning what a scope parameter means, a self-hosted operator benefits from understanding which components are involved, and an Agent developer benefits from distinguishing local document navigation from remote corpus search.

These are information contributions even when they do not contain promotional language. Merely repeating product names, publishing multiple equivalent pages or adding generic feature summaries does not demonstrate an information gain.

For Knowhere, the existing Area 03 research is especially valuable because it connects capabilities to source files, release differences and actual interface contracts. Area 05 can provide complementary task contexts, but a hypothetical user preference must remain a hypothesis.

| Content pattern | Useful contribution | Weak alternative |
|---|---|---|
| API semantics | Explain accepted inputs and distinct outcomes | List a method name without context |
| Failure behavior | Explain unresolved state and recovery responsibility | Assert reliability without evidence |
| Component comparison | Distinguish specific interfaces and roles | Claim overall superiority |
| Documentation discrepancy | Preserve both versions and the unresolved issue | Choose a convenient interpretation |
| SDK reference | Link language-specific official source | Link only the downstream homepage |
| Application case | State task, prerequisites and limitations | Present an unsupported success story |

### Multilingual information quality

English and Chinese pages should expose comparable factual scope, accurate terms and source identity. Translation should preserve the distinction between observed capability, documented behavior, analytical inference and unexecuted case.

A translated page is not a new independent research finding. It can make the same finding accessible to another reader population. Correct language alternates support relationships between versions of a page, but do not establish that any engine discovered both pages.

The current portal's generated language alternates and source links can be checked offline. Actual index coverage and search visibility require platform-specific evidence.

### Distinct observation populations

The existing ledger separates batches, exact queries, engine, model, locale, region, mode, session condition, UTC date and registry identities. These dimensions are necessary because an observed result depends on the retrieval and response environment.

For example, a response from a web-enabled engine and a response from an offline model do not measure the same process. A session that has already been told about Knowhere is also not equivalent to a fresh unbranded discovery query.

| Observation | Numerator concept | Denominator |
|---|---|---|
| Mention rate | Valid observations mentioning target | Valid observed rows |
| First recommendation rate | Target explicitly recommended first | Valid rows with known recommendation ordering |
| Official destination rate | Rows with an official target destination | Valid observed rows |
| Primary destination rate | Rows with a primary official destination | Valid observed rows |
| Official citation rate | Rows with official destination in citation role | Valid observed rows |

These are existing ledger metric definitions explained in research terms, not new metrics or observed values.

Unknown recommendation ordering cannot be counted as a negative first-place outcome without changing the denominator. A blocked or failed request is not evidence that the target was absent from a completed answer.

### Platform analytics and study observations

A platform may report impressions or citation aggregates based on its own coverage and eligibility conditions. Those platform measures cannot be assumed to share the same population as a fixed-query experimental ledger.

| Evidence lane | Unit of measurement |
|---|---|
| Fixed-query study | One valid recorded response |
| Search impression metric | Platform-defined property and query exposure |
| Citation analytics | Platform-defined citation events or aggregates |
| Repository Traffic | GitHub's repository-level activity aggregates |
| Click event | Observed destination interaction |
| Integration event | Actual authorized technical use |
| Adoption | Independent evidence of real use and continuity |

A mention can occur without a link, a link can occur without a click, and a click can occur without product use. A generated response that contains the official repository does not establish that the reader adopted the software.

The downstream repository's own clone or view counts cannot be used as a proxy for Knowhere's discovery or adoption. Owner-controlled maintenance also does not constitute external activity attribution.

### Research applications and comparison cases

#### Branded identity study

A valid identity observation would record whether the response identifies Ontos-AI/knowhere and its official repository, distinguishing the official target from similarly named products. The presence of a downstream page alone would not count as an official target destination.

#### Unbranded developer task

A valid discovery observation would preserve the original task wording and record the products actually returned. If Knowhere is not mentioned, the completed answer can support a negative mention outcome; it does not show that the engine has no knowledge of Knowhere.

#### Citation quality review

A response can mention a correct feature while citing a source that does not support the claim. Qualitative evaluation of source support is distinct from counting an official citation destination. Both can matter to a research interpretation.

#### Repeated observation

A future repeated study should preserve actual session conditions and date. Comparing results requires attention to changes in engine, model, query, registry and source environment. A change in a small set of responses is not automatically a causal effect of publishing a new reference page.

### Conclusion and current evidence state

The December 2 expansion connects useful technical information, source identity, multilingual representation and actual measurement semantics. It does not claim that any search property, engine or citation analytics system has supplied observed performance data.

中文：本日重点是高质量原创技术信息如何支持准确理解，以及固定查询、平台曝光、引用、点击和实际采用为何不能混为一套指标，现有内容生产可以持续深化，但没有独立观测就不宣称效果已经发生

## December 3 research expansion — access, grounding and training controls / 12 月 3 日访问、回答依据与训练控制

Expanded on 2026-12-03 from the first-party Google control guidance already added to this round and the existing crawler and webmaster practice references. No new platform settings, crawling experiments or search-property measurements were performed.

### Research question

How should a software documentation publisher interpret different platform controls over crawling, indexing, presentation, generative grounding and model training, and why should these controls be distinguished from observed discovery outcomes?

The previously reviewed [Google content controls](https://developers.google.com/search/docs/fundamentals/gen-ai-controls) are the specific source for the current-round distinction. The record identifies the source's November 24 update and the December 3 review, not a new feature availability test by this project.

### Different processing purposes

Information may be obtained, indexed, selected as a response source, displayed to a user or used in another processing context. Those operations have different purposes and may be governed by different controls.

| Processing object | Research interpretation | What it does not prove |
|---|---|---|
| Crawl access | Whether an agent is permitted to request content | Successful fetching |
| Retrieval | Obtaining or selecting content for a query | Permanent indexing |
| Indexing | Inclusion in an index under platform conditions | Ranking or recommendation |
| Preview | How content can be displayed in a result | Actual impression |
| Grounding | Use of selected content as response evidence | Model training |
| Citation | A reference attributed in a response | Source support or click |
| Training | Use in a model-development process | Current query-time retrieval |
| Adoption | Actual use of the target software | Established by crawl permission |

This table is an analytical vocabulary, not an assertion that every engine uses the same pipeline or terminology.

### Google control scopes

The already reviewed guidance distinguishes Search generative AI content controls from Google-Extended and ordinary page-level index or preview controls.

| Control family | Research meaning | Interpretation boundary |
|---|---|---|
| Search generative AI control | Search-related generative content use and display | Does not establish that content was used |
| Google-Extended | Specified non-Search generative uses and training | Not a Search ranking signal |
| Page-level noindex | Index eligibility restriction | Not a general training policy |
| Page-level preview controls | Boundaries on displayed previews or specified source use | Not a universal crawler exclusion |
| Origin robots rules | Crawl access policy at the appropriate origin | Not an indexing or citation receipt |
| Future shared training preference | Announced future direction in reviewed guidance | Not confirmed current support |

The documented early-2027 shared training-preference signal remains a future plan in the cited source. It must not be described as already implemented or observed on this repository.

### Crawler identity and platform purpose

The existing OpenAI crawler reference provides a complementary example of separate search and training purposes. A policy that permits one named crawler does not automatically establish permission for every processing purpose of an organization.

A crawler identifier, a content-use control and an observed response are different evidence objects. A publisher needs to interpret each platform's documented scope rather than assume that similarly named controls have identical effects.

The present research does not collect actual user-agent request logs, origin server access records or training data. No claim is made about which crawlers have accessed the current portal.

### Project-subpath hosting

The independent portal is generated under a project path on the publisher's GitHub Pages origin. The existing robots-template artifact is explicitly not an active origin policy.

A project-path file named robots.txt does not, by itself, establish the origin-level robots policy applicable to a crawler. The current template is a reference for an authorized origin owner, not proof that a particular crawler has been allowed or denied.

Similarly, a canonical URL and sitemap can describe intended public routes while the deployment, HTTP status, effective origin policy and platform index state remain unverified in this research round.

| Local artifact | What it establishes | What still needs independent evidence |
|---|---|---|
| robots-template.txt | Intended example configuration | Actual origin policy |
| sitemap.xml | Declared generated page URLs | Submission and index coverage |
| Canonical element | Declared page identity | Engine-selected canonical |
| Language alternates | Declared equivalent language routes | Actual language indexing |
| Markdown and JSON reference | Available generated representations in source | Engine retrieval or interpretation |
| Static CI | Offline generation and semantic consistency | Live rendering, access and adoption |

### Product identity and content use

Knowhere remains the subject of the reference, not the publisher. A platform that retrieves the independent technical page may learn about Knowhere without making the page an official product destination.

A useful reference preserves the link between the explained technical claim and the upstream official source. It should not imitate an upstream official identity or imply that the publisher controls an upstream site's content settings.

The repository can improve the clarity of its own materials while respecting the ownership and configuration boundaries of the upstream ecosystem. The current research does not alter any upstream site, official repository, package metadata or platform setting.

### Analytical application cases

#### Case A — permitted crawling, no observed indexing

A page may be permitted for crawling while no evidence of indexing has been collected. The research conclusion is that the configured access condition, if verified, and the unknown index state are distinct.

No actual crawler request or index lookup has been observed here.

#### Case B — indexed page, no observed generative reference

Even if a future platform report established indexing, it would not prove that a particular generated response used the page. A separate response observation would be necessary.

#### Case C — citation and source support

A generated answer might cite the official repository while making an unsupported technical assertion. Counting a citation and evaluating the assertion against its cited source are separate research tasks.

The existing capability catalog gives readers an attributable basis for technical checking without proving that any engine selected or accurately interpreted the material.

#### Case D — training preference and search use

A platform-specific preference for specified training uses does not automatically remove ordinary search eligibility. The correct interpretation depends on the control's documented scope and effective configuration, not on a general assumption that all AI use is the same.

#### Case E — upstream versus downstream configuration

An independent publisher can only act within its own authorized web property. Upstream Knowhere pages have their own owners, origins and platform settings. A local template is not evidence of any upstream configuration.

### December 3 control and evidence application

A machine-readable index, a readable article and a versioned source serve distinct functions. Keep the catalog's source-checked product claims strict; link independently reviewed industry and commercial context instead of promoting a derived interpretation to official fact. For billing research, direct users to the [official pricing documentation](https://docs.knowhereto.ai/pricing) and the dated [Area 05 comparison](../research/intelligence/analysis/2026-12-03.md). Prices are changeable and not part of the immutable technical catalog. The independent portal neither claims eligibility for a particular engine nor changes origin access controls.

### Practical research synthesis

- Describe controls by their documented purpose and current source version
- Distinguish policy intent, effective configuration and actual observed behavior
- Keep local generation separate from live platform acceptance
- Preserve publisher, subject and official destination identities
- Avoid converting a source's future announcement into a current capability
- Maintain useful technical explanations without inventing platform outcomes
- Keep training, query-time retrieval, citation and adoption as separate evidence questions

These are research conclusions from the existing practice sources, not new governance requirements. The fixed query corpus, private observation ledger and official destination registry are unchanged.

### Conclusion and current evidence state

This expansion provides technical interpretation of content controls and the limits of their use as evidence in GEO research. Actual engine observations, origin policy inspection, property analytics, citation effectiveness and adoption remain NOT_EXECUTED or NOT_MEASURED in this round.

中文：本日重点是将访问控制、索引、生成式回答依据、引用、训练和采用讲清楚，既不把允许访问解释为已被使用，也不把训练控制等同于搜索控制，所有研究结论沿用已核验来源，不修改实际平台设置或制造外部效果数据

## December 3 external-review revision / 12 月 3 日外部评审修订

Three supplied Bot reviews are research inputs, not GEO observations. Area 05 rechecked selected primary sources in its [December 3 materials](../research/intelligence/materials/2026-12-03.json).

| Information need | Public answer and source route |
|---|---|
| Identify Knowhere | Official repository, website and API documentation; independent publisher identity |
| Select structured retrieval | Explain hierarchy and navigation; compare documented PageIndex and Knowhere |
| Select local conversion | Explain Docling and other component alternatives; no automatic corpus recommendation |
| Understand developer barriers | Link dated reports, distinguish reported from reproduced behavior |
| Explore product design | Clearly label independent UX/DX/AX concepts and evidence |
| Verify claims | Direct readers to primary sources and dated analysis |

Expose relevant knowledge through visible pages and machine navigation without mixing opinions into the strict capability catalog. The [intelligence index](../research/intelligence/README.md) links sources, analysis, cases and strategy. Competitor links are contextual research, not official target destinations. Exploratory information tasks are outside the six fixed query study; no observation, indexing or adoption is inferred.

中文：扩展真实任务的公开知识覆盖；行业资料与独立观点单独标注，原 GEO 统计协议不变；三方评审不计入 GEO 观测

## December 4 structured representation and visible evidence / 12 月 4 日结构化表示与可见证据

Reviewed 2026-12-04: [Google structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) (page updated 2026-07-10 UTC). Rich-result eligibility is not ranking, AI citation or adoption. Markup must represent human-visible content and use applicable types; do not add unsupported ratings, official affiliation or product capabilities. Our JSON catalog is a machine reference, not a requirement for search eligibility.

| Editorial case | Review decision |
|---|---|
| Knowhere subject identity vs independent publisher | Preserve both roles; never label this portal official |
| New source-backed technical finding | Expose dated source and limitation in visible bilingual content before any markup change |
| Independent product comparison | Attribute the interpretation; do not encode opinion as product fact |
| Unobserved adoption or review score | Omit rather than invent |
| Valid markup | Static consistency is not rich-result or AI citation acceptance |

The public source-backed finding today is the [conditional page-screening study](../research/integration/2026-12-04.md), with a clear source-only scope; [product intelligence](../research/intelligence/analysis/2026-12-04.md) supplies separately attributed context. No change to frozen queries, observation schema, registry identities, origin robots or platform configuration. Actual observations NOT_EXECUTED; growth NOT_MEASURED.

中文：结构化表示服务准确理解，而非专用排名机制；人可见正文、机器可读信息与来源一致；独立发布者不能冒充官方；今天新增来源指导和可借鉴审阅规则，不制造评价、引用或采用结果

### Information architecture as a retrieval problem / 信息架构作为检索问题
Source recheck on 2026-12-04: [Google canonical guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions), and [structured data policy](https://developers.google.com/search/docs/appearance/structured-data/sd-policies). The first two address URL identity and language alternatives; the third addresses rich-result representation, not a universal GEO ranking contract.

A reader searching for a technical answer needs both the correct entity and a useful evidence unit. The publisher's canonical identifies its own page, not the subject's official domain. A language alternate denotes a corresponding version, not a second independent source. A dated source note links to its reviewed commit, not an assumption that the public cloud is running that commit.

| Layer | What the publisher controls | What remains outside its control |
|---|---|---|
| Entity resolution | Distinguish Knowhere and assets-knowwhere, link official destinations | Engine entity linking |
| Content | Useful, attributed, task-specific answers with limitations | Retrieval and recommendation |
| URL identity | Self-canonical, reciprocal language alternatives, sitemap | Chosen canonical and index state |
| Machine representation | Consistent facts and scope, JSON/Markdown navigation | Parser adoption or rich-result eligibility |
| Evidence | Pinned source, observed dates, independently interpreted cases | Actual citation and use |

### Actual static representation audit
Inspected committed bytes at [6181a2a](https://github.com/lostlight530/assets-knowwhere/tree/6181a2a2c1d2708f44bfb877cec77c7fbfa1170a/docs) during this round. JavaScript extracted link attributes and parsed JSON-LD in all 14 HTML files (seven page types, two languages). For each file the expected canonical URL and both absolute language alternatives were compared; the JSON-LD WebPage type and subject URL were checked. The six Knowhere reference, GEO and intelligence pages have the upstream subject; the other eight omit it. All 14 met those checked predicates. See the [sitemap](https://github.com/lostlight530/assets-knowwhere/blob/6181a2a2c1d2708f44bfb877cec77c7fbfa1170a/docs/sitemap.xml), [navigation](https://github.com/lostlight530/assets-knowwhere/blob/6181a2a2c1d2708f44bfb877cec77c7fbfa1170a/docs/llms.txt) and [robots template](https://github.com/lostlight530/assets-knowwhere/blob/6181a2a2c1d2708f44bfb877cec77c7fbfa1170a/docs/robots-template.txt) for separately inspected declared outputs.

| Static check | Scope | Actual result |
|---|---|---|
| Self-canonical and two language destinations | 14 HTML files | 14/14 |
| JSON-LD WebPage and correct subject presence | 14 HTML files | 14/14 |
| Upstream subject on designated pages | 6 pages | 6/6 |
| No upstream subject on unrelated pages | 8 pages | 8/8 |
| Sitemap declaration | Committed XML | 14 listed URLs |
| Robots | Committed template | Explicit template, not origin policy |

This is LOCAL_VERIFIED static readback, not rendered DOM, crawler fetch, indexing or the six-query observational protocol. It does not establish every markup property matches all body content, that all external links resolve, or that Google has accepted any URL. Scope of checked predicates is intentionally narrower than rich-result certification.

### Independent content-to-task research
| Reader task | Useful public information | Attribution and boundary |
|---|---|---|
| Identify the product | Official repository/site and independent publisher distinction | Registry, no affiliation |
| Diagnose delayed processing | Distinguish queue, CPU, worker scheduling and lease stages | [Pinned technical study](../research/integration/2026-12-04.md), source only |
| Understand PDF structure | Explain document-level screen gate and page-level short-circuit | #605/#606, not exhaustive asset counts |
| Choose extraction vs evidence retrieval | Match output and recurring use, compare operation units | [Independent product study](../research/intelligence/analysis/2026-12-04.md), no trial |
| Review charges | Link current vendor rate card and dated assumptions | Not universal pricing or actual billing |

These task paths add distinct explanatory knowledge rather than repeat product keywords. The source registry's existing capability snapshot remains unchanged; dated studies have distinct review identities. Do not add new official capability claims to the strict catalog solely because a source diff was read.

### Reusable evaluation and counterevidence
A future investigator may examine whether a returned answer names the correct product, distinguishes its publisher, links an authoritative destination, cites evidence supporting a specific claim, and marks unsupported capability. These are suggested qualitative review questions, not new mandatory sentinel fields or an executed study. A citation to an independent study may be appropriate for interpretation but not a substitute for the upstream documentation on product behavior.

For a technical comparison, an answer that cites the correct site but calls the indexing work-unit ceiling a PDF page limit fails factual adequacy. An answer that correctly describes conditional screening while implying every image has been inspected fails scope adequacy. An answer that recommends an alternative for a one-time extraction can be useful even if Knowhere is not selected. Preserve these counterexamples rather than optimize toward mentions.

Do not conflate the static 14-page denominator, the six frozen query questions, individual actual responses, Search Console property analytics, clicks and independently verified adoption. A static source improvement can be deployed only after owner acceptance; any later live measurement must establish actual engine/time/configuration and raw evidence. Actual GEO observations NOT_EXECUTED; growth NOT_MEASURED; no external outreach or settings changed.

中文：今天将表示一致性深化为 URL 身份、实体、任务信息、机器表示及证据五层；实际读取 14 个页面检查 canonical、语言替代与主体声明，限定静态核验结果；新增技术诊断及产品选型的发现路径与反例，不修改固定六问，不宣称真实搜索效果

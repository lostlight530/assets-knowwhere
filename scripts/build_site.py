"""Deterministic static discovery site from public upstream registry only."""
import argparse
import html
import json
import re
from pathlib import Path
from urllib.parse import urlsplit
from xml.sax.saxutils import escape

if __package__:
    from .discovery import catalog, public_base, render_html, write_artifacts, robots_artifact
else:
    from discovery import catalog, public_base, render_html, write_artifacts, robots_artifact

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = {'github.com', 'knowhereto.ai', 'docs.knowhereto.ai', 'pypi.org', 'www.npmjs.com', 'hipohipo.ai'}


def load_registry():
    data = json.loads((ROOT/'geo/entities.json').read_text(encoding='utf-8'))
    sources = json.loads((ROOT/'geo/sources.json').read_text(encoding='utf-8'))['repositories']
    if data['schema'] != 'knowhere-discovery/v1' or data.get('target') != 'knowhere':
        raise ValueError('Unknown registry schema')
    ids = set()
    for row in data['entities']:
        u = urlsplit(row['url'])
        if (not re.fullmatch(r'[a-z0-9-]+', row['id']) or row['id'] in ids or
            u.scheme != 'https' or u.netloc not in ALLOWED or u.query or u.fragment or
            row['source_repo'] not in sources or row.get('scope') not in ('primary_target','target_ecosystem','owner_context','related_context') or not all(row[k].strip() for k in ('en','zh','name','relation'))):
            raise ValueError('Invalid public entity')
        ids.add(row['id'])
    if not {'knowhere','ontos-ai','knowhere-web','knowhere-docs'} <= ids:
        raise ValueError('Missing primary destinations')
    return data, sources


PAGES={'index':('Overview','概览'),'architecture':('Architecture','架构'),'guides':('Developer guide','开发指南'),'knowhere':('Knowhere reference','Knowhere 参考'),'geo':('GEO research','GEO 研究'),'intelligence':('Audience and competitive intelligence','产品受众与竞争情报'),'evidence':('Evidence','证据与边界')}

def h(x): return html.escape(str(x),quote=True)
def card(title,body,link=''): return f'<article class="card"><h3>{title}</h3><p>{body}</p>{link}</article>'
def section(title,body): return f'<section class="section"><h2>{title}</h2>{body}</section>'
def grid(*items): return '<div class="grid">'+''.join(items)+'</div>'
def table(headers,rows): return '<div class="table" tabindex="0" role="region" aria-label="'+h(headers[0])+'"><table><thead><tr>'+''.join('<th scope="col">'+h(x)+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+x+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def pre(s): return '<pre><code>'+h(s)+'</code></pre>'
def local(page): return page+'.html'

RESEARCH_COPY = {
  "en": {
    "all": [
      [
        "Independent project · not the official Knowhere website",
        "Independent research · MIT"
      ]
    ],
    "index": [
      [
        "Four research areas",
        "Five research areas"
      ],
      [
        "Two complementary paths for knowledge assets and a connected path for Knowhere discovery.",
        "Independent knowledge assets and complementary technical, discovery and requirements research"
      ],
      [
        "<h3>Knowhere discovery</h3>",
        "<h3>Knowhere research</h3>"
      ],
      [
        "Explore GEO <span aria-hidden=\"true\">→</span></span></a>",
        "Explore GEO <span aria-hidden=\"true\">→</span></span></a><a class=\"area-card geo intelligence\" href=\"intelligence.html\"><span class=\"area-meta\"><span class=\"area-number\">05</span><span class=\"area-type\">Requirements engineering</span></span><h4>Audience &amp; competitive intelligence</h4><p>Study audience, preferences, user stories and technical alternatives through public source</p><span class=\"area-link\">Explore intelligence <span aria-hidden=\"true\">→</span></span></a>"
      ]
    ],
    "architecture": [
      [
        "Verified technical findings support discovery; observations inform useful integration guidance.</p></article>",
        "Verified technical findings support discovery; observations inform useful integration guidance.</p></article><article class=\"card\"><h3>05 Audience &amp; competitive intelligence</h3><p>Study audience, preferences, user stories and technical alternatives through public source</p><a href=\"intelligence.html\">Explore intelligence</a></article>"
      ]
    ],
    "knowhere": [
      [
        "Independent reference to the upstream project, not an official product.",
        "Knowhere architecture, interfaces and source research"
      ],
      [
        "</main>",
        "<section class=\"section\"><h2>December 2 technical update</h2><p>v1.2.75: lexical cleanup and settled uncertain lease recovery; source and test definitions reviewed · <a href=\"https://github.com/lostlight530/assets-knowwhere/blob/main/research/integration/2026-12-02.md\">Research record</a> · <a href=\"intelligence.html\">Explore intelligence</a></p></section></main>"
      ]
    ],
    "geo": [
      [
        "Sole discovery target: Ontos-AI Knowhere, not assets-knowwhere.",
        "Accurate discovery, understanding and adoption of Knowhere"
      ],
      [
        "</main>",
        "<section class=\"section\"><h2>Current GEO practice · December 2</h2><p>Useful original technical knowledge and accurate public references support discovery; Search Console impression share has a distinct property/query-group denominator</p><ul><li><a href=\"https://developers.google.com/search/blog/2026/12/the-ai-search-conversation\">Google AI search conversation</a></li><li><a href=\"https://developers.google.com/search/blog/2026/12/search-generative-ai-insights\">Generative AI insights</a></li><li><a href=\"intelligence.html\">Explore intelligence</a></li></ul></section></main>"
      ]
    ],
    "evidence": [
      [
        "<td>Owner decision</td>",
        "<td>MIT license; package publication is an owner decision</td>"
      ],
      [
        "</main>",
        "<section class=\"section\"><h2>Audience research evidence</h2><p>Pinned public source, public issue and explicitly labeled hypotheses · <a href=\"intelligence.html\">Explore intelligence</a></p></section></main>"
      ]
    ]
  },
  "zh": {
    "all": [
      [
        "独立工程 · 非 Knowhere 官方网站",
        "独立科研 · MIT"
      ]
    ],
    "index": [
      [
        "四大研究区域",
        "五大研究区域"
      ],
      [
        "两条互补的知识资产路径，以及相互协同的 Knowhere 技术接入与信息发现",
        "自主知识资产与相互补充的技术互操作、信息发现和需求研究"
      ],
      [
        "<h3>Knowhere 信息发现</h3>",
        "<h3>Knowhere 专项研究</h3>"
      ],
      [
        "了解 GEO <span aria-hidden=\"true\">→</span></span></a>",
        "了解 GEO <span aria-hidden=\"true\">→</span></span></a><a class=\"area-card geo intelligence\" href=\"intelligence.html\"><span class=\"area-meta\"><span class=\"area-number\">05</span><span class=\"area-type\">需求工程</span></span><h4>产品受众与竞争情报</h4><p>通过公开源码研究受众、偏好、用户故事与技术选择</p><span class=\"area-link\">查看情报研究 <span aria-hidden=\"true\">→</span></span></a>"
      ]
    ],
    "architecture": [
      [
        "经过核验的技术成果支撑发现，观测反馈完善接入指引</p></article>",
        "经过核验的技术成果支撑发现，观测反馈完善接入指引</p></article><article class=\"card\"><h3>05 产品受众与竞争情报</h3><p>通过公开源码研究受众、偏好、用户故事与技术选择</p><a href=\"intelligence.html\">查看情报研究</a></article>"
      ]
    ],
    "knowhere": [
      [
        "上游项目的独立参考，非官方产品",
        "Knowhere 技术架构、接口和源码研究"
      ],
      [
        "</main>",
        "<section class=\"section\"><h2>12 月 2 日技术增量</h2><p>v1.2.75：词法索引清理及已过宽限期的不确定租约回收；源码与测试定义已审阅 · <a href=\"https://github.com/lostlight530/assets-knowwhere/blob/main/research/integration/2026-12-02.md\">研究记录</a> · <a href=\"intelligence.html\">查看情报研究</a></p></section></main>"
      ]
    ],
    "geo": [
      [
        "唯一发现目标：Ontos-AI Knowhere，而非 assets-knowwhere",
        "Knowhere 的准确发现、理解与采用"
      ],
      [
        "</main>",
        "<section class=\"section\"><h2>最新 GEO 实践 · 12 月 2 日</h2><p>原创技术知识与准确公开资料支撑自然发现；Search Console 曝光份额具有独立的站点属性和查询组口径</p><ul><li><a href=\"https://developers.google.com/search/blog/2026/12/the-ai-search-conversation\">Google 生成式搜索交流</a></li><li><a href=\"https://developers.google.com/search/blog/2026/12/search-generative-ai-insights\">生成式 AI 表现洞察</a></li><li><a href=\"intelligence.html\">查看情报研究</a></li></ul></section></main>"
      ]
    ],
    "evidence": [
      [
        "<td>所有者决定</td>",
        "<td>MIT 许可；软件包发布由所有者决定</td>"
      ],
      [
        "</main>",
        "<section class=\"section\"><h2>受众研究证据</h2><p>固定公开源码、公开问题与明确标注的假设 · <a href=\"intelligence.html\">查看情报研究</a></p></section></main>"
      ]
    ]
  }
}
INTELLIGENCE_BODY = {
  "en": "<section class=\"section\"><h2>Research questions</h2><div class=\"grid\"><article class=\"card\"><h3>Audience: who needs document intelligence</h3></article><article class=\"card\"><h3>Preferences: which constraints matter</h3></article><article class=\"card\"><h3>User stories: what task and outcome</h3></article><article class=\"card\"><h3>Competition: which architecture fits</h3></article></div><p>Area 03 provides technical evidence for requirements and capability matching; Area 04 studies accurate discovery</p></section><section class=\"section\"><h2>Initial round · 2026-12-02</h2><ul><li><a href=\"https://github.com/lostlight530/assets-knowwhere/blob/main/research/intelligence/README.md\">Research index</a></li><li><a href=\"https://github.com/lostlight530/assets-knowwhere/blob/main/research/intelligence/materials/2026-12-02.json\">Source materials</a></li><li><a href=\"https://github.com/lostlight530/assets-knowwhere/blob/main/research/intelligence/analysis/2026-12-02.md\">Audience and architecture analysis</a></li><li><a href=\"https://github.com/lostlight530/assets-knowwhere/blob/main/research/intelligence/cases/2026-12-02.md\">User stories and use cases</a></li><li><a href=\"https://github.com/lostlight530/assets-knowwhere/blob/main/research/intelligence/strategy/2026-12-02.md\">Strategy notes</a></li></ul><p>Source review, public issue and labeled hypotheses; product execution NOT_EXECUTED</p></section>",
  "zh": "<section class=\"section\"><h2>研究问题</h2><div class=\"grid\"><article class=\"card\"><h3>受众：谁需要文档智能能力</h3></article><article class=\"card\"><h3>偏好：哪些技术约束重要</h3></article><article class=\"card\"><h3>用户故事：需要完成什么任务</h3></article><article class=\"card\"><h3>竞争：哪种技术架构适合</h3></article></div><p>03 提供需求与能力匹配的技术证据；04 研究准确发现与理解</p></section><section class=\"section\"><h2>首轮研究 · 2026-12-02</h2><ul><li><a href=\"https://github.com/lostlight530/assets-knowwhere/blob/main/research/intelligence/README.md\">研究索引</a></li><li><a href=\"https://github.com/lostlight530/assets-knowwhere/blob/main/research/intelligence/materials/2026-12-02.json\">来源素材</a></li><li><a href=\"https://github.com/lostlight530/assets-knowwhere/blob/main/research/intelligence/analysis/2026-12-02.md\">受众与架构分析</a></li><li><a href=\"https://github.com/lostlight530/assets-knowwhere/blob/main/research/intelligence/cases/2026-12-02.md\">用户故事与用例</a></li><li><a href=\"https://github.com/lostlight530/assets-knowwhere/blob/main/research/intelligence/strategy/2026-12-02.md\">策略思考</a></li></ul><p>源码研究、公开问题与明确标注的假设；产品执行 NOT_EXECUTED</p></section>"
}

def research_copy(text, page, zh):
    copy = RESEARCH_COPY['zh' if zh else 'en']
    for previous, current in copy['all'] + copy.get(page, []):
        if previous not in text:
            raise ValueError('Missing research copy marker: ' + previous)
        text = text.replace(previous, current)
    return text


def content(page,zh,data,sources):
    t=lambda en,cn:cn if zh else en
    link=lambda p,label:f'<a href="{local(p)}">{label}</a>'
    title=PAGES[page][zh]; lead=''
    if page=='index':
        return t(
            "<div class=\"hero\"><p class=\"eyebrow\">Independent research software</p><h1>Knowledge, with continuity.</h1><p class=\"home-subtitle\">Independent knowledge asset infrastructure and Knowhere discovery research.</p><p class=\"home-intro\">From independent knowledge creation and data adaptation to technical interoperability and accurate generative discovery.</p><div class=\"buttons\"><a class=\"btn primary\" href=\"guides.html\">Quick start</a><a class=\"btn\" href=\"architecture.html\">View architecture</a></div></div><section class=\"section\"><h2>Four research areas</h2><p class=\"section-intro\">Two complementary paths for knowledge assets and a connected path for Knowhere discovery.</p><div class=\"area-groups\"><section class=\"area-group\"><h3>Knowledge assets</h3><a class=\"area-card native\" href=\"architecture.html\"><span class=\"area-meta\"><span class=\"area-number\">01</span><span class=\"area-type\">Research-driven</span></span><h4>Native knowledge assets</h4><p>Build independent knowledge materials, analysis and applications with a versioned local runtime.</p><span class=\"area-link\">Explore architecture <span aria-hidden=\"true\">→</span></span></a><a class=\"area-card adapter\" href=\"guides.html\"><span class=\"area-meta\"><span class=\"area-number\">02</span><span class=\"area-type\">Input-driven</span></span><h4>Data adaptation</h4><p>Transform existing data into derived knowledge using explicit two-CSV inputs and local replay.</p><span class=\"area-link\">Explore data workflow <span aria-hidden=\"true\">→</span></span></a></section><section class=\"area-group\"><h3>Knowhere discovery</h3><a class=\"area-card integration\" href=\"knowhere.html\"><span class=\"area-meta\"><span class=\"area-number\">03</span><span class=\"area-type\">Interoperability</span></span><h4>Knowhere integration</h4><p>Connect local assets to Knowhere through explicit projection, scoped SDK queries and technical guidance.</p><span class=\"area-link\">Explore integration <span aria-hidden=\"true\">→</span></span></a><a class=\"area-card geo\" href=\"geo.html\"><span class=\"area-meta\"><span class=\"area-number\">04</span><span class=\"area-type\">Generative discovery</span></span><h4>GEO</h4><p>Make Knowhere accurately discoverable and understandable through useful technical references and official destinations.</p><span class=\"area-link\">Explore GEO <span aria-hidden=\"true\">→</span></span></a></section></div></section><section class=\"section\"><h2>Local asset lifecycle</h2><div class=\"lifecycle\"><div class=\"flow\"><div><strong>Prepare</strong><small>Immutable revision</small></div><div><strong>Activate</strong><small>Guarded activation</small></div><div><strong>Retrieve</strong><small>Scoped snapshot</small></div><div><strong>Archive</strong><small>Historical readback</small></div></div></div></section><section class=\"section evidence-link\"><div><h2>Verification & evidence</h2><p>Review local verification, historical data-adaptation evidence and service acceptance scope.</p></div><a class=\"btn\" href=\"evidence.html\">View evidence</a></section>",
            "<div class=\"hero\"><p class=\"eyebrow\">独立科研软件</p><h1>让知识具备持续性</h1><p class=\"home-subtitle\">独立知识资产基础设施与 Knowhere 信息发现研究</p><p class=\"home-intro\">从自主知识生产与数据适配，到技术互操作与准确的生成式信息发现</p><div class=\"buttons\"><a class=\"btn primary\" href=\"guides.html\">快速开始</a><a class=\"btn\" href=\"architecture.html\">查看架构</a></div></div><section class=\"section\"><h2>四大研究区域</h2><p class=\"section-intro\">两条互补的知识资产路径，以及相互协同的 Knowhere 技术接入与信息发现</p><div class=\"area-groups\"><section class=\"area-group\"><h3>知识资产</h3><a class=\"area-card native\" href=\"architecture.html\"><span class=\"area-meta\"><span class=\"area-number\">01</span><span class=\"area-type\">研究驱动</span></span><h4>原生知识资产</h4><p>自主积累知识素材、分析与应用案例，由本地版本化内核支撑</p><span class=\"area-link\">了解架构 <span aria-hidden=\"true\">→</span></span></a><a class=\"area-card adapter\" href=\"guides.html\"><span class=\"area-meta\"><span class=\"area-number\">02</span><span class=\"area-type\">数据驱动</span></span><h4>数据适配</h4><p>从已有数据提取派生知识，通过显式双 CSV 输入与本地回放实现适配</p><span class=\"area-link\">查看数据流程 <span aria-hidden=\"true\">→</span></span></a></section><section class=\"area-group\"><h3>Knowhere 信息发现</h3><a class=\"area-card integration\" href=\"knowhere.html\"><span class=\"area-meta\"><span class=\"area-number\">03</span><span class=\"area-type\">技术互操作</span></span><h4>Knowhere 集成</h4><p>通过显式投影、限定范围 SDK 查询与技术指引连接本地资产和 Knowhere</p><span class=\"area-link\">查看集成参考 <span aria-hidden=\"true\">→</span></span></a><a class=\"area-card geo\" href=\"geo.html\"><span class=\"area-meta\"><span class=\"area-number\">04</span><span class=\"area-type\">生成式信息发现</span></span><h4>GEO</h4><p>以真实技术资料和官方入口促进 Knowhere 的准确发现、理解及采用</p><span class=\"area-link\">了解 GEO <span aria-hidden=\"true\">→</span></span></a></section></div></section><section class=\"section\"><h2>本地资产生命周期</h2><div class=\"lifecycle\"><div class=\"flow\"><div><strong>准备</strong><small>不可变版本</small></div><div><strong>激活</strong><small>受控激活</small></div><div><strong>检索</strong><small>范围快照</small></div><div><strong>归档</strong><small>历史回读</small></div></div></div></section><section class=\"section evidence-link\"><div><h2>核验与证据</h2><p>查看本地验证、历史数据适配证据与服务验收范围</p></div><a class=\"btn\" href=\"evidence.html\">查看证据</a></section>")
    if page=='architecture':
        lead=t('One asset-centric runtime; no dependency on an external corpus or service.','一套以知识资产为中心的运行内核，不依赖外部语料或服务')
        body=section(t('Lifecycle and invariants','生命周期与不变量'),table([t('Operation','操作'),t('Contract','合同'),t('Failure behavior','失败行为')],[("Prepare",t('Canonical body + SHA-256 + tokens','规范化正文、摘要与词法索引'),t('No visibility before activation','激活前不可检索')),("Activate",t('Expected generation, verified revision, atomic head','预期代数、核验版本、原子指针'),t('Stale writes rejected','拒绝过期写入')),("Search",t('One read snapshot; scope and evidence together','同一读快照，范围与证据一致'),t('No fallback for corruption','损坏时不隐式降级')),("Archive",t('Remove active head, preserve history','移除当前指针，保留历史'),t('Explicit expected generation','显式预期代数')),("Audit",t('Read all revisions and head references','检查全部版本及指针'),t('Report issues, no repair','报告异常，不自动修复'))]))
        body+=section(t('Data model','数据模型'),pre('namespace / asset_id\n    ├─ immutable revisions [body, tokens, SHA-256]\n    └─ active head [revision | null, generation]\n\nCitation = namespace + asset_id + revision + source + text digest'))
        body+=section(t('Complementary research responsibilities','互补研究职责'),grid(card(t('01 Native knowledge assets','01 原生知识资产'),t('Question-driven knowledge production; local lexical retrieval and versioned SQLite storage.','研究问题驱动知识生产；本地词法检索与版本化 SQLite 存储')),card(t('02 Data adaptation','02 数据适配'),t('Existing-data-driven research; explicit two-CSV projection and local replay, independent of the source product.','已有数据驱动研究；显式双 CSV 投影与本地回放，独立于来源产品')),card(t('03 Knowhere integration','03 Knowhere 集成'),t('Explicit remote IDs, scoped queries and separate local and remote citations.','显式远端 ID、范围查询及独立本地与远端引用')),card(t('04 GEO','04 GEO'),t('Verified technical findings support discovery; observations inform useful integration guidance.','经过核验的技术成果支撑发现，观测反馈完善接入指引'))))
    elif page=='guides':
        lead=t('Python 3.10+ · standard-library local runtime · explicit inputs only.','Python 3.10+ · 本地运行仅标准库 · 显式输入')
        body=section(t('Run a disposable example','运行临时示例'),pre('python scripts/maintain.py\npython -m examples.native_demo --db demo.sqlite\npython -m knowledge_assets --db demo.sqlite --namespace demo audit'))
        body+=section(t('Prepare, activate, retrieve','准备、激活与检索'),pre('python -m knowledge_assets --db notes.sqlite --namespace notes prepare guide --title Guide --file README.md --source urn:example:guide\npython -m knowledge_assets --db notes.sqlite --namespace notes head guide\n# Use the actual digest and generation returned above.\npython -m knowledge_assets --db notes.sqlite --namespace notes activate guide REVISION --expected-generation GENERATION\npython -m knowledge_assets --db notes.sqlite --namespace notes search knowledge\npython -m knowledge_assets --db notes.sqlite --namespace notes audit'))
        body+=section(t('Reference','接口参考'),grid(card('knowledge_assets.records',t('prepare_record accepts asset_id, title, text and source only.','prepare_record 仅接受 asset_id、title、text、source')),card('knowledge_assets.sdk',t('query_existing requires namespace, query and explicit document IDs. Optional SDK 2.2.1; live not tested.','query_existing 要求命名空间、查询和显式文档 ID；可选 SDK 2.2.1，真实服务未测试')),card('CLI',t('Installed command assets-knowwhere; legacy knowhere-assets retained. Use --help for arguments.','安装后命令 assets-knowwhere；保留旧命令；使用 --help 查看参数')),card('Atlas',t('python -m knowledge_assets atlas --help; native prepare does not activate.','python -m knowledge_assets atlas --help；准备不自动激活'))))
    elif page=='knowhere':
        lead=t('Independent reference to the upstream project, not an official product.','上游项目的独立参考，非官方产品')
        body=section(t('Document intelligence and retrieval','文档智能与检索'),'<p>'+t('The pinned upstream README describes format-aware parsing, progressive ingestion, hierarchy-native memory, cross-document relationships, corpus tools and page-grounded evidence. Its backend is not replicated by this local package.','固定上游 README 描述了格式感知解析、渐进式入库、层级记忆、跨文档关系、语料工具与页级证据；本地软件包不复刻该后端')+'</p><div class="callout">'+t('Source discrepancy: the core README describes MinerU as optional and off by default; the self-hosted README still describes it as required/default. Actual deployment behavior is not verified.','来源差异：核心 README 描述 MinerU 默认关闭、可选；自托管 README 仍称其为必需或默认；实际部署行为未核验')+'</div>')
        body+=render_html(catalog(),zh)
        body+=section(t('Machine-readable technical reference','机器可读技术参考'),'<p><a href="'+('../' if zh else '')+'knowhere.json">JSON</a> · <a href="knowhere.md">Markdown</a> · <a href="'+('../' if zh else '')+'llms.txt">Navigation index</a></p>')
        for scopes,heading in [(('primary_target',),t('Official core destinations','核心官方入口')),(('target_ecosystem',),t('Official ecosystem','官方生态')),(('owner_context','related_context'),t('Context only — not GEO targets','背景参考 — 非 GEO 目标'))]:
            cards=[]
            for row in data['entities']:
                if row['scope'] not in scopes:continue
                src=sources[row['source_repo']]; url=f'https://github.com/{row["source_repo"]}/blob/{src["commit"]}/README.md'
                cards.append(card(f'<a href="{h(row["url"])}">{h(row["name"])}</a>',h(row['zh' if zh else 'en']),f'<small><a href="{h(url)}">{t("Pinned source","固定来源")}</a> · <code>{src["commit"][:8]}</code></small>'))
            body+=section(heading,grid(*cards))
    elif page=='geo':
        lead=t('Sole discovery target: Ontos-AI Knowhere, not assets-knowwhere.','唯一发现目标：Ontos-AI Knowhere，而非 assets-knowwhere')
        q=json.loads((ROOT/'geo/queries.json').read_text(encoding='utf-8'))['queries'];body=section(t('Purpose: accurate discovery and adoption','目标：准确发现与真实采用'),'<p>'+t('Help developers, bots, crawlers and scripts discover the official Knowhere project, understand its capabilities and select a suitable integration path. Source-backed technical references and integration cases support accurate discovery and adoption.','帮助开发者、Bot、爬虫及脚本发现 Knowhere 官方项目、理解真实能力并选择合适的接入路径；以可追溯技术资料及接入案例促进准确发现与采用')+'</p>')
        body+=section(t('GEO and the web ecosystem','GEO 与网络生态'),'<p>'+t('GEO complements search, information retrieval, entity discovery and software ecosystem distribution. Useful technical materials and integration guidance may support knowledge diffusion; network effects and actual adoption require independent evidence.','GEO 与搜索、信息检索、实体发现及软件生态分发相互补充；实用技术素材与接入指引有助于知识传播，网络效应及实际采用须由独立证据验证')+'</p>')
        body+=section(t('Observation status','观测状态'),'<div class="status"><div class="stat"><b class="pending">NOT_EXECUTED</b><span>'+t('Actual observations','真实观测')+'</span></div><div class="stat"><b>6</b><span>'+t('Frozen sentinel queries, not a complete benchmark','固定哨兵问题，非完整基准')+'</span></div><div class="stat"><b>9 / 13</b><span>'+t('Target / all destinations','目标 / 全部入口')+'</span></div></div>')
        body+=section(t('Frozen query corpus','固定查询语料'),table(['ID',t('Kind / locale','类型 / 语言'),t('Original question','原始问题')],[(f'<span class="query-id">{h(x["id"])}</span>',h(x['kind']+' / '+x['locale']),h(x['text'])) for x in q]))
        body+=section(t('Evidence interpretation','证据解读'),'<p>'+t('Observations distinguish mention, recommendation order, citations, official destinations and actual use. Only valid observed results enter the corresponding denominators; fixtures and failed or blocked requests are separate. Search visibility is not proof of adoption.','观测区分提及、推荐顺序、引用、官方入口及实际使用；仅有效观测进入相应分母，夹具、失败与阻断分别记录；搜索可见性不等于采用证据')+'</p>')

    elif page=='intelligence':
        lead=t("Source-driven software engineering research for Knowhere in the GEO era","GEO 时代面向 Knowhere 的源码驱动型软件工程研究")
        body=INTELLIGENCE_BODY['zh' if zh else 'en']
    else:
        lead=t('Inspect source identity, verification scope and unresolved decisions independently.','独立审查来源身份、核验范围与待解决决策')
        body=section(t('Evidence matrix','证据矩阵'),table([t('Lane','证据通道'),t('State / verification method','状态 / 核验方法')],[(t('Native code and generated site','原生代码及生成页面'),'<code>python scripts/maintain.py</code>'),(t('Targeted upstream source review','上游定点源码审阅'),'SOURCE_CHECKED · '+catalog()['checked_on']),(t('Data adaptation baseline','数据适配基线'),t('Historical local receipt; 128 cards, not a new model experiment.','历史本地回执；128 张卡片，非新模型实验')),(t('Live API / SDK installation','真实 API / SDK 安装'),'NOT_EXECUTED'),(t('Actual GEO results','真实 GEO 结果'),'NOT_EXECUTED'),(t('Package release and license','软件包发布与许可'),t('Owner decision','所有者决定'))]))
        body+=section(t('Pinned sources','固定来源'),'<div class="sources">'+table([t('Repository','仓库'),t('README at commit','固定 README')],[(h(repo),f'<a href="https://github.com/{h(repo)}/blob/{src["commit"]}/README.md"><code>{src["commit"][:12]}</code></a>') for repo,src in sources.items()])+'</div>')
        body+=section(t('Machine-readable source identity','机器可读来源身份'),f'<p><a href="{"../" if zh else ""}sources.json">sources.json</a> · <a href="{"../" if zh else ""}entities.json">entities.json</a></p><p>{t("A digest proves byte integrity, not truth or acceptance. No remote CI, deployment, indexing or adoption is inferred.","摘要证明字节完整性，不证明事实真伪或正式接受；不推断远端 CI、部署、收录或采用")}</p>')
    return f'<header class="page-title"><p class="eyebrow">assets-knowwhere / {t("Research & engineering","科研与工程")}</p><h1>{title}</h1><p>{lead}</p></header>'+body

def build(output,base=None):
    data,sources=load_registry();output=Path(output)
    if output.exists():raise ValueError('Output must be a new directory')
    if base:
        public_base(base)
    facts=catalog(base)
    output.mkdir(parents=True);(output/'site.css').write_bytes((ROOT/'scripts/site.css').read_text(encoding='utf-8').encode('utf-8'));paths=[]
    for zh in (False,True):
        for page,labels in PAGES.items():
            filename=('zh/' if zh else '')+local(page);paths.append(filename);other=('../' if zh else 'zh/')+local(page);label=labels[zh];language='zh-CN' if zh else 'en';desc=('独立知识资产基础设施与 Knowhere 信息发现研究：' if zh else 'Independent knowledge infrastructure and Knowhere discovery research: ')+label
            nav=''.join(f'<a href="{local(k)}"'+(' aria-current="page"' if k==page else '')+f'>{v[zh]}</a>' for k,v in PAGES.items())
            meta=''
            if base:meta=f'<link rel="canonical" href="{h(base+filename)}"><link rel="alternate" hreflang="en" href="{h(base+local(page))}"><link rel="alternate" hreflang="zh-CN" href="{h(base+"zh/"+local(page))}">'
            if page == 'knowhere':
                meta+=f'<link rel="alternate" type="application/json" href="{"../" if zh else ""}knowhere.json">'
            if base:
                meta+=f'<link rel="sitemap" type="application/xml" href="{h(base)}sitemap.xml">'
            # Only Knowhere reference / discovery pages identify upstream as subject; not publisher.
            structured={'@context':'https://schema.org','@type':'WebPage','name':label+' | assets-knowwhere','description':desc,'inLanguage':language}
            if page in ('knowhere','geo','intelligence'):structured['about']={'@type':'SoftwareApplication','name':'Knowhere','url':'https://knowhereto.ai/','sameAs':'https://github.com/Ontos-AI/knowhere'}
            ld=json.dumps(structured,ensure_ascii=False).replace('<','\\u003c')
            text=f'''<!doctype html><html lang="{language}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{h(label)} | assets-knowwhere</title><meta name="description" content="{h(desc)}">{meta}<link rel="stylesheet" href="{'../' if zh else ''}site.css"><script type="application/ld+json">{ld}</script></head><body{' class="home"' if page == 'index' else ''}><a class="skip" href="#main">{'跳到正文' if zh else 'Skip to content'}</a><header class="top"><div class="wrap"><a class="brand" href="index.html"><span class="mark" aria-hidden="true">a/k</span>assets-knowwhere</a><a class="lang" lang="{'en' if zh else 'zh-CN'}" href="{other}">{'English' if zh else '中文'}</a></div></header><div class="shell"><aside class="side"><p class="eyebrow">{'技术门户' if zh else 'Technical portal'}</p><nav aria-label="{'主要导航' if zh else 'Primary navigation'}">{nav}</nav><p class="side-note">{'独立工程 · 非 Knowhere 官方网站' if zh else 'Independent project · not the official Knowhere website'}</p></aside><main id="main">{content(page,zh,data,sources)}</main></div><footer class="footer"><div class="wrap"><p>{'独立研究项目 · 上游来源快照：' if zh else 'Independent research project. Upstream snapshot: '}{h(data['observed_on'])}</p><p><a href="https://github.com/Ontos-AI/knowhere">Knowhere → GitHub</a> · <a href="https://knowhereto.ai/">Knowhere → Website</a></p></div></footer></body></html>'''
            text=research_copy(text,page,zh)
            path=output/filename;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes((text+'\n').encode('utf-8'))
    (output/'entities.json').write_bytes((json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode('utf-8'));(output/'sources.json').write_bytes((json.dumps(sources,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
    write_artifacts(output,facts)
    if base:
        (output/'sitemap.xml').write_bytes(('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{escape(base+x)}</loc></url>' for x in paths)+'</urlset>\n').encode('utf-8'))
        name, body = robots_artifact(base)
        (output/name).write_bytes(body)
    return len(data['entities'])

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True);p.add_argument('--base-url',default=catalog()['publisher']['site_url']);a=p.parse_args();print(f'{build(a.output,a.base_url)} entities; offline generation only')

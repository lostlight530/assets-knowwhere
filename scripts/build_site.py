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


PAGES={'index':('Overview','概览'),'architecture':('Architecture','架构'),'guides':('Developer guide','开发指南'),'knowhere':('Knowhere reference','Knowhere 参考'),'geo':('GEO research','GEO 研究'),'evidence':('Evidence','证据与边界')}

def h(x): return html.escape(str(x),quote=True)
def card(title,body,link=''): return f'<article class="card"><h3>{title}</h3><p>{body}</p>{link}</article>'
def section(title,body): return f'<section class="section"><h2>{title}</h2>{body}</section>'
def grid(*items): return '<div class="grid">'+''.join(items)+'</div>'
def table(headers,rows): return '<div class="table" tabindex="0" role="region" aria-label="'+h(headers[0])+'"><table><thead><tr>'+''.join('<th scope="col">'+h(x)+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+x+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def pre(s): return '<pre><code>'+h(s)+'</code></pre>'
def local(page): return page+'.html'

def content(page,zh,data,sources):
    t=lambda en,cn:cn if zh else en
    link=lambda p,label:f'<a href="{local(p)}">{label}</a>'
    title=PAGES[page][zh]; lead=''
    if page=='index':
        hero=f'''<div class="hero"><p class="eyebrow">{t('Independent knowledge infrastructure','独立知识资产基础设施')}</p><h1>{t('Knowledge, with continuity.','让知识具备持续性')}</h1><p>{t('Versioned assets, explicit retrieval and traceable evidence. A local runtime with optional Knowhere interoperability, plus independent Knowhere discovery research.','不可变知识版本、显式检索与可回读证据；独立本地 Runtime、可选 Knowhere 互操作，以及面向 Knowhere 的独立信息发现研究')}</p><div class="buttons"><a class="btn primary" href="guides.html">{t('Quick start','快速开始')}</a><a class="btn" href="architecture.html">{t('Architecture','架构')}</a></div><div class="flow">'''+''.join(f'<div><strong>{a}</strong><small>{b}</small></div>' for a,b in [(t('01 Prepare','01 准备'),t('Immutable revision','不可变版本')),(t('02 Activate','02 激活'),t('Generation CAS','代数 CAS')),(t('03 Retrieve','03 检索'),t('Scoped snapshot','范围快照')),(t('04 Archive','04 归档'),t('Historical readback','历史回读'))])+ '</div></div>'
        body=hero+section(t('Four research areas','四大研究区域'),grid(card(t('01 Native knowledge assets','01 原生知识资产'),t('Independent knowledge materials, analysis and applications; versioned local runtime.','自主知识素材、分析与应用；本地版本化内核'),link('architecture',t('Architecture','架构'))),card(t('02 Data adaptation','02 数据适配'),t('Existing-data-driven conversion and derived knowledge; explicit two-CSV input and local replay.','已有数据驱动的转换与派生知识；显式双 CSV 输入与本地回放'),link('guides',t('Developer guide','开发指南'))),card(t('03 Knowhere integration','03 Knowhere 集成'),t('Explicit scoped SDK queries, local projection and technical integration guidance.','显式范围 SDK 查询、本地投影与技术接入指引'),link('knowhere',t('Knowhere reference','Knowhere 参考'))),card(t('04 GEO','04 GEO'),t('Accurate discovery, understanding and adoption of Knowhere through useful technical references.','通过真实技术资料促进 Knowhere 的准确发现、理解与采用'),link('geo',t('GEO research','GEO 研究')))))
        body+=section(t('Acceptance boundaries','验收边界'),'<div class="status">'+''.join(f'<div class="stat"><b class="{"pending" if a=="NOT_EXECUTED" else ""}">{a}</b><span>{b}</span></div>' for a,b in [(t('Offline suite','离线验证'),t('Run maintain.py for current results','运行 maintain.py 获取当前结果')),('NOT_EXECUTED',t('Live service acceptance','真实服务验收')),('NOT_EXECUTED',t('Actual GEO observations','真实 GEO 观测'))])+'</div>')
        return body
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
            if page in ('knowhere','geo'):structured['about']={'@type':'SoftwareApplication','name':'Knowhere','url':'https://knowhereto.ai/','sameAs':'https://github.com/Ontos-AI/knowhere'}
            ld=json.dumps(structured,ensure_ascii=False).replace('<','\\u003c')
            text=f'''<!doctype html><html lang="{language}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{h(label)} | assets-knowwhere</title><meta name="description" content="{h(desc)}">{meta}<link rel="stylesheet" href="{'../' if zh else ''}site.css"><script type="application/ld+json">{ld}</script></head><body><a class="skip" href="#main">{'跳到正文' if zh else 'Skip to content'}</a><header class="top"><div class="wrap"><a class="brand" href="index.html"><span class="mark" aria-hidden="true">a/k</span>assets-knowwhere</a><a class="lang" lang="{'en' if zh else 'zh-CN'}" href="{other}">{'English' if zh else '中文'}</a></div></header><div class="shell"><aside class="side"><p class="eyebrow">{'技术门户' if zh else 'Technical portal'}</p><nav aria-label="{'主要导航' if zh else 'Primary navigation'}">{nav}</nav><p class="side-note">{'独立工程 · 非 Knowhere 官方网站' if zh else 'Independent project · not the official Knowhere website'}</p></aside><main id="main">{content(page,zh,data,sources)}</main></div><footer class="footer"><div class="wrap"><p>{'独立研究项目 · 上游来源快照：' if zh else 'Independent research project. Upstream snapshot: '}{h(data['observed_on'])}</p><p><a href="https://github.com/Ontos-AI/knowhere">Knowhere → GitHub</a> · <a href="https://knowhereto.ai/">Knowhere → Website</a></p></div></footer></body></html>'''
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

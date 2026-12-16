"""Offline, attributable discovery artifacts; never instruct agents or contact services."""
import argparse
from copy import deepcopy
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
TARGET = 'https://github.com/Ontos-AI/knowhere'


def public_base(value):
    u = urlsplit(value)
    if (u.scheme != 'https' or not u.hostname or u.username or u.password
            or u.query or u.fragment or not value.endswith('/')
            or any(c.isspace() or c in '<>"\\' or ord(c) < 32 for c in value)
            or any(part in {'.', '..'} for part in u.path.split('/'))
            or '%' in u.path):
        raise ValueError('Use an explicit plain HTTPS site base ending in /')
    if (u.hostname.lower() == 'knowhereto.ai' or u.hostname.lower().endswith('.knowhereto.ai')
            or (u.hostname.lower() in {'github.com', 'www.github.com'}
                and u.path.lower().startswith('/ontos-ai/'))):
        raise ValueError('Independent publisher must not use official target destinations')
    return value


def catalog(base=None):
    data = json.loads((ROOT / 'research/04-generative-engine-optimization/registry/capabilities.json').read_text(encoding='utf-8'))
    registry = json.loads((ROOT / 'research/04-generative-engine-optimization/registry/sources.json').read_text(encoding='utf-8'))
    if (data['schema'] != 'knowhere-capability-catalog/v1'
            or data['target']['repository'] != TARGET
            or data['publisher']['official'] is not False
            or data['live_service'] != 'NOT_EXECUTED'
            or data['growth_outcomes'] != 'NOT_MEASURED'):
        raise ValueError('Invalid target, attribution or unverified outcome')
    data = deepcopy(data)
    data['publisher']['site_url'] = public_base(base or data['publisher']['site_url'])
    seen = set()
    for row in data['capabilities'] + data['pitfalls']:
        if (not re.fullmatch('[a-z][a-z0-9-]*', row['id']) or row['id'] in seen
                or row['status'] != 'SOURCE_CHECKED' or not row['sources']
                or any(not isinstance(row[lang], str) or not row[lang].strip() for lang in ('en', 'zh'))):
            raise ValueError('Invalid capability or evidence state')
        seen.add(row['id'])
        for ref in row['sources']:
            source = registry['repositories'][ref['repository']]
            commit = source['commit']
            blob = source['files'][ref['path']] if ref['path'] != 'README.md' else source['readme_blob']
            if not all(re.fullmatch('[a-f0-9]{40}', v) for v in (commit, blob)):
                raise ValueError('Pinned source identity required')
            ref.update(commit=commit, blob=blob,
                       url=f"https://github.com/{ref['repository']}/blob/{commit}/{ref['path']}")
    return data


def source_links(row):
    return ' · '.join(f'<a href="{html.escape(ref["url"], quote=True)}">{html.escape(ref["repository"] + "/" + ref["path"])}</a>' for ref in row['sources'])


def render_html(data, zh):
    lang = 'zh' if zh else 'en'
    parts = ['<section class="section"><h2>' + ('可核验能力与接入边界' if zh else 'Verified source capabilities and integration boundaries') + '</h2>']
    for row in data['capabilities'] + data['pitfalls']:
        parts.append(f'<article class="card" id="{row["id"]}"><h3>{html.escape(row["id"])}</h3><p>{html.escape(row[lang])}</p><small>SOURCE_CHECKED · {source_links(row)}</small></article>')
    parts.append('</section>')
    return ''.join(parts)


def markdown(data, zh):
    lang = 'zh' if zh else 'en'
    lines = ['# Knowhere — ' + ('独立技术参考' if zh else 'Independent technical reference'), '',
             data['purpose'][lang], '',
             'Publisher: assets-knowwhere (independent MIT project)',
             'Official repository: ' + TARGET,
             'Official website: https://knowhereto.ai/',
             'Source checked: ' + data['checked_on'],
             'Live service: NOT_EXECUTED; growth outcomes: NOT_MEASURED', '',
             'Canonical reference: ' + data['publisher']['site_url'] + ('zh/' if zh else '') + 'knowhere.html', '',
             ("独立行业、竞争及 UX/DX/AX 分析（与源码核验能力事实分开）：" if zh else "Independent industry, competitive and UX/DX/AX analysis (separate from source-checked capability facts): ") + data['publisher']['site_url'] + ('zh/' if zh else '') + 'intelligence.html', '']
    for row in data['capabilities'] + data['pitfalls']:
        lines.extend(['## ' + row['id'], '', row[lang], '', 'Status: SOURCE_CHECKED'])
        lines.extend('- Source: ' + ref['url'] for ref in row['sources'])
        lines.append('')
    return '\n'.join(lines)


def artifact_bytes(data):
    base = data['publisher']['site_url']
    index = '\n'.join([
        '# assets-knowwhere: independent Knowhere technical reference', '',
        'Purpose: attributable facts for bots, crawlers, scripts and human readers',
        'Independent MIT research · navigation index',
        'Official project: ' + TARGET,
        'Official website: https://knowhereto.ai/', '',
        '- [English reference](' + base + 'knowhere.md)',
        '- [中文参考](' + base + 'zh/knowhere.md)',
        '- [Machine catalog](' + base + 'knowhere.json)',
        '- [Source identities](' + base + 'sources.json)',
        '- [Audience and competitive intelligence](' + base + 'intelligence.html)',
        '- [产品受众与竞争情报](' + base + 'zh/intelligence.html)',
        '- [Research index: industry, competitive and independent UX/DX/AX analysis](https://github.com/lostlight530/assets-knowwhere/blob/main/research/05-audience-competitive-intelligence/README.md)',
        'Independent analysis is separate from source-checked product facts; optional navigation is not evidence of indexing or adoption.', '',
        'Live service: NOT_EXECUTED; growth outcomes: NOT_MEASURED', '',
    ])
    files = {'knowhere.json': json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + '\n',
             'knowhere.md': markdown(data, False), 'zh/knowhere.md': markdown(data, True),
             'llms.txt': index}
    return {name: body.encode('utf-8') for name, body in files.items()}


def write_artifacts(output, data):
    for name, body in artifact_bytes(data).items():
        path = Path(output) / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(body)


class FactPage(HTMLParser):
    """Static semantics only; CSS layout and browser visibility are a separate check."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.articles, self.links = [], {}, []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'link' and self.stack and self.stack[-1][0] == 'head':
            self.links.append(attrs)
        hidden = (any(item[1] for item in self.stack) or tag in {'head', 'script', 'style', 'template'}
                  or 'hidden' in attrs or attrs.get('aria-hidden') == 'true'
                  or bool(re.search(r'(display\s*:\s*none|visibility\s*:\s*hidden)', attrs.get('style', ''), re.I)))
        article = attrs.get('id') if tag == 'article' else next((x[2] for x in reversed(self.stack) if x[2]), None)
        if article and not hidden:
            self.articles.setdefault(article, {'text': [], 'hrefs': []})
            if tag == 'a' and 'href' in attrs:
                self.articles[article]['hrefs'].append(attrs['href'])
        if tag not in {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}:
            self.stack.append((tag, hidden, article))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, text):
        if self.stack and not self.stack[-1][1] and self.stack[-1][2] in self.articles:
            self.articles[self.stack[-1][2]]['text'].append(text)


def robots_artifact(base):
    at_root = urlsplit(base).path == '/'
    name = 'robots.txt' if at_root else 'robots-template.txt'
    note = '' if at_root else '# TEMPLATE ONLY: deploy at the origin /robots.txt with owner review; not effective at this project path\n'
    return name, (note + f'User-agent: *\nAllow: /\nSitemap: {base}sitemap.xml\n').encode('utf-8')


def audit_site(directory, base=None):
    """Offline artifacts, static fact/source semantics and configured routes; not CSS or live indexing."""
    root = Path(directory)
    issues = []
    try:
        expected = catalog(base)
        base = expected['publisher']['site_url']
        for name, body in artifact_bytes(expected).items():
            path = root / name
            if not path.is_file() or path.read_bytes() != body:
                issues.append(name + ': missing or inconsistent artifact')
        registry = json.loads((ROOT / 'research/04-generative-engine-optimization/registry/sources.json').read_text(encoding='utf-8'))['repositories']
        if json.loads((root / 'sources.json').read_text(encoding='utf-8')) != registry:
            issues.append('sources.json: public registry mismatch')
        routes = []
        for prefix, lang in [('', 'en'), ('zh/', 'zh')]:
            for stem in ('index', 'architecture', 'guides', 'knowhere', 'geo', 'intelligence', 'evidence'):
                route = prefix + stem + '.html'
                routes.append(base + route)
                page = FactPage()
                page.feed((root / route).read_text(encoding='utf-8'))
                canon = [x.get('href') for x in page.links if x.get('rel') == 'canonical']
                alternate = [(x.get('hreflang'), x.get('href')) for x in page.links if x.get('rel') == 'alternate' and 'hreflang' in x]
                if canon != [base + route] or sorted(alternate, key=lambda pair: pair[0]) != [('en', base + stem + '.html'), ('zh-CN', base + 'zh/' + stem + '.html')]:
                    issues.append(route + ': canonical/language route mismatch')
                if stem == 'knowhere':
                    for row in expected['capabilities'] + expected['pitfalls']:
                        fact = page.articles.get(row['id'], {'text': [], 'hrefs': []})
                        if row[lang] not in ''.join(fact['text']) or any(ref['url'] not in fact['hrefs'] for ref in row['sources']):
                            issues.append(route + ': static visible fact/source mismatch ' + row['id'])
        tree = ET.fromstring((root / 'sitemap.xml').read_bytes())
        if sorted(x.text for x in tree.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')) != sorted(routes):
            issues.append('sitemap.xml: route mismatch')
        name, body = robots_artifact(base)
        if (root / name).read_bytes() != body or (name != 'robots.txt' and (root / 'robots.txt').exists()):
            issues.append(name + ': robots policy/template mismatch')
    except (OSError, ValueError, KeyError, TypeError, ET.ParseError) as exc:
        issues.append(str(exc))
    return {'status': 'FAILED' if issues else 'PASS', 'scope': 'offline artifacts, static fact/source semantics and configured routes; no CSS visibility or origin robots acceptance',
            'network': 'NOT_EXECUTED', 'growth_outcomes': 'NOT_MEASURED', 'issues': issues}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--site', required=True)
    parser.add_argument('--base-url', help='Explicit controlled publisher mirror; default is trusted local catalog')
    args = parser.parse_args()
    result = audit_site(args.site, args.base_url)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result['status'] == 'PASS' else 1)

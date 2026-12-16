import json
import html
import re
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

from scripts.build_site import build


class DiscoveryTests(unittest.TestCase):
    def test_machine_catalog_and_visible_pages_share_pinned_facts(self):
        with tempfile.TemporaryDirectory() as d:
            site = Path(d) / 'site'
            build(site, 'https://example.org/reference/')
            catalog = json.loads((site / 'knowhere.json').read_text(encoding='utf-8'))
            self.assertEqual(catalog['target']['repository'], 'https://github.com/Ontos-AI/knowhere')
            self.assertFalse(catalog['publisher']['official'])
            self.assertEqual(catalog['live_service'], 'NOT_EXECUTED')
            self.assertEqual(catalog['growth_outcomes'], 'NOT_MEASURED')
            self.assertGreaterEqual(len(catalog['capabilities']), 8)
            for row in catalog['capabilities']:
                for locale, page in [('en', 'knowhere.html'), ('zh', 'zh/knowhere.html')]:
                    self.assertIn(row[locale], html.unescape((site / page).read_text(encoding='utf-8')))
                    self.assertIn(row[locale], (site / page.replace('.html', '.md')).read_text(encoding='utf-8'))
                self.assertEqual(row['status'], 'SOURCE_CHECKED')
                self.assertTrue(all('/blob/' in ref['url'] and len(ref['commit']) == 40 for ref in row['sources']))

    def test_publisher_urls_do_not_impersonate_official_target(self):
        class Links(HTMLParser):
            def __init__(self):
                super().__init__()
                self.links = []
            def handle_starttag(self, tag, attrs):
                if tag == 'link':
                    self.links.append(dict(attrs))
        with tempfile.TemporaryDirectory() as d:
            site = Path(d) / 'site'
            build(site, 'https://example.org/reference/')
            for page in site.rglob('*.html'):
                parser = Links()
                parser.feed(page.read_text(encoding='utf-8'))
                canonical = [x['href'] for x in parser.links if x.get('rel') == 'canonical']
                self.assertEqual(canonical, ['https://example.org/reference/' + page.relative_to(site).as_posix()])
                languages = {x['hreflang'] for x in parser.links if x.get('rel') == 'alternate' and 'hreflang' in x}
                self.assertEqual(languages, {'en', 'zh-CN'})
            self.assertFalse((site / 'robots.txt').exists())
            robots = (site / 'robots-template.txt').read_text(encoding='utf-8')
            self.assertIn('Sitemap: https://example.org/reference/sitemap.xml', robots)
            sitemap = (site / 'sitemap.xml').read_text(encoding='utf-8')
            self.assertIn('https://example.org/reference/knowhere.html', sitemap)
            self.assertNotIn('<loc>https://knowhereto.ai', sitemap)

    def test_script_checker_is_offline_and_rejects_corrupt_identity(self):
        from scripts.discovery import audit_site
        with tempfile.TemporaryDirectory() as d:
            site = Path(d) / 'site'
            build(site, 'https://example.org/reference/')
            self.assertEqual(audit_site(site, 'https://example.org/reference/')['status'], 'PASS')
            path = site / 'knowhere.json'
            catalog = json.loads(path.read_text(encoding='utf-8'))
            catalog['target']['repository'] = 'https://example.org/not-knowhere'
            path.write_text(json.dumps(catalog), encoding='utf-8')
            self.assertEqual(audit_site(site)['status'], 'FAILED')

    def test_script_checker_rejects_missing_or_inconsistent_public_assets(self):
        from scripts.discovery import audit_site
        with tempfile.TemporaryDirectory() as d:
            site = Path(d) / 'site'
            build(site, 'https://example.org/reference/')
            (site / 'zh/knowhere.md').unlink()
            self.assertEqual(audit_site(site)['status'], 'FAILED')

    def test_bad_public_base_leaves_no_output(self):
        with tempfile.TemporaryDirectory() as d:
            for i, base in enumerate(['https://example.org/a/../b/', 'https://example.org/<bad>/', 'https://example.org/?token=secret/', 'https://knowhereto.ai/', 'https://docs.knowhereto.ai/', 'https://github.com/Ontos-AI/knowhere/']):
                dest = Path(d) / str(i)
                with self.assertRaises(ValueError):
                    build(dest, base)
                self.assertFalse(dest.exists())

    def test_audit_rejects_invisible_facts_corrupt_sources_and_routes(self):
        from scripts.discovery import audit_site
        base = 'https://example.org/reference/'
        for name, mutate in [
            ('comments', lambda s: '<!--' + s + '-->'),
            ('hidden', lambda s: s.replace('<article class="card"', '<article hidden class="card"')),
            ('sources', lambda s: '{}'),
            ('canonical', lambda s: s.replace(base + 'knowhere.html', base + 'wrong.html')),
            ('sitemap', lambda s: s.replace(base + 'knowhere.html', base + 'wrong.html')),
        ]:
            with self.subTest(name=name), tempfile.TemporaryDirectory() as d:
                site = Path(d) / 'site'
                build(site, base)
                file = 'sources.json' if name == 'sources' else 'sitemap.xml' if name == 'sitemap' else 'knowhere.html'
                path = site / file
                path.write_text(mutate(path.read_text(encoding='utf-8')), encoding='utf-8')
                self.assertEqual(audit_site(site, base)['status'], 'FAILED')

    def test_route_metadata_must_be_active_and_unique(self):
        from scripts.discovery import audit_site
        base = 'https://example.org/reference/'
        with tempfile.TemporaryDirectory() as d:
            site = Path(d) / 'site'
            build(site, base)
            path = site / 'knowhere.html'
            original = path.read_text(encoding='utf-8')
            canon = re.search(r'<link rel="canonical"[^>]+>', original).group()
            alternate = re.search(r'<link rel="alternate" hreflang="en"[^>]+>', original).group()
            cases = {
                'body canonical': original.replace(canon, '').replace('</body>', canon + '</body>'),
                'template canonical': original.replace(canon, '<template>' + canon + '</template>'),
                'duplicate language': original.replace(alternate, alternate * 2),
                'empty language': original.replace(alternate, alternate + '<link rel="alternate" hreflang="">'),
            }
            self.assertEqual(audit_site(site, base)['status'], 'PASS')
            for name, page in cases.items():
                with self.subTest(name=name):
                    path.write_text(page, encoding='utf-8')
                    self.assertIn('knowhere.html: canonical/language route mismatch', audit_site(site, base)['issues'])

    def test_audit_uses_trusted_base_and_alternate_is_only_equivalent_page(self):
        from scripts.discovery import audit_site
        with tempfile.TemporaryDirectory() as d:
            site = Path(d) / 'site'
            build(site, 'https://example.org/reference/')
            self.assertEqual(audit_site(site)['status'], 'FAILED')
            for path in site.rglob('*.html'):
                has_json_alternate = 'rel="alternate" type="application/json"' in path.read_text(encoding='utf-8')
                self.assertEqual(has_json_alternate, path.name == 'knowhere.html')


if __name__ == '__main__':
    unittest.main()

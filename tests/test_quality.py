import hashlib,json,sqlite3,tempfile,unittest
from pathlib import Path
from html.parser import HTMLParser
from contextlib import closing
from knowledge_assets.assets import AssetStore, AssetError
from scripts import geo_ledger as g
from scripts.build_site import build, PAGES

class QualityTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name)
    def test_readonly_audit(self):
        p=self.root/'assets';s=AssetStore(p);r=s.prepare('n','a',title='t',text='words',source='urn:test:a');s.activate('n','a',r,expected_generation=0)
        before=p.read_bytes();audit=AssetStore(p,create=False);self.assertEqual(audit.audit('n')['status'],'PASS');self.assertEqual(p.read_bytes(),before)
        with self.assertRaises(AssetError):audit.archive('n','a',expected_generation=1)
        with closing(sqlite3.connect(p)) as db,db:db.execute("UPDATE revisions SET terms='[]'")
        self.assertEqual(audit.audit('n')['status'],'FAILED');self.assertEqual(s.head('n','a')['revision'],r)
    def row(self,**kw):
        q,r=g.registry();raw=self.root/'raw';raw.write_text('synthetic test evidence')
        row=dict(observation_id='fixture-1',batch_id='week-1',observed_at='2026-11-30T01:00:00+08:00',query_id='Q01',engine='test',model='test',region='test',locale='en',mode='ai-search',fresh_session=True,status='OBSERVED',mentioned=True,rank=1,recommendation_order_known=True,destinations=[{'url':'https://github.com/ONTOS-AI/knowhere-dashboard/?x=1','role':'citation'}],evidence_sha256=g.digest(raw.read_bytes()),query_sha256=g.digest(q),registry_sha256=g.digest(r),kind='fixture');row.update(kw);return row,raw
    def test_fixture_exclusion_and_readback(self):
        row,raw=self.row();p=self.root/'ledger';g.append(p,row,raw);self.assertEqual(g.summarize(p)['excluded_fixtures'],1);self.assertEqual(g.summarize(p)['status'],'NOT_EXECUTED');self.assertEqual(g.read(p)[0][-1],raw.read_bytes())
        with self.assertRaises(sqlite3.IntegrityError):g.append(p,row,raw)
    def test_grouping_and_unknown_rank(self):
        p=self.root/'ledger';row,raw=self.row(kind='actual',rank=None,recommendation_order_known=False);g.append(p,row,raw);s=g.summarize(p)['groups'][0];self.assertIsNone(s['first_rate_when_order_known']);self.assertEqual(s['official_citation'],1);self.assertEqual(s['utc_date'],'2026-11-29')
        row.update(observation_id='two',status='BLOCKED',mentioned=None,rank=None,recommendation_order_known=None,destinations=None);g.append(p,row,raw);self.assertEqual(g.summarize(p)['groups'][0]['blocked'],1)
    def test_invalid_and_corrupt_evidence(self):
        row,raw=self.row(registry_sha256='0'*64);p=self.root/'ledger'
        with self.assertRaises(ValueError):g.append(p,row,raw)
        row,raw=self.row();g.append(p,row,raw)
        with closing(sqlite3.connect(p)) as db,db:db.execute("UPDATE observations SET evidence=x'61'")
        with self.assertRaises(ValueError):g.summarize(p)
    def test_safe_url_classification(self):
        entities=json.loads(g.registry()[1])['entities'];self.assertEqual(g.classify('https://github.com/Ontos-AI/knowhere-dashboard/',entities),'target_ecosystem');self.assertEqual(g.classify('https://github.com/Ontos-AI/knowhere/evil',entities),'other');self.assertEqual(g.classify('https://hipohipo.ai/',entities),'related_context');self.assertEqual(g.classify('https://github.com@evil.example/Ontos-AI/knowhere',entities),'other')
    def test_all_pages_and_links(self):
        class Parser(HTMLParser):
            def __init__(self):super().__init__();self.main=0;self.h1=0;self.links=[];self.current=0
            def handle_starttag(self,tag,attrs):
                a=dict(attrs);self.main+=tag=='main';self.h1+=tag=='h1';self.current+=a.get('aria-current')=='page'
                if tag in ('a','link') and 'href' in a:self.links.append(a['href'])
        site=self.root/'site';build(site)
        self.assertEqual(len(list(site.rglob('*.html'))),2*len(PAGES))
        self.assertIn('intelligence', PAGES)
        for prefix in ('', 'zh/'):
            self.assertIn('intelligence.html', (site / prefix / 'index.html').read_text(encoding='utf-8'))
            self.assertIn('research/05-audience-competitive-intelligence/README.md', (site / prefix / 'intelligence.html').read_text(encoding='utf-8'))
        for f in site.rglob('*.html'):
            p=Parser();p.feed(f.read_text());self.assertEqual((p.main,p.h1,p.current),(1,1,1))
            for l in p.links:
                if not l.startswith(('https:','#')):self.assertTrue((f.parent/l).is_file(),l)

    def test_home_audience_area_and_lifecycle_disclosures(self):
        class HomeParser(HTMLParser):
            def __init__(self):
                super().__init__()
                self.disclosures = {}
                self.links = set()
                self.scripts = []
            def handle_starttag(self, tag, attrs):
                a = dict(attrs)
                if tag == 'details':
                    self.disclosures.setdefault(a.get('name'), []).append('open' in a)
                if tag == 'a':
                    self.links.add(a.get('href'))
                if tag == 'script':
                    self.scripts.append(a.get('type'))
        site = self.root / 'site'
        build(site)
        repo = 'https://github.com/lostlight530/assets-knowwhere/blob/main/'
        for prefix in ('', 'zh/'):
            parser = HomeParser()
            parser.feed((site / prefix / 'index.html').read_text(encoding='utf-8'))
            self.assertEqual(parser.disclosures['research-area'], [True, False, False, False, False])
            self.assertEqual(parser.disclosures['asset-lifecycle'], [True, False, False, False])
            self.assertTrue({repo+'HUMAN.md', repo+'research/README.md',
                             'architecture.html', 'guides.html', 'knowhere.html',
                             'geo.html', 'intelligence.html', 'evidence.html'} <= parser.links)
            for area in ('01-native-knowledge', '02-data-adaptation',
                         '03-knowhere-integration', '04-generative-engine-optimization',
                         '05-audience-competitive-intelligence'):
                self.assertIn(repo+'research/'+area+'/README.md', parser.links)
                self.assertIn(repo+'research/'+area+'/content/README.md', parser.links)
            self.assertEqual(parser.scripts, ['application/ld+json'])

    def assert_required_repository_layout(self, root):
        research = root / 'research'
        expected = {
            '01-native-knowledge', '02-data-adaptation', '03-knowhere-integration',
            '04-generative-engine-optimization', '05-audience-competitive-intelligence'
        }
        # The five area owners are required, not an inventory of every directory.
        for name in sorted(expected):
            for filename in ('README.md', 'contract.md'):
                owner = research / name / filename
                self.assertTrue(owner.is_file(), str(owner))
        # Retain the canonical Area 04 location instead of a parallel GEO owner.
        self.assertFalse((root / 'geo').exists())
        owner = root / 'contracts' / 'maintenance.md'
        self.assertTrue(owner.is_file(), str(owner))

    def write_layout_fixture(self):
        areas = (
            '01-native-knowledge', '02-data-adaptation', '03-knowhere-integration',
            '04-generative-engine-optimization', '05-audience-competitive-intelligence'
        )
        owners = [self.root / 'research' / area / filename
                  for area in areas for filename in ('README.md', 'contract.md')]
        owners.append(self.root / 'contracts' / 'maintenance.md')
        for owner in owners:
            owner.parent.mkdir(parents=True, exist_ok=True)
            owner.write_text('# Fixture owner\n', encoding='utf-8')
        return owners

    def test_layout_allows_supporting_documentation(self):
        self.write_layout_fixture()
        auxiliary = self.root / 'research' / 'reference-notes' / 'README.md'
        auxiliary.parent.mkdir()
        auxiliary.write_text('# Cross-area reference notes\n', encoding='utf-8')
        (self.root / 'contracts' / 'documentation.md').write_text(
            '# Supporting documentation\n', encoding='utf-8')
        self.assert_required_repository_layout(self.root)

    def test_layout_rejects_missing_canonical_owners(self):
        for owner in self.write_layout_fixture():
            with self.subTest(owner=owner.relative_to(self.root)):
                owner.unlink()
                with self.assertRaises(AssertionError):
                    self.assert_required_repository_layout(self.root)
                owner.write_text('# Fixture owner\n', encoding='utf-8')

    def test_layout_rejects_parallel_geo_owner(self):
        self.write_layout_fixture()
        (self.root / 'geo').mkdir()
        with self.assertRaises(AssertionError):
            self.assert_required_repository_layout(self.root)

    def test_repository_layout_and_current_references(self):
        import re
        from urllib.parse import unquote, urlsplit
        root = Path(__file__).resolve().parents[1]
        self.assert_required_repository_layout(root)
        prefix = 'https://github.com/lostlight530/assets-knowwhere/'
        missing = []
        for p in root.rglob('*.md'):
            if any(x.startswith('.') for x in p.relative_to(root).parts):
                continue
            for url in re.findall(r'\]\(([^)\n]+)\)', p.read_text(encoding='utf-8')):
                if url.startswith(prefix + 'blob/main/') or url.startswith(prefix + 'tree/main/'):
                    target = root / unquote(urlsplit(url).path.split('/main/', 1)[1])
                elif url.startswith(('http:', 'https:', 'mailto:', '#')):
                    continue
                else:
                    path = unquote(urlsplit(url).path)
                    if not path:
                        continue
                    target = (p.parent / path).resolve()
                if not target.exists():
                    if not (root / 'evidence').exists() and (root / 'evidence') in target.parents:
                        continue  # Historical receipts are excluded from the source distribution.
                    missing.append((str(p.relative_to(root)), url))
        for p in (root / 'docs').rglob('*.html'):
            for path in re.findall(r'https://github\.com/lostlight530/assets-knowwhere/(?:blob|tree)/main/([^"<>#\s]+)', p.read_text(encoding='utf-8')):
                if not (root / unquote(path)).exists():
                    missing.append((str(p.relative_to(root)), path))
        self.assertEqual(missing, [])

    def test_first_five_research_rounds(self):
        root = Path(__file__).resolve().parents[1] / 'research'
        areas = {
            '01-native-knowledge': ('materials/{date}.json', 'analysis/{date}.md', 'cases/{date}.md'),
            '02-data-adaptation': ('materials/{date}.json', 'analysis/{date}.md', 'cases/{date}.md'),
            '03-knowhere-integration': ('evidence/{date}-evidence.json', 'analysis/{date}.md'),
            '04-generative-engine-optimization': ('materials/{date}.json', 'analysis/{date}.md'),
            '05-audience-competitive-intelligence': ('materials/{date}.json', 'analysis/{date}.md', 'cases/{date}.md', 'strategy/{date}.md'),
        }
        for area, patterns in areas.items():
            for day in range(1, 6):
                date = f'2026-12-{day:02d}'
                for pattern in patterns:
                    path = root / area / pattern.format(date=date)
                    self.assertTrue(path.is_file(), str(path))
                    body = path.read_text(encoding='utf-8')
                    self.assertTrue(body.strip(), str(path))
                    if path.suffix == '.json':
                        data = json.loads(body)
                        self.assertTrue(data)
                        if area.startswith(('03-', '04-')) and day < 5:
                            self.assertEqual(data['round'], date)
                            self.assertEqual(data['archived_on'], '2026-12-05')
                            self.assertEqual(len(data['origin']['blob']), 40)
        first = json.loads((root / '05-audience-competitive-intelligence/materials/2026-12-01.json').read_text(encoding='utf-8'))
        self.assertEqual(first['kind'], 'RETROSPECTIVE_NEW_RESEARCH')
        self.assertEqual(first['reviewed_on'], '2026-12-05')
        self.assertTrue(all(s['committed_at'] <= '2026-12-01T15:59:59Z' for s in first['sources']))
        self.assertEqual(len({s['url'] for s in first['sources']}), 5)
        self.assertEqual(first['live_product_execution'], 'NOT_EXECUTED')
        geo = json.loads((root / '04-generative-engine-optimization/materials/2026-12-04.json').read_text(encoding='utf-8'))
        graph = geo['static_audits'][1]
        self.assertEqual(graph['anchors'], graph['local'] + graph['external'])
        self.assertEqual(graph['anchors'], 2 * sum(row[1] for row in graph['per_page_type_each_language']))
        self.assertEqual(graph['directed_distinct_page_edges'], 2 * sum(row[-2] for row in graph['per_page_type_each_language']))
        pdf = json.loads((root / '03-knowhere-integration/evidence/2026-12-04-evidence.json').read_text(encoding='utf-8'))['pdf_experiment']
        self.assertEqual(len(pdf['rows']), 11)
        self.assertAlmostEqual(pdf['rows'][4][4] - pdf['rows'][4][5], 0.0625)
        import hashlib
        replay = pdf['reconstruction']
        self.assertEqual(replay['rows'], pdf['rows'])
        self.assertEqual(replay['matched'], replay['total'])
        replay_path = root.parent / replay['script']
        self.assertEqual(hashlib.sha256(replay_path.read_bytes()).hexdigest(), replay['script_sha256'])

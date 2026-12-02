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
            self.assertIn('research/intelligence/README.md', (site / prefix / 'intelligence.html').read_text(encoding='utf-8'))
        for f in site.rglob('*.html'):
            p=Parser();p.feed(f.read_text());self.assertEqual((p.main,p.h1,p.current),(1,1,1))
            for l in p.links:
                if not l.startswith(('https:','#')):self.assertTrue((f.parent/l).is_file(),l)

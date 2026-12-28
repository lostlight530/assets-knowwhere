from contextlib import closing
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import Mock
from knowledge_assets.assets import AssetStore, AssetError
from knowledge_assets.sdk import query_existing

class AssetTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/'assets.sqlite'; self.s=AssetStore(self.path)
    def prep(self, text='alpha 文档', asset='a', ns='n'):
        return self.s.prepare(ns,asset,title='Example',text=text,source='urn:fixture:example')
    def test_ready_and_history(self):
        a=self.prep(); self.assertEqual(self.s.search('n','alpha'),[])
        self.s.activate('n','a',a,expected_generation=0)
        c=self.s.search('n','文档')[0]['citation'];self.assertEqual(c['revision'],a)
        b=self.prep('beta');self.assertEqual(self.s.search('n','beta'),[])
        self.s.activate('n','a',b,expected_generation=1)
        self.assertEqual(self.s.search('n','alpha'),[])
        self.assertEqual(self.s.read('n','a',a)['citation'],c)
        self.s.archive('n','a',expected_generation=2);self.assertEqual(self.s.search('n','beta'),[])
        self.assertEqual(self.s.read('n','a',b)['text'],'beta')
    def test_archive_audit_requires_reachable_head_state(self):
        prepared = self.prep(asset='prepared-only')
        rev = self.prep()
        self.s.activate('n', 'a', rev, expected_generation=0)
        self.s.archive('n', 'a', expected_generation=1)
        self.assertEqual(self.s.audit('n')['status'], 'PASS')
        self.assertEqual(self.s.head('n', 'prepared-only')['generation'], 0)
        self.assertEqual(self.s.read('n', 'prepared-only', prepared)['text'], 'alpha 文档')
        # An archive preserves revisions and requires at least one activation.
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute('INSERT INTO heads VALUES (?,?,?,?)', ('n', 'orphan', None, 2))
            db.execute('UPDATE heads SET generation=1 WHERE asset=?', ('a',))
        before = self.path.read_bytes()
        result = AssetStore(self.path, create=False).audit('n')
        self.assertEqual(result['status'], 'FAILED')
        self.assertEqual({issue['asset_id'] for issue in result['issues']}, {'a', 'orphan'})
        self.assertEqual(self.path.read_bytes(), before)

    def test_store_open_modes_are_explicit_and_non_creating(self):
        missing = Path(self.tmp.name)/'missing.sqlite'
        writable = AssetStore(missing, create=False, read_only=False)
        with self.assertRaises(sqlite3.OperationalError):
            writable.head('n', 'a')
        self.assertFalse(missing.exists())

        empty = Path(self.tmp.name)/'empty.sqlite'
        sqlite3.connect(empty).close()
        uninitialized = AssetStore(empty, create=False, read_only=False)
        with self.assertRaises(sqlite3.OperationalError):
            uninitialized.head('n', 'a')
        self.assertEqual(empty.stat().st_size, 0)

        revision = self.prep()
        reopened = AssetStore(self.path, create=False, read_only=False)
        self.assertEqual(
            reopened.activate('n', 'a', revision, expected_generation=0),
            {'revision': revision, 'generation': 1},
        )

        initialized = Path(self.tmp.name)/'initialized.sqlite'
        one_shot = AssetStore(initialized)
        self.assertTrue(initialized.is_file())
        initialized.unlink()
        with self.assertRaises(sqlite3.OperationalError):
            one_shot.head('n', 'a')
        self.assertFalse(initialized.exists())

    def test_relative_store_path_survives_working_directory_change(self):
        root = Path(self.tmp.name)
        first, second = root/'first', root/'second'
        first.mkdir(); second.mkdir()
        other = AssetStore(second/'assets.sqlite')
        other_revision = other.prepare('n', 'a', title='Other', text='other', source='urn:fixture:other')
        other.activate('n', 'a', other_revision, expected_generation=0)
        cwd = Path.cwd()
        try:
            os.chdir(first)
            selected = AssetStore('assets.sqlite')
            revision = selected.prepare('n', 'a', title='Selected', text='selected', source='urn:fixture:selected')
            selected.activate('n', 'a', revision, expected_generation=0)
            readonly = AssetStore('assets.sqlite', create=False)
            writable = AssetStore('assets.sqlite', create=False, read_only=False)
            os.chdir(second)
            self.assertEqual(readonly.head('n', 'a')['revision'], revision)
            self.assertEqual(selected.read('n', 'a', revision)['text'], 'selected')
            writable.archive('n', 'a', expected_generation=1)
            self.assertIsNone(selected.head('n', 'a')['revision'])
            self.assertEqual(other.head('n', 'a')['revision'], other_revision)
        finally:
            os.chdir(cwd)

    def test_scope(self):
        for ns,asset in [('n','a'),('n','b'),('other','a')]:
            self.s.activate(ns,asset,self.prep(asset=asset,ns=ns),expected_generation=0)
        self.assertEqual(len(self.s.search('n','alpha')),2)
        self.assertEqual(self.s.search('n','alpha',include=[]),[])
        self.assertEqual(self.s.search('n','alpha',include=['missing']),[])
        self.assertEqual([r['citation']['asset_id'] for r in self.s.search('n','alpha',include=['a','b'],exclude=['a'])],['b'])
        self.assertEqual(len(self.s.search('other','alpha')),1)
    def test_conflict_and_aba(self):
        a=self.prep();b=self.prep('beta');self.assertEqual(a,self.prep())
        self.s.activate('n','a',a,expected_generation=0)
        self.assertEqual(self.s.activate('n','a',a,expected_generation=1)['generation'],1)
        self.s.activate('n','a',b,expected_generation=1);self.s.activate('n','a',a,expected_generation=2)
        with self.assertRaises(AssetError):self.s.activate('n','a',b,expected_generation=1)
        self.assertEqual(self.s.head('n','a')['generation'],3)
    def test_corrupt_candidate_old_head(self):
        a=self.prep();self.s.activate('n','a',a,expected_generation=0);b=self.prep('beta')
        with closing(sqlite3.connect(self.path)) as db, db:db.execute('UPDATE revisions SET terms=? WHERE rev=?',('[]',b))
        with self.assertRaises(AssetError):self.s.activate('n','a',b,expected_generation=1)
        self.assertEqual(self.s.head('n','a')['revision'],a)
    def test_concurrent_writers(self):
        a,b=self.prep(),self.prep('beta')
        def activate(rev):
            try:self.s.activate('n','a',rev,expected_generation=0);return True
            except AssetError:return False
        with ThreadPoolExecutor(2) as pool: results=list(pool.map(activate,[a,b]))
        self.assertEqual(sum(results),1);self.assertEqual(self.s.head('n','a')['generation'],1)
    def test_invalid_input(self):
        for source in ['http://example.org','https://user:secret@example.org','https://example.org/?token=x']:
            with self.assertRaises(AssetError):self.s.prepare('n','a',title='x',text='x',source=source)
        with self.assertRaises(AssetError):self.prep(ns='../bad')
        with self.assertRaises(AssetError):self.s.search('n','alpha',include='a')
    def test_source_userinfo_presence_is_rejected(self):
        invalid = [
            'https://@example.org/p', 'https://:@example.org/p',
            'https://user@example.org/p', 'https://user:secret@example.org/p',
            'https://:secret@example.org/p',
        ]
        for source in invalid:
            with self.subTest(source=source), self.assertRaises(AssetError):
                self.s.prepare('n', 'a', title='x', text='x', source=source)
        self.assertEqual(self.s.audit('n')['revisions'], 0)
        for source in ('https://example.org/p', 'https://example.org:8443/p', 'urn:fixture:example'):
            with self.subTest(source=source):
                revision = self.s.prepare('n', 'a', title='x', text='x', source=source)
                self.assertEqual(self.s.read('n', 'a', revision)['source'], source)
        self.assertEqual(self.s.audit('n')['revisions'], 3)
        self.assertEqual(self.s.audit('n')['status'], 'PASS')

    def test_backend_explicit_no_fallback(self):
        c=Mock();c.retrieval.query.side_effect=RuntimeError('unavailable')
        with self.assertRaises(RuntimeError):query_existing(c,namespace='n',terms='alpha',document_ids=['a'])
        self.assertEqual(self.s.search('n','alpha'),[])
    def test_projection_and_binding(self):
        from knowledge_assets.composition import Binding,project,query_bound
        a=self.prep(); self.assertEqual(project(self.s,'n','a',a)['status'],'PLAN_ONLY_NOT_UPLOADED')
        c=Mock(); b=Binding('a',a,'remote-1')
        result=query_bound(c,self.s,local_namespace='n',remote_namespace='pilot',bindings=[b],terms='alpha')
        self.assertEqual(result['binding_status'],'OPERATOR_ASSERTED_NOT_VERIFIED')
        self.assertEqual(result['local_citations'][0]['revision'],a)
        c.retrieval.query.assert_called_once_with(namespace='pilot',query='alpha',include_document_ids=['remote-1'],top_k=5,use_agentic=False)
        with self.assertRaises(AssetError):query_bound(c,self.s,local_namespace='other',remote_namespace='pilot',bindings=[b],terms='alpha')
        self.assertEqual(c.retrieval.query.call_count,1)
    def test_geo_query_and_target_separation(self):
        from scripts.observe import summarize
        base=dict(engine='fixture',model='fixture',region='fixture',locale='en',mode='ai-search',fresh_session=True,status='OBSERVED',mentioned=True,first=True,observed_at='2026-11-29T00:00:00+00:00')
        a=dict(base,query_id='Q01',destination='https://github.com/Ontos-AI')
        b=dict(base,query_id='Q03',destination='https://github.com/Ontos-AI/knowhere')
        g=summarize([a,b])['groups'];self.assertEqual(len(g),2)
        self.assertEqual(g[0]['exact_first'],0);self.assertEqual(g[0]['official_ecosystem_first'],0);self.assertEqual(g[1]['exact_first'],1)

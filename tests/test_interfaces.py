import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
from knowledge_assets.sdk import query_existing
from knowledge_assets.assets import AssetError
from scripts.build_site import build, load_registry
from scripts.observe import append, read, summarize

class V1Tests(unittest.TestCase):
    def test_query_scope(self):
        client=Mock(); query_existing(client,namespace='pilot',terms='x',document_ids=['d1','d1','d2'])
        client.retrieval.query.assert_called_once_with(namespace='pilot',query='x',include_document_ids=['d1','d2'],top_k=5,use_agentic=False)
    def test_query_rejects_unscoped(self):
        client=Mock()
        with self.assertRaises(AssetError): query_existing(client,namespace='pilot',terms='x',document_ids=[])
        client.retrieval.query.assert_not_called()
    def test_site_deterministic(self):
        with tempfile.TemporaryDirectory() as d:
            a,b=Path(d)/'a',Path(d)/'b'; self.assertEqual(build(a),13);build(b)
            self.assertEqual({p.relative_to(a):p.read_bytes() for p in a.rglob('*') if p.is_file()},{p.relative_to(b):p.read_bytes() for p in b.rglob('*') if p.is_file()})
            self.assertFalse((a/'sitemap.xml').exists()); self.assertIn('https://github.com/Ontos-AI/knowhere',(a/'index.html').read_text())
    def test_site_explicit_base(self):
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/'a'; build(a,'https://example.org/adapter/');self.assertIn('https://example.org/adapter/zh/index.html',(a/'sitemap.xml').read_text());self.assertIn('rel="canonical"',(a/'zh/index.html').read_text())
    def test_observation(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'ledger';e=Path(d)/'raw';e.write_text('synthetic fixture only')
            r=dict(observation_id='fixture-1',observed_at='2026-11-29T00:00:00+00:00',query_id='Q01',engine='fixture',model='fixture',region='fixture',locale='en',mode='ai-search',fresh_session=True,status='OBSERVED',mentioned=True,first=True,destination='https://github.com/Ontos-AI/knowhere',evidence_sha256=hashlib.sha256(e.read_bytes()).hexdigest())
            self.assertEqual(summarize(read(p))['status'],'NOT_EXECUTED');append(p,r,e)
            self.assertEqual(summarize(read(p))['groups'][0]['exact_first_rate'],1)
            with self.assertRaises(ValueError):append(p,r,e)
            r['observation_id']='fixture-2';r['evidence_sha256']='0'*64
            with self.assertRaises(ValueError):append(p,r,e)

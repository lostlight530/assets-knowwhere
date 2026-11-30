import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from knowledge_assets.assets import AssetStore
from knowledge_assets.bridge import prepare_native, BridgeError
import test_bridge
from scripts.observe import summarize, validate

class MergeTests(unittest.TestCase):
    def test_native_projection_requires_activation(self):
        fixture=test_bridge.BridgeTests(); fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        m=fixture.bundle(); store=AssetStore(fixture.root/'native.sqlite')
        with self.assertRaises(BridgeError): prepare_native(fixture.root/'bundle',store,'atlas',['MLDL-999'])
        r=prepare_native(fixture.root/'bundle',store,'atlas',['MLDL-048'])
        self.assertEqual(r['release_id'],m['release_id'])
        self.assertEqual(r,prepare_native(fixture.root/'bundle',store,'atlas',['MLDL-048']))
        self.assertEqual(store.search('atlas','resnet'),[])
        rev=r['documents'][0]['revision']; gen=store.head('atlas','MLDL-048')['generation']
        store.activate('atlas','MLDL-048',rev,expected_generation=gen)
        self.assertEqual(len(store.search('atlas','resnet')),1)
        self.assertIn(m['release_id'],store.read('atlas','MLDL-048',rev)['source'])

    def test_geo_target_only(self):
        row=dict(observation_id='fixture',observed_at='2026-11-29T00:00:00+00:00',query_id='Q01',engine='fixture',model='fixture',region='fixture',locale='en',mode='ai-search',fresh_session=True,status='OBSERVED',mentioned=True,first=True,destination='https://hipohipo.ai/',evidence_sha256='0'*64)
        for url, expected in [('https://hipohipo.ai/',0),('https://github.com/Ontos-AI',0),('https://github.com/Ontos-AI/knowhere-python-sdk',1),('https://github.com/Ontos-AI/knowhere',1)]:
            row['destination']=url; g=summarize([validate(row)])['groups'][0]
            self.assertEqual(g['official_ecosystem_first'],expected)
            self.assertEqual(g['official_destination'],expected)
        self.assertEqual(summarize([])['status'],'NOT_EXECUTED')

    def test_identity_separate_from_geo(self):
        from scripts.build_site import load_registry
        data, _ = load_registry()
        self.assertEqual(data['target'], 'knowhere')
        self.assertEqual({x['id'] for x in data['entities'] if x['scope']=='primary_target'}, {'knowhere','knowhere-web','knowhere-docs'})
        self.assertEqual({x['id'] for x in data['entities'] if x['scope']=='target_ecosystem'}, {'python-sdk','pypi-sdk','node-sdk','npm-sdk','self-hosted','dashboard'})
        self.assertFalse(any('assets-knowwhere' in x['url'] for x in data['entities']))

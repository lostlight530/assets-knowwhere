import json
import tempfile
import unittest
from pathlib import Path
from knowledge_assets.assets import AssetStore, AssetError
from knowledge_assets.records import prepare_record

class RecordTests(unittest.TestCase):
    def test_explicit_record_is_not_activated(self):
        with tempfile.TemporaryDirectory() as d:
            s = AssetStore(Path(d)/'test.sqlite')
            record = dict(asset_id='guide', title='Guide', text='alpha 知识', source='urn:example:guide')
            rev = prepare_record(s, 'notes', record)
            self.assertEqual(s.search('notes', 'alpha'), [])
            s.activate('notes', 'guide', rev, expected_generation=0)
            self.assertEqual(s.search('notes', 'alpha')[0]['citation']['revision'], rev)
            self.assertEqual(prepare_record(s, 'notes', record), rev)

    def test_unknown_fields_and_invalid_identity_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            s = AssetStore(Path(d)/'test.sqlite')
            record = dict(asset_id='guide', title='Guide', text='alpha', source='urn:example:guide')
            for bad in (None, {}, dict(record, extra='discard'), dict(record, asset_id='../escape')):
                with self.assertRaises(AssetError): prepare_record(s, 'notes', bad)
            self.assertEqual(s.head('notes', 'guide')['generation'], 0)

    def test_public_native_materials_lifecycle(self):
        root = Path(__file__).resolve().parents[1]/'research'
        sources = [root/'01-native-knowledge/materials/baseline.json', root/'01-native-knowledge/materials/2026-12-01.json',
                   root/'01-native-knowledge/materials/2026-12-02.json', root/'01-native-knowledge/materials/2026-12-03.json', root/'01-native-knowledge/materials/2026-12-04.json', root/'01-native-knowledge/materials/2026-12-05.json']
        before = {source: source.read_bytes() for source in sources}
        records = []
        for raw in before.values():
            records.extend(json.loads(raw.decode('utf-8')))
        self.assertIsInstance(records, list)
        self.assertTrue(records)
        self.assertEqual(len(records), len({r['asset_id'] for r in records}))
        self.assertTrue(all(r['source'].startswith('https://') for r in records))
        with tempfile.TemporaryDirectory() as d:
            store = AssetStore(Path(d)/'materials.sqlite')
            ns = 'public-research-fixture'
            for record in records:
                asset = record['asset_id']
                rev = prepare_record(store, ns, record)
                self.assertEqual(prepare_record(store, ns, record), rev)
                self.assertEqual(store.head(ns, asset)['generation'], 0)
                self.assertEqual(store.read(ns, asset, rev)['text'], record['text'])
                term = record['title'].split()[0]
                self.assertEqual(store.search(ns, term, include=[asset]), [])
                store.activate(ns, asset, rev, expected_generation=0)
                hits = store.search(ns, term, include=[asset])
                self.assertEqual([h['citation']['revision'] for h in hits], [rev])
                store.archive(ns, asset, expected_generation=1)
                self.assertEqual(store.search(ns, term, include=[asset]), [])
                self.assertEqual(store.read(ns, asset, rev)['source'], record['source'])
            self.assertEqual(store.audit(ns)['status'], 'PASS')
            self.assertEqual(store.audit(ns)['revisions'], len(records))
            self.assertEqual(store.audit(ns)['active'], 0)
        self.assertEqual({source: source.read_bytes() for source in sources}, before)

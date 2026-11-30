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

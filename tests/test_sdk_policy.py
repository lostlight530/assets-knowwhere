import types
import unittest
from unittest.mock import patch

from knowledge_assets.sdk import connect_explicit
from knowledge_assets.assets import AssetError


class SDKPolicyTests(unittest.TestCase):
    def test_explicit_connection_disables_hidden_sdk_retries(self):
        class Client:
            def __init__(self, **configuration):
                self.configuration = configuration
        with patch('knowledge_assets.sdk.version', return_value='2.2.1'), patch.dict(
            'sys.modules', {'knowhere': types.SimpleNamespace(Knowhere=Client)}
        ):
            client = connect_explicit('test-only-not-a-real-key')
        self.assertEqual(client.configuration, {
            'api_key': 'test-only-not-a-real-key',
            'base_url': 'https://api.knowhereto.ai',
            'max_retries': 0,
        })

    def test_unreviewed_sdk_is_rejected_before_client_creation(self):
        with patch('knowledge_assets.sdk.version', return_value='99.0.0'):
            with self.assertRaises(AssetError):
                connect_explicit('test-only-not-a-real-key')

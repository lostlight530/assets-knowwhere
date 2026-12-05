"""Local/mock integration assertions; no upstream process or network."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock
from knowledge_assets.assets import AssetStore, AssetError
from knowledge_assets.sdk import query_existing
from knowledge_assets.composition import Binding, query_bound

class IntegrationRoundTests(unittest.TestCase):
    def test_remote_error_propagates_once_and_scope_is_fixed(self):
        client=Mock()
        client.retrieval.query.side_effect=TimeoutError("synthetic uncertain outcome")
        with self.assertRaises(TimeoutError):
            query_existing(client, namespace="n", terms="query", document_ids=["d1","d1","d2"])
        client.retrieval.query.assert_called_once_with(namespace="n", query="query", include_document_ids=["d1","d2"], top_k=5, use_agentic=False)

    def test_pinned_history_not_latest_and_remote_identity_is_separate(self):
        with tempfile.TemporaryDirectory() as d:
            store=AssetStore(Path(d)/"assets.sqlite")
            old=store.prepare("n","a",title="A",text="old",source="urn:example:old")
            new=store.prepare("n","a",title="A",text="new",source="urn:example:new")
            store.activate("n","a",old,expected_generation=0)
            store.activate("n","a",new,expected_generation=1)
            client=Mock()
            response={"evidence":"unverified remote value"}
            client.retrieval.query.return_value=response
            r=query_bound(client,store,local_namespace="n",remote_namespace="remote",bindings=[Binding("a",old,"remote-id")],terms="query")
            self.assertEqual(r["local_citations"][0]["revision"],old)
            self.assertEqual(r["binding_status"],"OPERATOR_ASSERTED_NOT_VERIFIED")
            self.assertIs(r["response"],response)
            self.assertEqual(r["remote_document_ids"],["remote-id"])
            client.retrieval.query.assert_called_once_with(namespace="remote",query="query",include_document_ids=["remote-id"],top_k=5,use_agentic=False)
            client.reset_mock()
            with self.assertRaises(AssetError):
                query_bound(client,store,local_namespace="n",remote_namespace="remote",bindings=[Binding("a",old,"same"),Binding("a",new,"same")],terms="query")
            client.retrieval.query.assert_not_called()

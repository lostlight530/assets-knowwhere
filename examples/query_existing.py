"""Explicit interactive query; may consume quota, record activity or queue enrichment. No explicit upload command."""
import argparse
from getpass import getpass
from knowledge_assets.sdk import connect_explicit, query_existing

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--namespace', required=True)
    p.add_argument('--document-id', action='append', required=True)
    p.add_argument('--query', required=True)
    p.add_argument('--allow-remote-query', action='store_true')
    a = p.parse_args()
    if not a.allow_remote_query:
        p.error('Explicit remote query approval required')
    client = connect_explicit(getpass('Authorized Knowhere API key: '))
    result = query_existing(client, namespace=a.namespace, terms=a.query, document_ids=a.document_id)
    print(result.model_dump_json(indent=2))

"""Generic explicit JSON record boundary; preparation never activates content."""
from .assets import AssetError, AssetStore

def prepare_record(store: AssetStore, namespace, record):
    if not isinstance(record, dict) or set(record) != {'asset_id', 'title', 'text', 'source'}:
        raise AssetError('Expected exactly asset_id, title, text and source')
    return store.prepare(namespace, record['asset_id'], title=record['title'],
                         text=record['text'], source=record['source'])

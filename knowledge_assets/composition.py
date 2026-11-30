"""Explicit local-to-remote binding. Never uploads, discovers IDs or retries elsewhere."""
from dataclasses import dataclass
from .assets import AssetStore, identifier, AssetError
from .sdk import query_existing

@dataclass(frozen=True)
class Binding:
    asset_id: str
    revision: str
    remote_document_id: str


def project(store: AssetStore, namespace, asset_id, revision):
    """Return a reviewable text payload; caller owns rights and external transfer."""
    item=store.read(namespace,asset_id,revision)
    return {'status':'PLAN_ONLY_NOT_UPLOADED','citation':item['citation'],
            'filename':f'{identifier(asset_id)}.md',
            'text':f"# {item['title']}\n\n{item['text']}\n\nSource: {item['source']}\n"}


def query_bound(client, store: AssetStore, *, local_namespace, remote_namespace, bindings, terms, top_k=5):
    """Verify local pinned revisions and pass only caller-supplied remote IDs.

    Binding is an operator assertion, not proof of remote equivalence. No
    fallback on errors and no claim that a remote citation matches local content.
    """
    if not isinstance(bindings,(list,tuple)) or not bindings:
        raise AssetError('Explicit nonempty bindings required')
    local=[]; remote=[]
    for b in bindings:
        if not isinstance(b,Binding) or not isinstance(b.remote_document_id,str) or not b.remote_document_id.strip():
            raise AssetError('Invalid explicit binding')
        if b.remote_document_id in remote: raise AssetError('Ambiguous remote ID')
        local.append(store.read(local_namespace,b.asset_id,b.revision)['citation']);remote.append(b.remote_document_id)
    response=query_existing(client,namespace=remote_namespace,terms=terms,document_ids=remote,top_k=top_k)
    return {'mode':'REMOTE_SDK','binding_status':'OPERATOR_ASSERTED_NOT_VERIFIED','local_citations':local,'remote_document_ids':remote,'response':response}

"""Explicit query-only integration, not a promise of zero remote side effects.

No login/upload or wrapper retry. connect_explicit disables SDK retries;
caller-supplied clients retain their caller-owned transport policy.
"""
from importlib.metadata import version
import re
from .assets import AssetError

LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}")

def _match(pattern, value):
    return isinstance(value, str) and pattern.fullmatch(value) is not None

SDK_VERSION = "2.2.1"


def query_existing(client, *, namespace, terms, document_ids, top_k=5):
    """Query only explicitly selected existing document IDs with a supplied client.

    Caller owns authorization, quotas and endpoint. Return the SDK response
    unchanged; a response is not a verified citation or an adoption event.
    """
    if not _match(LABEL, namespace) or not isinstance(terms, str) or not terms.strip():
        raise AssetError("Explicit namespace and nonempty query required")
    if not isinstance(document_ids, (list, tuple)) or not document_ids or any(
        not isinstance(x, str) or not x.strip() for x in document_ids
    ):
        raise AssetError("Select at least one existing document ID")
    if type(top_k) is not int or not 1 <= top_k <= 20:
        raise AssetError("top_k must be between 1 and 20")
    return client.retrieval.query(namespace=namespace, query=terms,
        include_document_ids=list(dict.fromkeys(document_ids)), top_k=top_k,
        use_agentic=False)


def connect_explicit(api_key):
    """Use the reviewed SDK version; no implicit credential loading here."""
    if not isinstance(api_key, str) or not api_key.strip():
        raise AssetError("Explicit key required")
    if version("knowhere-python-sdk") != SDK_VERSION:
        raise AssetError("Unreviewed SDK version; update compatibility evidence first")
    from knowhere import Knowhere
    return Knowhere(api_key=api_key, base_url="https://api.knowhereto.ai", max_retries=0)

"""Replay the pinned query_existing wrapper contract without a remote service."""
from __future__ import annotations

from knowledge_assets.assets import AssetError
from knowledge_assets.sdk import query_existing


class Spy:
    def __init__(self, result=None, error=None, return_self=False):
        self.retrieval = self
        self.calls = []
        self.result = result
        self.error = error
        self.return_self = return_self

    def query(self, **kwargs):
        self.calls.append(kwargs)
        if self.error is not None:
            raise self.error
        return self if self.return_self else self.result


def main() -> None:
    checks = 0
    spy = Spy(return_self=True)
    assert query_existing(spy, namespace="scope", terms="page",
                          document_ids=["B", "A", "B"], top_k=3) is spy
    checks += 1
    assert spy.calls == [{
        "namespace": "scope", "query": "page",
        "include_document_ids": ["B", "A"], "top_k": 3,
        "use_agentic": False,
    }]
    checks += 1
    try:
        query_existing(spy, namespace="scope", terms="page", document_ids=[])
    except AssetError:
        checks += 1
    else:
        raise AssertionError("empty document scope was accepted")
    assert len(spy.calls) == 1
    checks += 1

    empty = []
    empty_client = Spy(result=empty)
    assert query_existing(empty_client, namespace="scope", terms="page",
                          document_ids=["A"]) is empty
    checks += 1
    assert len(empty_client.calls) == 1
    checks += 1

    failure = TimeoutError("teaching timeout")
    timeout_client = Spy(error=failure)
    try:
        query_existing(timeout_client, namespace="scope", terms="page",
                       document_ids=["A"])
    except TimeoutError as exc:
        assert exc is failure
        checks += 1
    else:
        raise AssertionError("timeout was not propagated")
    assert len(timeout_client.calls) == 1
    checks += 1

    assert checks == 8
    print(f"checks={checks} status=PASS")


if __name__ == "__main__":
    main()

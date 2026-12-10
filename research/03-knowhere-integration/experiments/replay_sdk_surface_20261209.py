"""Offline SDK source-surface replay; pass the pinned SDK and wrapper files."""
import argparse
import ast
import hashlib
import json
from pathlib import Path


def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def names(node):
    return {a.arg for a in node.args.posonlyargs + node.args.args + node.args.kwonlyargs}


def replay(sdk, wrapper):
    assert git_blob(sdk) == "2ce427ed4448fe6805bb89d8d0004ff604f6bdd2"
    assert git_blob(wrapper) == "00fe3cb0daef651396ee82465d57911aec703342"
    methods = [n for n in ast.walk(ast.parse(sdk)) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == "query"]
    assert any(isinstance(n, ast.FunctionDef) for n in methods)
    assert any(isinstance(n, ast.AsyncFunctionDef) for n in methods)
    assert all("include_images" not in names(n) for n in methods)
    tree = ast.parse(wrapper)
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "query_existing")
    assert "include_images" not in names(fn)
    calls = [n for n in ast.walk(fn) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "query"]
    assert len(calls) == 1
    fields = {k.arg for k in calls[0].keywords}
    assert fields == {"namespace", "query", "include_document_ids", "top_k", "use_agentic"}
    return {"sdk_query_methods": len(methods), "wrapper_forwarded_fields": sorted(fields), "include_images": False}


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("sdk", type=Path)
    p.add_argument("wrapper", type=Path)
    a = p.parse_args()
    print(json.dumps(replay(a.sdk.read_bytes(), a.wrapper.read_bytes()), indent=2))

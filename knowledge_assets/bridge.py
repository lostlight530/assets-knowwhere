"""Generate and verify Model Atlas release documents, with a local-only replay."""
from __future__ import annotations

import csv
import hashlib
import io
import ipaddress
import json
import re
import shutil
from datetime import date
from pathlib import Path
from tempfile import mkdtemp
from urllib.parse import urlsplit

SCHEMA = "model-atlas-knowhere/v1"
CATALOG = "catalog/model_catalog.csv"
LEDGER = "catalog/source_audit.csv"
CAT = "domain family model_or_variant zh_summary en_summary tasks strengths limitations implementation_ecosystem primary_reference".split()
CAT_EXTENDED = ["entry_id", *CAT, *"domain_zh family_zh tasks_zh strengths_zh limitations_zh implementation_ecosystem_zh source_note_zh source_note_sha256".split()]
LED = "entry_id domain model_or_variant reference_urls source_kind audit_status checked_at audit_note".split()
DOC_FIELDS = ("domain", "family", "model_or_variant", "zh_summary", "en_summary", "tasks", "limitations")
SOURCE_KINDS = {"official_or_primary_reference", "paper_or_research_record", "official_documentation", "official_repository_or_release"}
HEX = re.compile(r"[a-f0-9]{64}")
ENTRY = re.compile(r"MLDL-[0-9]{3,9}")
LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}")
KEYS = {"entry_id", "model_or_variant", "document_sha256", "checked_at", "source_kind", "reference_urls"}
MAX_SOURCE = 2_000_000
SCOPE = "Source identity only; this document does not assert runtime execution, benchmarks, weights or licensing."


class BridgeError(ValueError):
    """An unsafe or inconsistent local input was rejected."""


def _digest(raw):
    return hashlib.sha256(raw).hexdigest()


def _json(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")


def _match(pattern, value):
    return isinstance(value, str) and pattern.fullmatch(value) is not None


def _text(value):
    if not isinstance(value, str) or not value.strip() or len(value) > 2000 or any(ord(c) < 32 for c in value):
        raise BridgeError("An exported catalog value is empty, oversize or multiline")
    # Make feed text inert as Markdown even if it resembles a link, image or HTML.
    return re.sub(r"([\\`*_{}\[\]()#+.!<>|&])", r"\\\1", value.strip())


def _read(path, limit=MAX_SOURCE):
    if path.is_symlink() or not path.is_file():
        raise BridgeError(f"Expected a regular input file: {path.name}")
    with path.open("rb") as source:
        raw = source.read(limit + 1)
    if len(raw) > limit:
        raise BridgeError(f"Input exceeds local size limit: {path.name}")
    return raw


def _csv(raw, expected, alternate=None):
    result = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    if result.fieldnames != expected and (alternate is None or result.fieldnames != alternate):
        raise BridgeError("CSV headers do not match the Atlas schema")
    rows = list(result)
    if not rows or any(None in row or None in row.values() for row in rows):
        raise BridgeError("CSV empty or missing/extra fields")
    return rows


def _url(value):
    if (not isinstance(value, str) or any(c.isspace() or c in '<>\\`[]()' for c in value)
        or len(value) > 1000 or re.search(r"%(?:0[0-9A-F]|1[0-9A-F]|7F)",value,re.I)):
        raise BridgeError("A reference was not a supported HTTPS source URL")
    x = urlsplit(value)
    host = x.hostname or ""
    if (x.scheme != "https" or not re.fullmatch(r"[a-z0-9.-]+",host) or "." not in host
        or host.endswith((".localhost", ".internal", ".test", ".local", ".invalid"))
        or x.username is not None or x.password is not None or x.port is not None or x.query):
        raise BridgeError("A reference was not a supported HTTPS source URL")
    try:
        ipaddress.ip_address(host)
    except ValueError:
        pass
    else:
        raise BridgeError("IP literal references are not supported")
    return value


def _urls(value):
    return list(dict.fromkeys(_url(x.strip()) for x in value.split(";")))


def _iso(value):
    try:
        if date.fromisoformat(value).isoformat() == value:
            return value
    except (TypeError, ValueError):
        pass
    raise BridgeError("Missing or invalid source-identity date")


def _doc_body(meta, model):
    items = [
        f"## {_text(model['model_or_variant'])}",
        "",
        f"Atlas entry: {meta['entry_id']}",
        f"Source identity checked: {meta['checked_at']}",
        f"Source type: {_text(meta['source_kind'])}",
        "Runtime execution: NOT_ASSERTED",
        SCOPE,
        "",
    ]
    for k in DOC_FIELDS:
        if k != "model_or_variant":
            items.append(f"- {k}: {_text(model[k])}")
    items += ["", "### References for this catalog row", "",
              *(f"- <{url}>" for url in meta["reference_urls"]), ""]
    return "\n".join(items).encode("utf-8")


def export(atlas, output, version):
    """Export only curated source-identity fields; create a new directory only."""
    atlas, output = Path(atlas), Path(output)
    if not _match(LABEL, version):
        raise BridgeError("An explicit version label is required (e.g. v1.0.0)")
    if atlas.is_symlink() or (atlas / "catalog").is_symlink():
        raise BridgeError("Symlinked Atlas roots and catalog directories are not supported")
    sources = {key:_read(atlas/key) for key in (CATALOG, LEDGER)}
    catalog, ledger = _csv(sources[CATALOG], CAT, CAT_EXTENDED), _csv(sources[LEDGER], LED)
    identity = lambda a: (a["domain"],a["model_or_variant"])
    models = {identity(a):a for a in catalog}
    if len(models) != len(catalog) or len(ledger) != len(models) or {identity(a) for a in ledger} != set(models):
        raise BridgeError("Catalog and source ledger do not align one-to-one")
    files, docs = {}, []
    for row in sorted(ledger,key=lambda a:a["entry_id"]):
        entry = row["entry_id"]
        if not _match(ENTRY, entry) or f"{entry}.md" in files:
            raise BridgeError("Invalid or duplicate Atlas entry ID")
        when = _iso(row["checked_at"])
        if row["audit_status"] != f"OFFICIAL_SOURCE_CONTENT_CHECKED_{when}":
            raise BridgeError("Source-check status does not agree with ledger date")
        if row["source_kind"] not in SOURCE_KINDS:
            raise BridgeError("Unrecognized ledger source kind")
        m = models[identity(row)]
        if "entry_id" in m and m["entry_id"] != entry:
            raise BridgeError("Catalog entry ID does not match source ledger")
        refs = _urls(row["reference_urls"])
        if not set(_urls(m["primary_reference"])) <= set(refs):
            raise BridgeError("Catalog primary reference not present in the source ledger")
        meta = {"entry_id":entry,"model_or_variant":m["model_or_variant"],"reference_urls":refs,
                "checked_at":when,"source_kind":row["source_kind"]}
        body = _doc_body(meta,m)
        files[f"{entry}.md"]=body
        docs.append({**meta,"document_sha256":_digest(body)})
    manifest = {"schema":SCHEMA,"version":version,"document_count":len(docs),
                "source_files":{key:_digest(value) for key,value in sources.items()},"documents":docs}
    manifest["release_id"]=_digest(_json(manifest))
    files["manifest.json"]=_json(manifest)
    _write_dir(output, files)
    return manifest


def _write_dir(dest, files):
    if dest.exists() or dest.is_symlink():
        raise BridgeError("Destination already exists; no files will be replaced")
    dest.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(mkdtemp(dir=dest.parent, prefix=".atlas-stage-"))
    try:
        for name, raw in files.items():
            (staging/name).write_bytes(raw)
        staging.rename(dest)
    finally:
        if staging.exists():
            shutil.rmtree(staging)


def _validate_manifest(manifest):
    required = {"schema","version","document_count","source_files","documents","release_id"}
    if not isinstance(manifest,dict) or set(manifest) != required or manifest["schema"] != SCHEMA:
        raise BridgeError("Unknown release manifest schema")
    version, release = manifest["version"], manifest["release_id"]
    sources, docs = manifest["source_files"], manifest["documents"]
    if (not _match(LABEL,version) or not _match(HEX,release)
        or not isinstance(sources,dict) or set(sources) != {CATALOG,LEDGER}
        or any(not _match(HEX,s) for s in sources.values())
        or not isinstance(docs,list) or not docs or len(docs) != manifest["document_count"]
        or _digest(_json({k:v for k,v in manifest.items() if k!="release_id"})) != release):
        raise BridgeError("Invalid release manifest or release digest")
    last = ""
    for row in docs:
        if not isinstance(row,dict) or set(row) != KEYS:
            raise BridgeError("Invalid manifest document fields")
        entry, refs = row["entry_id"], row["reference_urls"]
        if (not _match(ENTRY,entry) or entry <= last or not _match(HEX,row["document_sha256"])
            or not isinstance(row["source_kind"],str) or row["source_kind"] not in SOURCE_KINDS
            or not isinstance(refs,list) or not refs or len(refs) > 100):
            raise BridgeError("Invalid manifest document metadata")
        last = entry
        _text(row["model_or_variant"])
        _iso(row["checked_at"])
        for ref in refs:
            _url(ref)
        if len(set(refs)) != len(refs):
            raise BridgeError("Repeated references in manifest")


def _load_release(directory):
    if directory.is_symlink() or not directory.is_dir():
        raise BridgeError("Expected a regular release bundle directory")
    raw = _read(directory/"manifest.json")
    manifest = json.loads(raw)
    _validate_manifest(manifest)
    files = {"manifest.json":raw}
    for row in manifest["documents"]:
        name = row["entry_id"]+".md"
        body = _read(directory/name)
        if _digest(body) != row["document_sha256"]:
            raise BridgeError(f"Document checksum mismatch: {name}")
        body.decode("utf-8")
        files[name]=body
    if set(files) != {p.name for p in directory.iterdir()}:
        raise BridgeError("Release bundle contains undeclared files")
    return manifest,files


def _namespace(store, name):
    if not _match(LABEL,name):
        raise BridgeError("Invalid local replay namespace")
    store = Path(store)
    ns = store/name.casefold()
    if store.is_symlink() or ns.is_symlink() or (ns/"releases").is_symlink():
        raise BridgeError("Replay store must not use symlinked namespaces or release paths")
    return ns


def publish(bundle, store, namespace):
    """Persist a validated bundle and move this namespace's current pointer locally."""
    manifest, files = _load_release(Path(bundle))
    ns = _namespace(store,namespace)
    releases = ns/"releases"
    releases.mkdir(parents=True,exist_ok=True)
    lock = ns/".publish-lock"
    try:
        lock.mkdir()
    except FileExistsError:
        raise BridgeError("A publication is in progress or requires local lock review") from None
    release_id = manifest["release_id"]
    try:
        for retained in releases.iterdir():
            if not _match(HEX, retained.name):
                continue
            retained_meta, _ = _load_release(retained)
            if retained_meta["release_id"] != retained.name:
                raise BridgeError("Replay history does not match its stored release ID")
            if retained_meta["version"].casefold() == manifest["version"].casefold() and retained.name != release_id:
                raise BridgeError("A version label already names different release contents")
        target = releases/release_id
        if not target.exists():
            _write_dir(target,files)
        else:
            old_manifest,old_files = _load_release(target)
            if old_manifest != manifest or old_files != files:
                raise BridgeError("Stored release does not match the validated inputs")
        temporary_pointer = lock/"current"
        temporary_pointer.write_text(release_id+"\n",encoding="ascii")
        temporary_pointer.replace(ns/"current")
    finally:
        shutil.rmtree(lock)
    return release_id


def _tokens(value):
    return set(re.findall(r"[\u3400-\u9fff]|[^\W_\u3400-\u9fff]+",value.casefold(),flags=re.UNICODE))


def query(store, namespace, terms, release_id=None, limit=10):
    """Return exact release/entry/digest citations using local lexical matching."""
    ns = _namespace(store,namespace)
    if release_id is None:
        release_id = _read(ns/"current",128).decode("ascii").strip()
    if not _match(HEX,release_id):
        raise BridgeError("Invalid release ID")
    if not 1 <= limit <= 50 or len(terms)>300 or not (search_terms:=_tokens(terms)):
        raise BridgeError("Provide 1–300 searchable characters and a limit in 1–50")
    m,files = _load_release(ns/"releases"/release_id)
    if m["release_id"] != release_id:
        raise BridgeError("Replay path does not match manifest release ID")
    results = []
    for row in m["documents"]:
        title = _tokens(row["model_or_variant"])
        body = _tokens(files[row["entry_id"]+".md"].decode("utf-8"))
        if search_terms <= (body | title | _tokens(row["entry_id"])):
            exact = terms.strip().casefold() in row["model_or_variant"].casefold()
            score = int(exact)*100 + len(search_terms & title)*3
            result = {**row,"release_id":release_id,"atlas_version":m["version"],
                      "runtime_execution":"NOT_ASSERTED","citation_path":row["entry_id"]+".md"}
            results.append((-score,row["entry_id"],result))
    return [item[2] for item in sorted(results)[:limit]]


def sdk_plan(bundle, namespace, entries):
    """Generate reviewable SDK inputs; never import an SDK or send a request."""
    manifest,_ = _load_release(Path(bundle))
    if not isinstance(namespace,str) or not re.fullmatch(r"[a-z][a-z0-9-]{0,30}",namespace):
        raise BridgeError("Plan namespace prefix must be 1–31 lowercase letters, digits or hyphens")
    ids = list(entries)
    selected = set(ids)
    docs = {doc["entry_id"]:doc for doc in manifest["documents"]}
    if not selected or len(ids) != len(selected) or not selected <= docs.keys():
        raise BridgeError("Plan requires explicitly selected, distinct entry IDs present in the release")
    release_id = manifest["release_id"]
    # A different namespace per release makes the old citation resolvable after an update.
    qualified = f"{namespace}-{release_id[:16]}"
    return {
        "mode":"PLAN_ONLY_NOT_EXECUTED",
        "version":manifest["version"],
        "release_id":release_id,
        "qualified_namespace":qualified,
        "sdk_source":"https://github.com/Ontos-AI/knowhere-python-sdk",
        "documents":[
            {
                "entry_id":entry,
                "sha256":docs[entry]["document_sha256"],
                "create":{"source_type":"file","file_name":f"{entry}.md","namespace":qualified},
                "upload_file":f"{entry}.md",
            }
            for entry in sorted(selected)
        ],
        "query":{"namespace":qualified,"top_k":5,"query":docs[sorted(selected)[0]]["model_or_variant"]},
        "receipt_fields":["entry_id","job_id","document_id","release_id","namespace","sha256"],
    }


def prepare_native(bundle, store, namespace, entries):
    """Prepare selected verified cards in the shared native store. No activation.

    Per-card transactions; a failure can leave earlier cards prepared. Retry is
    content-addressed and idempotent. Bundle identity is not runtime evidence.
    """
    from .records import prepare_record
    manifest, files = _load_release(Path(bundle))
    selected = list(entries)
    docs = {row['entry_id']: row for row in manifest['documents']}
    if not selected or len(selected) != len(set(selected)) or not set(selected) <= docs.keys():
        raise BridgeError('Select distinct existing entry IDs explicitly')
    result = []
    for entry in sorted(selected):
        row = docs[entry]
        source = f"urn:model-atlas:release:{manifest['release_id']}:{entry}"
        revision = prepare_record(store, namespace, {
            'asset_id':entry, 'title':row['model_or_variant'],
            'text':files[entry+'.md'].decode('utf-8'), 'source':source})
        result.append({'entry_id':entry,'revision':revision,'document_sha256':row['document_sha256']})
    return {'status':'PREPARED_NOT_ACTIVATED','release_id':manifest['release_id'],'documents':result}

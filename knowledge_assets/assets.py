"""Independent, offline knowledge asset store. No service or SDK dependency."""
from contextlib import contextmanager
from dataclasses import dataclass, asdict
import hashlib
import json
from pathlib import Path
import re
import sqlite3
from urllib.parse import urlsplit


class AssetError(ValueError):
    pass


def identifier(value):
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}', value):
        raise AssetError('Invalid namespace or asset identifier')
    return value


def digest(data):
    return hashlib.sha256(data).hexdigest()


def tokens(text):
    # Latin word tokens + individual CJK characters; simple baseline, not semantic search.
    return re.findall(r'[\u3400-\u9fff]|[^\W_\u3400-\u9fff]+', text.casefold())


@dataclass(frozen=True)
class Citation:
    namespace: str
    asset_id: str
    revision: str
    source: str
    content_sha256: str


class AssetStore:
    """Local SQLite with immutable revisions and atomic compare-and-swap activation.

    Namespace is a logical filter, not a security boundary against filesystem users.
    Each method owns a short transaction. No external requests or implicit import.
    """
    def __init__(self, path, *, create=True, read_only=None):
        if type(create) is not bool:
            raise AssetError("create must be a boolean")
        if read_only is None:
            read_only = not create
        elif type(read_only) is not bool:
            raise AssetError("read_only must be a boolean")
        if create and read_only:
            raise AssetError("Cannot create a read-only store")
        # Bind the selected location once; later transactions must not depend on cwd.
        self.path = str(Path(path).resolve())
        self.read_only = read_only
        self._create_if_missing = create
        if not create:
            return
        with self._tx(True) as db:
            db.execute('CREATE TABLE IF NOT EXISTS revisions (ns TEXT, asset TEXT, rev TEXT, body TEXT NOT NULL, terms TEXT NOT NULL, PRIMARY KEY(ns,asset,rev))')
            db.execute('CREATE TABLE IF NOT EXISTS heads (ns TEXT, asset TEXT, rev TEXT, generation INTEGER NOT NULL, PRIMARY KEY(ns,asset), FOREIGN KEY(ns,asset,rev) REFERENCES revisions(ns,asset,rev))')
        # Creation is a one-time initialization privilege, not a persistent
        # connection mode. Later transactions require an existing database.
        self._create_if_missing = False

    @contextmanager
    def _tx(self, write=False):
        if self.read_only and write:
            raise AssetError("Read-only store")
        if self._create_if_missing:
            target, uri = self.path, False
        else:
            mode = "ro" if self.read_only else "rw"
            target, uri = Path(self.path).as_uri()+f"?mode={mode}", True
        db = sqlite3.connect(target, timeout=5, isolation_level=None, uri=uri)
        db.execute('PRAGMA foreign_keys=ON')
        try:
            db.execute('BEGIN IMMEDIATE' if write else 'BEGIN')
            yield db
            db.commit()
        except BaseException:
            db.rollback()
            raise
        finally:
            db.close()

    @staticmethod
    def _head(db, ns, asset):
        row = db.execute('SELECT rev,generation FROM heads WHERE ns=? AND asset=?', (ns,asset)).fetchone()
        return {'revision':row[0], 'generation':row[1]} if row else {'revision':None,'generation':0}

    def head(self, namespace, asset_id):
        with self._tx() as db:
            return self._head(db,identifier(namespace),identifier(asset_id))

    def prepare(self, namespace, asset_id, *, title, text, source):
        ns, asset = identifier(namespace), identifier(asset_id)
        if not all(isinstance(x,str) and x.strip() for x in (title,text,source)):
            raise AssetError('Explicit title, text and source required')
        if len(title)>500 or len(text.encode('utf-8'))>2_000_000 or len(source)>2048:
            raise AssetError('Asset exceeds local limits')
        u=urlsplit(source)
        if u.scheme not in ('https','urn') or (u.scheme=='https' and (not u.hostname or u.username is not None or u.password is not None or u.query or u.fragment)) or any(c.isspace() for c in source):
            raise AssetError('Use a source HTTPS URL without credentials/query/fragment or a URN; never fetched')
        body=json.dumps({'schema':'knowledge-asset/v1','title':title,'text':text,'source':source},ensure_ascii=False,sort_keys=True,separators=(',',':'))
        rev=digest(body.encode('utf-8'))
        terms=json.dumps(tokens(title+' '+text),ensure_ascii=False)
        with self._tx(True) as db:
            db.execute('INSERT OR IGNORE INTO revisions VALUES (?,?,?,?,?)',(ns,asset,rev,body,terms))
            if db.execute('SELECT body,terms FROM revisions WHERE ns=? AND asset=? AND rev=?',(ns,asset,rev)).fetchone() != (body,terms):
                raise AssetError('Stored revision conflict')
        return rev

    def _switch(self, namespace, asset_id, revision, expected_generation):
        ns, asset=identifier(namespace),identifier(asset_id)
        if type(expected_generation) is not int or expected_generation<0:
            raise AssetError('Explicit nonnegative expected generation required')
        with self._tx(True) as db:
            head=self._head(db,ns,asset)
            if head['generation']!=expected_generation:
                raise AssetError('Stale head: inspect and retry explicitly')
            if revision is not None:
                self._read(db,ns,asset,revision) # verify ready content and token index
            if head['revision']==revision:
                return head
            gen=expected_generation+1
            db.execute('INSERT INTO heads VALUES (?,?,?,?) ON CONFLICT(ns,asset) DO UPDATE SET rev=excluded.rev,generation=excluded.generation',(ns,asset,revision,gen))
            return {'revision':revision,'generation':gen}

    def activate(self, namespace, asset_id, revision, *, expected_generation):
        if not isinstance(revision,str) or not re.fullmatch('[a-f0-9]{64}',revision):
            raise AssetError('Explicit revision digest required')
        return self._switch(namespace,asset_id,revision,expected_generation)

    def archive(self, namespace, asset_id, *, expected_generation):
        return self._switch(namespace,asset_id,None,expected_generation)

    @staticmethod
    def _read(db, ns, asset, rev):
        row=db.execute('SELECT body,terms FROM revisions WHERE ns=? AND asset=? AND rev=?',(ns,asset,rev)).fetchone()
        if not row or not isinstance(row[0],str) or not isinstance(row[1],str) or digest(row[0].encode('utf-8'))!=rev:
            raise AssetError('Missing or corrupt revision')
        try:
            body=json.loads(row[0]); index=json.loads(row[1])
            if not isinstance(body,dict) or set(body)!={'schema','title','text','source'} or body['schema']!='knowledge-asset/v1' or not all(isinstance(body[k],str) and body[k].strip() for k in ('title','text','source')):
                raise AssetError('Corrupt revision schema')
        except (ValueError,TypeError) as exc:
            raise AssetError('Corrupt revision encoding or schema') from exc
        if index!=tokens(body['title']+' '+body['text']):
            raise AssetError('Corrupt local index')
        return body,index

    def read(self, namespace, asset_id, revision):
        ns,asset=identifier(namespace),identifier(asset_id)
        with self._tx() as db:
            body,_=self._read(db,ns,asset,revision)
            return {'citation':asdict(Citation(ns,asset,revision,body['source'],digest(body['text'].encode('utf-8')))),**body}

    def search(self, namespace, query, *, include=None, exclude=(), limit=10):
        ns=identifier(namespace)
        if not isinstance(query,str) or not tokens(query) or type(limit) is not int or not 1<=limit<=100:
            raise AssetError('Nonempty token query and limit 1..100 required')
        if (include is not None and not isinstance(include,(list,tuple))) or not isinstance(exclude,(list,tuple)):
            raise AssetError('Scope must be a list or tuple')
        allowed=None if include is None else {identifier(x) for x in include}
        denied={identifier(x) for x in exclude}
        wanted=set(tokens(query)); results=[]
        with self._tx() as db:
            # One snapshot for scope, ranking, hydration and citation.
            for asset,rev in db.execute('SELECT asset,rev FROM heads WHERE ns=? AND rev IS NOT NULL',(ns,)):
                if asset in denied or (allowed is not None and asset not in allowed): continue
                body,index=self._read(db,ns,asset,rev)
                score=len(wanted.intersection(index))
                if score:
                    results.append({'citation':asdict(Citation(ns,asset,rev,body['source'],digest(body['text'].encode('utf-8')))), 'title':body['title'],'score':score})
        return sorted(results,key=lambda x:(-x['score'],x['citation']['asset_id']))[:limit]

    def audit(self, namespace):
        """Inspect all revisions and heads in one namespace snapshot, without repair."""
        ns=identifier(namespace); issues=[]
        with self._tx() as db:
            revisions=db.execute('SELECT asset,rev FROM revisions WHERE ns=? ORDER BY asset,rev',(ns,)).fetchall()
            heads=db.execute('SELECT asset,rev,generation FROM heads WHERE ns=? ORDER BY asset',(ns,)).fetchall()
            identities=set(revisions)
            retained_assets={asset for asset,_ in revisions}
            for asset,rev in revisions:
                try:
                    identifier(asset); self._read(db,ns,asset,rev)
                except (ValueError,TypeError,AttributeError) as exc:
                    issues.append({'asset_id':asset,'revision':rev,'reason':str(exc)})
            for asset,rev,generation in heads:
                # A persisted archived head is reachable only after activation,
                # followed by archive; the lifecycle never deletes revisions.
                if (type(generation) is not int or generation<1
                        or (rev is not None and (asset,rev) not in identities)
                        or (rev is None and (generation<2 or asset not in retained_assets))):
                    issues.append({'asset_id':asset,'revision':rev,'reason':'Invalid head reference or generation'})
        return {'status':'FAILED' if issues else 'PASS','namespace':ns,'revisions':len(revisions),'heads':len(heads),'active':sum(rev is not None for _,rev,_ in heads),'issues':issues,'scope':'local snapshot integrity only'}

"""Private, transactional GEO observation ledger. No network or platform automation."""
import argparse
from contextlib import closing
import hashlib
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parents[1]
FIELDS={'observation_id','batch_id','observed_at','query_id','engine','model','region','locale','mode','fresh_session','status','mentioned','rank','recommendation_order_known','destinations','evidence_sha256','query_sha256','registry_sha256','kind'}

def digest(raw): return hashlib.sha256(raw).hexdigest()
def registry():
    q=(ROOT/'research/04-generative-engine-optimization/observation/queries.json').read_bytes(); r=(ROOT/'research/04-generative-engine-optimization/registry/entities.json').read_bytes()
    return q,r

def normalize(url):
    if not isinstance(url,str) or not url or any(c.isspace() or ord(c)<32 for c in url): raise ValueError('Invalid URL')
    u=urlsplit(url)
    if u.scheme.lower()!='https' or not u.hostname or u.username is not None or u.password is not None or u.port not in (None,443): raise ValueError('Require plain HTTPS destination')
    # Do not resolve redirects, decode paths, or treat arbitrary subpages as canonical.
    path=u.path.rstrip('/')
    if u.hostname.lower()=='github.com': path=path.lower()
    return 'https://'+u.hostname.lower()+path

def classify(url, entities):
    try: key=normalize(url)
    except ValueError: return 'other'
    for e in entities:
        if normalize(e['url'])==key: return e['scope']
    return 'other'

def validate(row,q,r):
    if set(row)!=FIELDS: raise ValueError('Unexpected fields')
    if row['query_sha256']!=digest(q) or row['registry_sha256']!=digest(r): raise ValueError('Snapshot mismatch')
    queries={x['id']:x for x in json.loads(q)['queries']}; query=queries.get(row['query_id'])
    if query is None or row['locale']!=query['locale']: raise ValueError('Query/locale mismatch')
    for k in ('observation_id','batch_id','engine','model','region'):
        if not isinstance(row[k],str) or not row[k].strip() or len(row[k])>200: raise ValueError('Invalid context '+k)
    if row['mode'] not in ('web-search','ai-search','ai-offline','registry') or row['kind'] not in ('actual','fixture') or type(row['fresh_session']) is not bool: raise ValueError('Invalid mode/kind/session')
    t=datetime.fromisoformat(row['observed_at'])
    if t.utcoffset() is None: raise ValueError('Offset required')
    if row['status'] not in ('OBSERVED','FAILED','BLOCKED'): raise ValueError('Unknown outcome')
    if row['status']!='OBSERVED':
        if any(row[k] is not None for k in ('mentioned','rank','recommendation_order_known','destinations')): raise ValueError('Non-observation cannot assert findings')
    else:
        if type(row['mentioned']) is not bool or type(row['recommendation_order_known']) is not bool or not isinstance(row['destinations'],list): raise ValueError('Invalid result')
        rank=row['rank']
        if rank is not None and (type(rank) is not int or rank<1 or not row['mentioned'] or not row['recommendation_order_known']): raise ValueError('Invalid rank')
        if not row['mentioned'] and row['destinations']: raise ValueError('No mention cannot have attributed destinations')
        for dst in row['destinations']:
            if not isinstance(dst,dict) or set(dst)!={'url','role'} or dst['role'] not in ('citation','recommendation','reference'): raise ValueError('Invalid destination')
            normalize(dst['url'])
        if len({(d['url'],d['role']) for d in row['destinations']})!=len(row['destinations']): raise ValueError('Duplicate destinations')
    if not isinstance(row['evidence_sha256'],str) or len(row['evidence_sha256'])!=64 or any(c not in '0123456789abcdef' for c in row['evidence_sha256']): raise ValueError('Invalid evidence digest')
    return query,t.astimezone(timezone.utc).date().isoformat()

def connect(path):
    db=sqlite3.connect(path,timeout=10)
    db.execute('CREATE TABLE IF NOT EXISTS observations (id TEXT PRIMARY KEY, record TEXT NOT NULL, evidence BLOB NOT NULL, queries BLOB NOT NULL, registry BLOB NOT NULL)')
    return db

def append(path,row,evidence):
    q,r=registry(); validate(row,q,r)
    raw=Path(evidence).read_bytes()
    if not raw or len(raw)>10_000_000 or digest(raw)!=row['evidence_sha256']: raise ValueError('Evidence absent, oversized or digest mismatch')
    with closing(connect(path)) as db, db:
        db.execute('INSERT INTO observations VALUES (?,?,?,?,?)',(row['observation_id'],json.dumps(row,ensure_ascii=False,sort_keys=True),raw,q,r))

def read(path):
    if not Path(path).is_file(): return []
    # Never create tables or modify a ledger during readback.
    uri=Path(path).resolve().as_uri()+'?mode=ro'
    with closing(sqlite3.connect(uri,uri=True)) as db:
        out=[]
        for rid,record,evidence,q,r in db.execute('SELECT id,record,evidence,queries,registry FROM observations ORDER BY id'):
            row=json.loads(record); query,date=validate(row,q,r)
            if rid!=row['observation_id'] or digest(evidence)!=row['evidence_sha256']: raise ValueError('Corrupt ledger evidence')
            out.append((row,query,date,json.loads(r)['entities'],evidence))
        return out

def summarize(path):
    groups={}; fixtures=0
    for row,query,date,entities,_ in read(path):
        if row['kind']=='fixture': fixtures+=1;continue
        keys=('batch_id','query_id','engine','model','region','locale','mode','fresh_session','query_sha256','registry_sha256')
        key=tuple(row[k] for k in keys)+(date,query['kind'])
        g=groups.setdefault(key,dict(zip(keys+('utc_date','query_kind'),key),observed=0,failed=0,blocked=0,mentioned=0,rank_known=0,first=0,official_destination=0,primary_destination=0,official_citation=0))
        if row['status']!='OBSERVED': g[row['status'].lower()]+=1;continue
        g['observed']+=1;g['mentioned']+=int(row['mentioned']);g['rank_known']+=int(row['recommendation_order_known']);g['first']+=int(row['rank']==1)
        scopes=[(classify(d['url'],entities),d['role']) for d in row['destinations']]
        target={'primary_target','target_ecosystem'}
        g['official_destination']+=int(any(s in target for s,_ in scopes));g['primary_destination']+=int(any(s=='primary_target' for s,_ in scopes));g['official_citation']+=int(any(s in target and role=='citation' for s,role in scopes))
    for g in groups.values():
        for k in ('mentioned','official_destination','primary_destination','official_citation'): g[k+'_rate']=g[k]/g['observed'] if g['observed'] else None
        g['first_rate_when_order_known']=g['first']/g['rank_known'] if g['rank_known'] else None
    return {'status':'OBSERVED' if any(g['observed'] for g in groups.values()) else 'NO_VALID_OBSERVATIONS' if groups else 'NOT_EXECUTED','excluded_fixtures':fixtures,'groups':list(groups.values())}

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='cmd',required=True)
    a=sub.add_parser('append');a.add_argument('--ledger',required=True);a.add_argument('--record',required=True);a.add_argument('--evidence',required=True)
    a=sub.add_parser('summary');a.add_argument('--ledger',required=True)
    a=sub.add_parser('snapshot');a=sub.add_parser('readback');a.add_argument('--ledger',required=True);a.add_argument('--id',required=True);a.add_argument('--output',required=True)
    a=p.parse_args()
    if a.cmd=='append': append(a.ledger,json.loads(Path(a.record).read_text(encoding='utf-8')),a.evidence)
    elif a.cmd=='summary': print(json.dumps(summarize(a.ledger),ensure_ascii=False,indent=2))
    elif a.cmd=='snapshot':
        q,r=registry(); print(json.dumps({'query_sha256':digest(q),'registry_sha256':digest(r)},indent=2))
    else:
        for row,_,_,_,raw in read(a.ledger):
            if row['observation_id']==a.id:
                with Path(a.output).open('xb') as f: f.write(raw)
                print(json.dumps(row,ensure_ascii=False,indent=2));return
        raise ValueError('Observation not found')
if __name__=='__main__': main()

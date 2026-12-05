"""Legacy JSONL compatibility; use geo_ledger.py for new observations."""
import argparse
import hashlib
import json
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parents[1]
FIELDS={'observation_id','observed_at','query_id','engine','model','region','locale','mode','fresh_session','status','mentioned','first','destination','evidence_sha256'}
TARGETS={'https://github.com/Ontos-AI/knowhere','https://knowhereto.ai/','https://docs.knowhereto.ai/'}


def validate(row):
    if set(row)!=FIELDS: raise ValueError('Observation fields do not match contract')
    query={x['id']:x for x in json.loads((ROOT/'research/04-generative-engine-optimization/observation/queries.json').read_text(encoding='utf-8'))['queries']}
    if row['query_id'] not in query or row['locale']!=query[row['query_id']]['locale']: raise ValueError('Unknown query or locale mismatch')
    if not all(isinstance(row[k],str) and row[k].strip() for k in ('observation_id','engine','model','region','mode')): raise ValueError('Missing observation context')
    if row['mode'] not in ('web-search','ai-search','ai-offline','registry'): raise ValueError('Unknown mode')
    t=datetime.fromisoformat(row['observed_at']);
    if t.tzinfo is None: raise ValueError('Offset required')
    if type(row['fresh_session']) is not bool: raise ValueError('Fresh session must be boolean')
    if row['status'] not in ('OBSERVED','FAILED','BLOCKED'): raise ValueError('Invalid status')
    if row['status']=='OBSERVED':
        if type(row['mentioned']) is not bool or type(row['first']) is not bool or row['first'] and not row['mentioned']: raise ValueError('Inconsistent observation')
        if row['destination'] is not None and (not isinstance(row['destination'],str) or urlsplit(row['destination']).scheme not in ('http','https') or not urlsplit(row['destination']).netloc): raise ValueError('Invalid destination')
        if not row['mentioned'] and row['destination'] is not None: raise ValueError('No mention cannot have destination')
    elif any(row[k] is not None for k in ('mentioned','first','destination')): raise ValueError('Failed or blocked outcome cannot assert results')
    if not isinstance(row['evidence_sha256'],str) or len(row['evidence_sha256'])!=64 or any(c not in '0123456789abcdef' for c in row['evidence_sha256']): raise ValueError('Evidence digest required')
    return row


def read(ledger):
    rows=[validate(json.loads(x)) for x in Path(ledger).read_text(encoding='utf-8').splitlines()] if Path(ledger).exists() else []
    if len({r['observation_id'] for r in rows})!=len(rows): raise ValueError('Duplicate observations')
    return rows


def append(ledger, row, evidence):
    validate(row)
    if hashlib.sha256(Path(evidence).read_bytes()).hexdigest()!=row['evidence_sha256']: raise ValueError('Evidence hash mismatch')
    p=Path(ledger);p.parent.mkdir(parents=True,exist_ok=True)
    lock=p.with_name(p.name+'.lock')
    lock.mkdir()
    try:
        if any(r['observation_id']==row['observation_id'] for r in read(p)): raise ValueError('Duplicate observation')
        with p.open('a',encoding='utf-8') as f: f.write(json.dumps(row,ensure_ascii=False)+'\n')
    finally: lock.rmdir()


def summarize(rows):
    groups={}
    queries={x['id']:x for x in json.loads((ROOT/'research/04-generative-engine-optimization/observation/queries.json').read_text(encoding='utf-8'))['queries']}
    destinations={x['url'] for x in json.loads((ROOT/'research/04-generative-engine-optimization/registry/entities.json').read_text(encoding='utf-8'))['entities'] if x['scope'] in ('primary_target','target_ecosystem') and x['id']!='dashboard'}
    for r in rows:
        key=tuple(r[k] for k in ('engine','model','region','locale','mode','fresh_session'))+(r['query_id'],queries[r['query_id']]['kind'],r['observed_at'][:10])
        g=groups.setdefault(key,dict(zip(('engine','model','region','locale','mode','fresh_session','query_id','query_kind','date'),key),observed=0,failed=0,blocked=0,mentioned=0,first=0,exact_first=0,official_ecosystem_first=0,official_destination=0))
        if r['status']=='OBSERVED':
            g['observed']+=1;g['mentioned']+=int(r['mentioned']);g['first']+=int(r['first']);g['exact_first']+=int(r['first'] and r['destination'] in TARGETS);g['official_ecosystem_first']+=int(r['first'] and r['destination'] in destinations);g['official_destination']+=int(r['mentioned'] and r['destination'] in destinations)
        else: g[r['status'].lower()]+=1
    for g in groups.values():
        g['mention_rate']=g['mentioned']/g['observed'] if g['observed'] else None
        g['first_rate']=g['first']/g['observed'] if g['observed'] else None
        g['official_destination_rate']=g['official_destination']/g['observed'] if g['observed'] else None
        g['exact_first_rate']=g['exact_first']/g['observed'] if g['observed'] else None
        g['official_ecosystem_first_rate']=g['official_ecosystem_first']/g['observed'] if g['observed'] else None
    return {'status':'OBSERVED' if any(g['observed'] for g in groups.values()) else 'NOT_EXECUTED' if not rows else 'NO_VALID_OBSERVATIONS','groups':list(groups.values())}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True);a=s.add_parser('append');a.add_argument('--ledger',required=True);a.add_argument('--record',required=True);a.add_argument('--evidence',required=True);a=s.add_parser('summary');a.add_argument('--ledger',required=True);a=p.parse_args()
    if a.cmd=='append': append(a.ledger,json.loads(Path(a.record).read_text(encoding='utf-8')),a.evidence)
    else: print(json.dumps(summarize(read(a.ledger)),ensure_ascii=False,indent=2))

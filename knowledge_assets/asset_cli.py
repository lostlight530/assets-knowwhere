"""Independent knowledge assets: all commands are offline."""
import argparse
import json
from pathlib import Path
import sqlite3
import sys
from .assets import AssetStore, AssetError


def main():
    if len(sys.argv)>1 and sys.argv[1]=="atlas":
        from .atlas_cli import main as atlas_main
        sys.argv.pop(1)
        return atlas_main()
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--db',required=True); p.add_argument('--namespace',required=True)
    s=p.add_subparsers(dest='action',required=True)
    a=s.add_parser('prepare'); a.add_argument('asset'); a.add_argument('--title',required=True); a.add_argument('--file',required=True); a.add_argument('--source',required=True)
    s.add_parser('audit')
    a=s.add_parser('head'); a.add_argument('asset')
    a=s.add_parser('activate'); a.add_argument('asset'); a.add_argument('revision'); a.add_argument('--expected-generation',type=int,required=True)
    a=s.add_parser('archive'); a.add_argument('asset'); a.add_argument('--expected-generation',type=int,required=True)
    a=s.add_parser('read'); a.add_argument('asset'); a.add_argument('revision')
    a=s.add_parser('search'); a.add_argument('query'); a.add_argument('--include',action='append'); a.add_argument('--exclude',action='append',default=[]); a.add_argument('--empty-scope',action='store_true'); a.add_argument('--limit',type=int,default=10)
    a=p.parse_args(); ns=a.namespace
    try:
        if a.action=='prepare':
            file=Path(a.file)
            if file.is_symlink() or not file.is_file() or file.stat().st_size>2_000_000: raise AssetError('Select a regular UTF-8 text file within size limit')
            text=file.read_text(encoding='utf-8')
        if a.action=='search' and a.empty_scope and a.include: raise AssetError('Choose either --empty-scope or --include')
        if a.action=='audit' and not Path(a.db).is_file(): raise AssetError('Audit requires an existing database')
        read_only = a.action in {'audit', 'head', 'read', 'search'}
        db = AssetStore(a.db, create=a.action == 'prepare', read_only=read_only)
        if a.action=='prepare': result={'revision':db.prepare(ns,a.asset,title=a.title,text=text,source=a.source),'status':'PREPARED_NOT_ACTIVATED'}
        elif a.action=='audit': result=db.audit(ns)
        elif a.action=='head': result=db.head(ns,a.asset)
        elif a.action=='activate': result=db.activate(ns,a.asset,a.revision,expected_generation=a.expected_generation)
        elif a.action=='archive': result=db.archive(ns,a.asset,expected_generation=a.expected_generation)
        elif a.action=='read': result=db.read(ns,a.asset,a.revision)
        else: result={'mode':'LOCAL_LEXICAL','results':db.search(ns,a.query,include=[] if a.empty_scope else a.include,exclude=a.exclude,limit=a.limit)}
    except (ValueError,OSError,sqlite3.Error) as e:
        print(f'assets-knowwhere: {e}',file=sys.stderr);return 2
    print(json.dumps(result,ensure_ascii=True,indent=2));return 1 if a.action=='audit' and result['status']=='FAILED' else 0

if __name__=='__main__': sys.exit(main())

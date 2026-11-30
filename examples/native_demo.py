"""Self-contained offline demo. Only writes to a caller-selected local DB."""
import argparse,json
from knowledge_assets.assets import AssetStore
from knowledge_assets.composition import project
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--db',required=True);a=p.parse_args()
s=AssetStore(a.db);ns='demo';asset='publication'
rev=s.prepare(ns,asset,title='Publication readiness',text='A prepared revision is not searchable until activated. 已准备不代表已发布',source='urn:example:publication')
head=s.head(ns,asset);s.activate(ns,asset,rev,expected_generation=head['generation'])
print(json.dumps({'search':s.search(ns,'publication'),'projection':project(s,ns,asset,rev)},ensure_ascii=False,indent=2))

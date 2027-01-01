"""Generate the character catalogue from standalone data packs (no client build)."""
from pathlib import Path
import hashlib,json,re
root=Path(__file__).parent
rows=[]
for file in sorted(root.glob('*.zaine')):
 raw=file.read_bytes()
 p=json.loads(raw)
 key=p['id']
 assert file.stem==key and key!='zhao' and re.fullmatch('[a-z][a-z0-9_-]{0,47}',key)
 assert 0<len(raw)<=16777216 and type(p['version']) is int and 1<=p['version']<=99999999
 assert p['skins'][0]['images']['idle'] and p['topics']
 rows.append((p.get('sortOrder',1000),f"{key}|{p['version']}|{len(raw)}|{hashlib.sha256(raw).hexdigest()}"))
assert len(rows)<=30
(root/'catalog.json').write_text(json.dumps([v for _,v in sorted(rows)],indent=2)+'\n')

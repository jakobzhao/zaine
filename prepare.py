"""Run with Python 3 after editing the public text files."""
from pathlib import Path
import json, hashlib,re
root=Path(__file__).resolve().parent/'data'
names='daily emotion work travel academic life hover reminders papers'.split()
hashes=[]
papers=set()
refs=set()
def check(ok):
 if not ok:raise ValueError(f'Invalid {path.name}: {row[:35]}')
for i,name in enumerate(names):
 path=root/(name+'.json')
 rows=json.loads(path.read_text(encoding='utf-8'))
 row=''
 check(isinstance(rows,list) and 1<=len(rows)<=128 and len(set(rows))==len(rows))
 if i>=6:check([len(rows)==18,len(rows)==22,6<=len(rows)<=32][i-6])
 for row in rows:
  check(isinstance(row,str) and all(ord(x)>=32 for x in row))
  p=row.split('|')
  limits=[100,2,1] if i<7 else [100] if i==7 else [1,90,240,120,100,1500,1024]
  check(len(p) in ([2,3] if i<7 else [len(limits)]) and all(x.strip() and len(x.encode('utf-16le'))<=2*l for x,l in zip(p,limits)))
  if i<7:
   check(p[1] in list(map(str,range(12))))
   if len(p)==3:refs.add(p[2])
  if i==8:
   check(re.fullmatch('[A-Z]',p[0]) and p[0] not in papers and re.fullmatch(r'10\.[0-9]+/[A-Za-z0-9._/-]+',p[3]) and re.fullmatch(r'https://[^\s]+',p[6]))
   papers.add(p[0])
 raw=(json.dumps(rows,ensure_ascii=False,indent=2)+'\n').encode()
 check(len(raw)<=65536)
 if path.read_bytes()!=raw:path.write_bytes(raw)
 hashes.append(hashlib.sha256(raw).hexdigest())
check(refs.union('CDHMLP')<=papers)
path=root/'manifest.json'
old=json.loads(path.read_bytes()) if path.exists() else ['0']
if hashes!=old[1:]:
 old=[str(int(old[0])+1)]+hashes
 path.write_bytes((json.dumps(old,indent=2)+'\n').encode())
print('Content revision',old[0])

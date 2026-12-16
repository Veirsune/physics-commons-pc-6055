import sys,subprocess,re,json,hashlib,concurrent.futures
from pathlib import Path
dest=Path('/tmp/infl-paper')
dest.mkdir(parents=True,exist_ok=True)
def get(key):
 url=('https://eprints.whiterose.ac.uk/id/eprint/222491/1/PhysRevD.109.123534.pdf' if key=='prd24' else 'https://arxiv.org/pdf/'+key)
 tag=key.replace('/','-');f=dest/(tag+'.pdf')
 try:
  if not f.exists():subprocess.run(['curl','-LfsS','--retry','1','--max-time','35',url,'-o',str(f)],check=True)
  subprocess.run(['pdftotext','-layout',str(f),str(f.with_suffix('.txt'))],check=True,stderr=subprocess.DEVNULL)
  s=f.with_suffix('.txt').read_text()
  print(tag,' '.join(s[:800].split())[:240])
  return [tag,dict(url=url,sha256=hashlib.sha256(f.read_bytes()).hexdigest())]
 except Exception as e:print(tag,str(e)[:120]);return [tag,{}]
p=Path('sources/fulltexts.json')
with concurrent.futures.ThreadPoolExecutor(5) as ex:items=dict(ex.map(get,sys.argv[1:]))
out=json.loads(p.read_text()) if p.exists() else {}
out.update(items)
p.write_text(json.dumps(out,indent=2)+'\n')

"""Read-only retrieval. Never replace a local file with mismatched bytes."""
import subprocess,hashlib,concurrent.futures
from pathlib import Path
base='https://raw.githubusercontent.com/'
bao='CobayaSampler/bao_data/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_'
dov='des-science/DES-SN5YR/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/4_DISTANCES_COVMAT/'
paths={'bao.txt':bao+'mean.txt','bcov.txt':bao+'cov.txt','dov.csv':dov+'DES-Dovekie_HD.csv','dov.npz':dov+'STAT+SYS.npz'}
def fetch(item):
 name,s=item
 file=Path('inputs')/name
 if file.exists():return
 for link in [s,'/'.join(s.split('/')[:2]+['main']+s.split('/')[3:]),'/'.join(s.split('/')[:2]+['master']+s.split('/')[3:])]:
  tmp=file.with_suffix('.part'+file.suffix)
  r=subprocess.run(['curl','--fail','--silent','--show-error','--location','--max-time','90','-o',str(tmp),base+link])
  if not r.returncode:
   sha=hashlib.sha256(tmp.read_bytes()).hexdigest()
   print(link,tmp.stat().st_size,sha,flush=True)
   if Path('inputs.sha256').exists() and sha+'  '+str(file) not in Path('inputs.sha256').read_text().splitlines():continue
   tmp.replace(file)
   return
 raise RuntimeError(name)
if __name__=='__main__':
 Path('inputs').mkdir(exist_ok=True)
 with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(fetch,paths.items()))
 if Path('inputs.sha256').exists():subprocess.run(['sha256sum','-c','inputs.sha256'],check=True)

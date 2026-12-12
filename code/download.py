"""Read selected ranges only. Never execute files in the upstream ZIP."""
from pathlib import Path
import zipfile,subprocess,sys,concurrent.futures,hashlib
root=Path(sys.argv[1] if len(sys.argv)>1 else 'cache')
root.mkdir(exist_ok=True)
url='https://zenodo.org/records/21277319/files/EDE.zip'
ranges=[(393014262,482745938),(633521765,919917882),(990953604,1138591570),(1998580000,1998708600)]
def fetch(pair):
 a,b=pair;name=root/str(a)
 if not name.exists() or name.stat().st_size!=b-a:
  subprocess.run(['curl','--retry','3','--fail','-sSL','--max-time','175','--range',f'{a}-{b-1}',url,'-o',str(name)],check=True)
 assert name.stat().st_size==b-a
 print(a,b,hashlib.sha256(name.read_bytes()).hexdigest(),flush=True)
 return name
if __name__=='__main__':
 chunks=[(a,min(hi,a+40000000)) for lo,hi in ranges for a in range(lo,hi,40000000)]
 with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(fetch,chunks))
 with open(root/'wc.zip','wb') as z:
  for a,b in chunks:
   z.seek(a);z.write((root/str(a)).read_bytes())
 print('Sparse ZIP assembled. CRC is checked for each selected member when read.')

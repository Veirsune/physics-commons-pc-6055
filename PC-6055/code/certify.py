"""Computer-assisted bound. Run from project root, without -O."""
import csv,json
if not __debug__:raise RuntimeError("Assertions must be enabled")
from bound import *
from pathlib import Path
assert __debug__
results=Path('results')
edges=[0,.45,.54,.565,.57,.574,.5748]
d=Dataset()
rows=[]
for n in [2500,5000]:
    for a,b in zip(edges,edges[1:]):
        r=certify(d,a,b,n)
        assert R(r['upper'])<R(str(r['ceiling']))<4
        rows.append(r)
with (results/'bounds.csv').open('w') as file:
    w=csv.DictWriter(file,fieldnames=rows[0])
    w.writeheader();w.writerows(rows)
witness=[]
for ell in [.5765,.577]:
    q=certq(ell,1,.05)
    gain=d.tangent(ell)[0]
    assert gain>4 and q>0
    r=d.res(d.obs(ell,1,.05));pr=d.prec(r)
    gains=[(a-b)*(c+v) for a,b,c,v in zip(d.r0,r,d.rp0,pr)]
    rec=dict(loss=ell,q=str(q),switch_x=.05,gain=str(gain),gain_bao=str(sum(gains[:13])),gain_sn=str(sum(gains[13:])))
    print(rec,flush=True)
    witness.append(rec)
(results/'witness.json').write_text(json.dumps(witness,indent=2)+'\n')
# The objective for each fixed history is affine in the rank-one update coefficient.
# Both endpoints suffice for the entire semi-infinite interval sigma >= .010 mag.
stress=[]
for sd,edges in [(.01,[0,.5765,1,1.25,1.5,1.75,2,2.25,2.5,2.75,3]),('free',[0,1,2,3])]:
    d=Dataset(sd)
    for l,h in zip(edges,edges[1:]):
        rec=certify(d,l,h,2500)
        assert R(rec['upper'])<R(str(rec['ceiling']))<R('3.409')
        stress.append(dict(sigma=sd,**rec))
with (results/'systematic.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=stress[0])
    w.writeheader();w.writerows(stress)

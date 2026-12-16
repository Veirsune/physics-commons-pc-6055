"""Second likelihood evaluation, with independent catalogue parser, quad, DOP853 and GLS."""
import json
import numpy as np
from scipy.linalg import cholesky,solve_triangular
from independent import load,full,rd
from pathlib import Path
from scipy.optimize import brentq
rows=json.load(open('results/witness.json'))
z,hel,y,cov=load('Dov')
bao=np.loadtxt('inputs/bao.txt',dtype='f8,f8,U16')
t=np.r_[bao['f0'],z];l=cholesky(cov,lower=True);m=solve_triangular(l,np.ones(len(z)),lower=True)
b=np.loadtxt('inputs/bcov.txt')
def calc(q):
    H,d,h=full(q,'adaptive',np.expm1(.05),t)
    r=solve_triangular(l,5*np.log10((1+hel)*d[13:])+25-y,lower=True)
    r-=m*((m@r)/(m@m))
    db=np.array([{'DM':a,'DH':v,'DV':np.cbrt(x*a*a*v)}[k[:2]]/rd-o for a,v,(x,o,k) in zip(d,h,bao)])
    return H,np.array([db@np.linalg.solve(b,db),r@r])
baseline=calc(0)[1]
out=[]
for row in rows:
    target=70.87-row['loss']
    q=brentq(lambda x:full(x,'adaptive',np.expm1(.05),np.array([.02,.1]))[0]-target,.01,.09,xtol=3e-15)
    H,new=calc(q)
    gb,gs=baseline-new
    for key,value in [('q',q),('gain_bao',gb),('gain_sn',gs),('gain',gb+gs)]:
        mid,err=map(float,row[key].strip('[]').split(' +/- '))
        assert abs(value-mid)<err,(value,key,mid,err)
    assert gb+gs>4 and abs(H-target)<2.e-10
    out.append(dict(H=H,q=q,bao=gb,sn=gs,G=gb+gs))
Path('results/check.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)

"""Outward enclosures for the fixed DESI + Dovekie experiment, using python-flint."""
from flint import arb as R, arb_series as S, arb_mat, ctx
import numpy as np
from pathlib import Path
from functools import lru_cache
from scipy.optimize import brentq
from scipy.special import roots_legendre
ctx.prec=116
ctx.cap=7
D=Path('inputs')
C=R('2997.92458');H=R('70.87');rd=R('142.51')
M=R('0.150610');Rr=R('0.000036')
L=(H/100)**2-M-Rr
X=R(1091).log()
def offset(loss):return (((H-R(str(loss)))/100)**2-M-Rr).log()-L.log()
def phi(x,p):return (1-(-x*p).exp())/p
def matter(x):return (x*3).exp()*(M+Rr*x.exp())
def J(x,p,s,after):
    if not after:return phi(x,p)
    return phi(s,1)+(-s).exp()*phi(x-s,6)
def box(a,b):return a.lower().union(b.upper())
def range_error(radius):return R(0,radius.abs_upper())
def spacing(n):
    return [R(i)/n for i in range(1,2*n)]+[2+R(i)*4/n for i in range((n*5+3)//4) if 2+R(i)*4/n<X]
def curve(x,p,q,off,s,after):
    v=off+J(x,p,s,after)*(3*q)
    return (matter(x)+v.exp()*L).rsqrt()*C*x.exp()
def integral(a,b,p,q,off,s,after):
    """Degree five + interval enclosure of the sixth Taylor coefficient."""
    d=b-a;h=d/2
    mid=curve(S([(a+b)/2,1]),p,q,off,s,after)
    ball=curve(S([box(a,b),1]),p,q,off,s,after)
    return d*(mid[0]+h*h*(mid[2]/3+h*h*(mid[4]/5+h*h*ball[6]/7)))
def integrals(nodes,p,q,off,s=None):
    if s is not None:
        assert s>0
        # Only exact rational grid nodes may overlap s=1/20.
        assert s.overlaps(R(1)/20) and all(t>s or t<s or t.overlaps(R(1)/20) for t in nodes)
    prev=R(0);total=R(0);out=[];after=False
    for t in nodes:
        if s is not None and not after and t>s:
            total+=integral(prev,s,1,q,off,s,False)
            prev=s;after=True
        total+=integral(prev,t,p,q,off,s,after)
        prev=t;out.append(total)
    return out

def step_q(loss,p,s=None):
    """Floating seed for a certified monotone bracket."""
    nodes,w=roots_legendre(110)
    grid=[0,float(X)] if s is None else [0,float(s),float(X)]
    t=np.concatenate([a+.5*(b-a)*(1+nodes) for a,b in zip(grid,grid[1:])])
    weight=np.concatenate([.5*(b-a)*w for a,b in zip(grid,grid[1:])])*np.exp(t)
    j=-np.expm1(-t*p)/p
    if s is not None:
        z=float(s);j=np.where(t<z,j,1-np.exp(-z)-np.exp(-z)*np.expm1(-6*(t-z))/6)
    bg=float(M)*np.exp(3*t)+float(Rr)*np.exp(4*t)
    def target(q):
        return weight@(1/np.sqrt(bg+float(L)*np.exp(3*q*j+float(offset(loss))))-1/np.sqrt(bg+float(L)))
    return brentq(target,0,.6,xtol=1.e-14)
coarse=spacing(540)+[X]
total0=integrals(coarse,1,R(0),R(0))[-1]

@lru_cache(None)
def certq(loss,p,s0=None):
    if loss==0:return R(0)
    s=R(str(s0)) if s0 else None
    seed=R(str(step_q(loss,p,s)))
    for eps in ('3e-11','3e-10','3e-9'):
        l=seed-R(eps);u=seed+R(eps)
        if integrals(coarse,p,l,offset(loss),s)[-1]>total0 and integrals(coarse,p,u,offset(loss),s)[-1]<total0:
            return box(l,u)
    raise ValueError(('no bracket',loss,p,s0))
def sn_precision():
    f=np.load(D/'dov.npz')['cov'].astype(float)
    P=np.zeros((1820,1820));P[np.triu_indices(1820)]=f;P+=np.triu(P,1).T
    return P

def check_positive(P):
    """A posteriori certificate. BLAS used only for small exact integer dot products."""
    shift=2.**-19
    A=np.linalg.cholesky(P-shift*np.eye(len(P)))
    m=np.rint(np.ldexp(A,42))
    assert abs(m).max()<2**48
    parts=[np.remainder(np.floor_divide(m,2**k),65536) for k in [0,16]]+[np.floor_divide(m,2**32)]
    assert all(abs(t).max()<=65536 for t in parts)
    # Each partial integer dot product has absolute partial sums <= 1820*2^32 < 2^43.
    G=np.zeros_like(A)
    for i,a in enumerate(parts):
        for j,b in enumerate(parts):
            term=np.ldexp(a@b.T,16*(i+j)-84)
            assert abs(term).max()<2048
            G+=term
    # Nine additions of terms < 2048, two subtractions. Error < 1e-10/entry.
    err=abs((P-np.eye(len(P))*shift)-G).max()
    assert err<8e-10 and 1820*9e-10<shift
    print('Dovekie SPD factor residual, maximum entry',err,flush=True)

class Dataset:
    def __init__(self,step=0):
        row=[l.split() for l in (D/'bao.txt').read_text().splitlines() if not l.startswith('#')]
        self.kind=[t[2][1] for t in row];self.B=[R(t[1]) for t in row];self.z=[R(t[0]) for t in row]
        cov=arb_mat([[R(t) for t in line.split()] for line in (D/'bcov.txt').read_text().splitlines()])
        for i in range(13):
            assert arb_mat([[cov[j,k] for k in range(i+1)] for j in range(i+1)]).det()>0
        raw=np.loadtxt(D/'bcov.txt',dtype=str)
        assert (raw==raw.T).all()
        self.inv=cov.inv()
        lines=[l.split() for l in (D/'dov.csv').read_text().splitlines() if l.startswith('SN:')]
        self.z.extend(R(t[3]) for t in lines)
        self.sn=[R(t[5])-25-5*(1+R(t[4])).log()/R(10).log() for t in lines]
        assert len(self.sn)==1820
        self.x=[(1+z).log() for z in self.z]
        from decimal import Decimal
        redshifts=[Decimal(t[0]) for t in row]+[Decimal(t[3]) for t in lines]
        assert len(set(redshifts))==len(set(round(float(t),14) for t in self.x))==len(set(map(str,self.x)))
        assert len(set(zip(redshifts,map(str,self.x))))==len(set(redshifts))
        assert len(set(zip(redshifts,(round(float(t),14) for t in self.x))))==len(set(redshifts))
        xx={round(float(t),14):t for t in self.x}
        # Explicit identity check for repeated redshifts, even after sorting.
        assert all(str(t)==str(xx[round(float(t),14)]) for t in self.x)
        self.nodes=sorted(list(xx.values())+spacing(100)+[X],key=float)
        for x,y in zip(self.nodes,self.nodes[1:]):assert y>x
        P=sn_precision();check_positive(P)
        self.scale=2**96
        self.P=[[int(t) for t in r] for r in np.ldexp(P,96)]
        assert np.equal(np.ldexp(P,96),np.trunc(np.ldexp(P,96))).all()
        assert abs(P).sum(axis=1).max()<2000 and abs(P).max()<256
        self.one=[R(sum(r))/self.scale for r in self.P]
        self.step=step
        if step:
            self.u=[int(z<R('.1')) for z in self.z[13:]]
            assert all(z<R('.1') or z>R('.1') for z in self.z[13:])
            a=[R(sum(v for v,t in zip(row,self.u) if t))/self.scale for row in self.P]
            f=sum(a)/sum(self.one)
            self.pu=[v-c*f for v,c in zip(a,self.one)]
            self.denom=(0 if step=="free" else 1/R(str(step))**2)+sum(x for x,t in zip(self.pu,self.u) if t)
            assert self.denom>0
        self.base=self.obs(0,1)
        self.r0=self.res(self.base)
        self.rp0=self.prec(self.r0)
    @lru_cache(None)
    def obs(self,loss,p,s0=None):
        q=certq(loss,p,s0);off=offset(loss);s=R(str(s0)) if s0 else None
        val=integrals(self.nodes,p,q,off,s)
        tab={str(t):v for t,v in zip(self.nodes,val)}
        d=[tab[str(t)] for t in self.x]
        h=[curve(t,p,q,off,s,s is not None and t>s)*(-t).exp() for t in self.x[:13]]
        return d,h
    def res(self,obs):
        d,h=obs
        bao=[(d[i] if t=='M' else h[i] if t=='H' else (self.z[i]*d[i]**2*h[i]).root(3))/rd-b for i,(b,t) in enumerate(zip(self.B,self.kind))]
        return bao+[5*x.log()/R(10).log()-a for x,a in zip(d[13:],self.sn)]
    def prec(self,r):
        b=list(self.inv*arb_mat([[a] for a in r[:13]]))
        # Product of exact fixed-point integers; enclose input rounding by the row norm.
        y=r[13:];c=[int(float(t)*2**48) for t in y]
        rad=max((v-R(w)/2**48).abs_upper() for v,w in zip(y,c))
        # Exact row norm bound, checked without floating reductions.
        if not hasattr(self,'rowmax'):
            self.rowmax=R(max(sum(map(abs,row)) for row in self.P))/self.scale
        u=[R(sum(a*b for a,b in zip(row,c)))/(self.scale*2**48)+range_error(rad*self.rowmax) for row in self.P]
        avg=sum(v*t for v,t in zip(self.one,y))/sum(self.one)
        ans=[v-w*avg for v,w in zip(u,self.one)]
        if self.step:
            ratio=sum(v*t for v,t in zip(self.pu,y))/self.denom
            ans=[v-t*ratio for v,t in zip(ans,self.pu)]
        return b+ans
    def tangent(self,loss,s0=.05):
        obs=self.obs(loss,1,s0);r=self.res(obs);pr=self.prec(r)
        gain=sum((a-b)*(c+d) for a,b,c,d in zip(self.r0,r,self.rp0,pr))
        g=[-2*u*(v+b) for u,v,b in zip(pr,r,self.B)]
        g.extend(-10*u/R(10).log() for u in pr[13:])
        w=[R(1) if t=='M' else R(0) if t=='H' else R(2)/3 for t in self.kind]
        gd=[t*z/v for t,z,v in zip(g,w+[R(1)]*1820,obs[0])]
        gh=[t*(1-z)/v for t,z,v in zip(g,w,obs[1])]
        intercept=gain+sum(t*(a-b) for grad,d0,d in zip((gd,gh),self.base,obs) for t,a,b in zip(grad,d0,d))
        return gain,intercept,gd,gh,g,obs
if __name__=='__main__':
    d=Dataset()
    for l in [.5,.565,.577]:
        print(l,certq(l,1,.05),d.tangent(l)[0],flush=True)

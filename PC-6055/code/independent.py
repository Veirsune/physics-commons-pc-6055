"""Independent redshift-space integrator and catalogue parser."""
import math
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq

def load(key):
    assert key == 'Dov'
    a=np.genfromtxt('inputs/dov.csv',skip_header=8,names=True,dtype=None,encoding='utf8')
    r=np.load('inputs/dov.npz')['cov']
    P=np.empty((len(a),len(a)))
    j=0
    for i in range(len(a)):
        n=len(a)-i
        P[i,i:]=P[i:,i]=r[j:j+n]
        j+=n
    assert j==len(r)
    k=(a['IDSURVEY']==10) if key=='DESonly' else np.ones(len(a),bool)
    return a['zHD'][k],a['zHEL'][k],a['MU'][k],np.linalg.inv(P)[k][:,k]

ref=70.87
B=.150610
R=.000036
L=(ref/100)**2-B-R
rd=142.51
c=2997.92458
def bg(z):return (1+z)**3*(B+R*(1+z))
def full(q,p,zs,z):
    def rel(t):
        a=1/(1+t)
        if p=='CPL':return a**(1.74*q)*np.exp(4.74*q*(1-a))
        if p=='adaptive':
            b=1/(1+zs)
            j=(1-a) if t<zs else 1-b+b*(1-(a/b)**6)/6
        else:
            m=float(p);j=(1-a**m)/m
        return np.exp(3*q*j)
    def root(lam):
        return quad(lambda t:1/math.sqrt(bg(t)+lam*rel(t))-1/math.sqrt(bg(t)+L),0,1090,
                    points=[zs,.7,3.,15.,100.],epsabs=3.e-15,epsrel=5.e-12,limit=120)[0]
    lam=brentq(root,0.01,.75,xtol=1.e-14)
    def dh(t):return c/math.sqrt(bg(t)+lam*rel(t))
    y=0.;d=np.zeros_like(z)
    for low,high in [(0,zs),(zs,max(z))]:
        o=solve_ivp(lambda t,_:[dh(t)],(low,high),[y],method='DOP853',rtol=5.e-13,atol=1.e-12,dense_output=True)
        assert o.success
        k=(z>low)&(z<=high)
        d[k]=o.sol(z[k])[0];y=o.y[0,-1]
    return 100*math.sqrt(B+R+lam),d,np.array([dh(t) for t in z])


"""Rotating-wave limit and energy-scaled resonant family."""
import numpy as np
from scipy.integrate import simpson
from model import compute,ns,ell,eps,amp,phi,zeta
from run import write

def reduced(s,steps):
    # Backward propagation from t=2. No fast carrier, no Hankel projection.
    a=np.ones_like(s,dtype=complex);b=np.zeros_like(a)
    h=-1/steps
    def slope(t,a,b):
        q=.5*amp*np.sin(np.pi*t)**2*np.exp(1j*(2*s*t-phi))
        return q.conj()*b,q*a
    for i in range(steps):
        t=2+i*h
        p,k=slope(t,a,b)
        r,m=slope(t+.5*h,a+.5*h*p,b+.5*h*k)
        u,j=slope(t+.5*h,a+.5*h*r,b+.5*h*m)
        v,o=slope(t+h,a+h*u,b+h*j)
        a+=h/6*(p+2*r+2*u+v)
        b+=h/6*(k+2*m+2*j+o)
    return abs(a+zeta*b)**2,abs(b)**2,abs(a)**2-abs(b)**2-1

def area():
    stats=[]
    for width,steps in [(24,768),(48,768),(48,1536),(96,3072)]:
        s=np.linspace(-width,width,width*32+1)
        T,B,f=reduced(s,steps)
        stats.append([width,steps,2*simpson(B,x=s),simpson(T-1,x=s),
                      simpson(np.log1p(B),x=s),max(abs(f))])
    write('limit','smax steps twice_int_n int_shift int_log1pn max_flux_defect',stats)
    print('limit',stats[-1],flush=True)
    s=np.linspace(-7,7,701)
    T,B,_=reduced(s,1024)
    write('limit_profile','s T occupation',zip(s,T,B))

def scaled():
    # One-log interval ending at p=Lambda. Choose a STRICT limiting cost below 0.10.
    W=1.; target=.08;cut=1.
    C=2*np.pi**2*eps**2*ell**2*target*np.exp((2-eps)*W)/cut**2
    a0=2*np.sqrt(C/(np.pi*3/8))
    rows=[]
    for n in ns+[652,1304,2608]:
        N=np.pi*n
        A=a0/np.sqrt(N)
        # Simpson grid resolves |delta lambda| < 0.09, including at largest N.
        m=max(64,2*int(np.ceil(N*eps*W/.32)))
        v=np.linspace(-W/2,W/2,2*m+1)
        T,B,fl=compute(N*np.exp(eps*v),n,A,32)
        factor=cut**2*(N*np.exp(eps*W/2)/ell)**2/(2*np.pi**2*eps)
        cost=factor*np.exp(4*(v-W/2))*B
        integral=simpson(cost,x=v)
        rows.append([n,N,A,T[m],np.sqrt(N)*(T[m]-1),.5*a0,integral,target,
                     abs(integral-simpson(cost[::2],x=v[::2])),max(abs(fl))])
        print('scaled',n,rows[-1][4:9],flush=True)
    write('scaled','n N A T scaled_shift limit_shift cost limit_cost quad_change max_flux_defect',rows)
if __name__=='__main__':
    area();scaled()

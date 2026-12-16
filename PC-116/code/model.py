"""Dimensionless single-field power-law model. N = n*pi. A signed amplitude."""
from pathlib import Path
import ctypes as ct
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.special import hankel1e
eps=0.01
ell=1/(1-eps)
g=ell*(ell+1)
amp=0.20
phi=np.pi*(1-ell)
zeta=np.exp(-1j*np.pi*ell)
ns=[10,20,40,80,160,326]
lib=ct.CDLL(str(Path(__file__).resolve().parents[1]/'build/solver.so'))
lib.solve.argtypes=[ct.c_int,ct.c_int]+[np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')]*5
lib.solve.restype=None

def profile(t,n,A):
    u=t-1.
    freq=2*np.pi*n
    q=A*np.sin(np.pi*u)**2*np.cos(freq*u+phi)
    def primitive(m):
        return (np.sin(m*u+phi)-np.sin(phi))/m
    logc=A*(primitive(freq)-.5*(primitive(freq+2*np.pi)+primitive(freq-2*np.pi)))
    return q,np.exp(logc)

def basis(y):
    """Plane coordinates for h, locally stripped of exp(i*y) and with dy derivative."""
    nu=ell+.5
    coef=np.exp(1j*np.pi*(ell+1)/2)*np.sqrt(np.pi*y/2)
    h=coef*hankel1e(nu,y)
    hp=(ell+1)*h/y-coef*hankel1e(nu+1,y)
    return .5*(h-1j*hp),.5*(h+1j*hp)*np.exp(2j*y)

def compute(lam,n,A,mult=64,pump=True):
    lam=np.ascontiguousarray(np.atleast_1d(lam),dtype=float)
    steps=mult*n
    t=np.linspace(1.,2.,2*steps+1)
    q,c=profile(t,n,A)
    x=1+cumulative_simpson(1/c,dx=1/(2*steps),initial=0)
    u=g/(2*c*c*x*x) if pump else np.zeros_like(x)
    if pump:
        a,b=basis(lam)
        ar,br=basis(lam*x[-1])
    else:
        a=ar=np.ones_like(lam,dtype=complex)
        b=br=np.zeros_like(a)
    br=br*np.exp(2j*lam*(2-x[-1]))
    # Common phase of the right Hankel column set to cancel exp(i*lam*(xR-2)).
    initial=np.ascontiguousarray(np.column_stack((a,b)))
    result=np.empty_like(initial)
    lib.solve(len(lam),steps,q,u,lam,initial.view(float),result.view(float))
    f,h=result.T
    alpha=np.conj(ar)*f-np.conj(br)*h
    beta=-br*f+ar*h
    alpha,beta=np.conj(alpha),-beta
    flux=abs(alpha)**2-abs(beta)**2
    return abs(alpha+zeta*beta)**2/flux,abs(beta)**2/flux,flux-1

def diagnostics(n,A):
    t=np.linspace(1,2,1024*n+1)
    q,c=profile(t,n,A)
    x=1+cumulative_simpson(1/c,x=t,initial=0)
    k=n*np.pi
    W2=k*k*c*c-g/x**2
    wkb=abs(k*k*2*c**3*q+g/x**3)/W2**1.5
    group=c+2*x*c*c*q/ell
    return [x[-1],max(abs(c-1)),max(wkb),min(group),max(group)]

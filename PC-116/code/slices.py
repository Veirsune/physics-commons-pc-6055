"""A moving common slice. Unit-normalized wavenumber k0 crosses p=Lambda at Y=N.
Use exact modes for each lambda and integrate between the two physical edges.
This finite scan supplies examples, not a global numerical upper bound.
"""
from time import monotonic
import numpy as np
from scipy.integrate import simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
from model import compute,ell,eps,amp
from run import write

p=4/eps-1
kap=10.0
D=2*np.pi**2*eps**2*ell**2
target=.08
new=2*np.sqrt(D*target/(np.pi*3/8))
old=new*np.exp((2-eps)/2)
def scan(n,name,a0,xi=1.0):
    N=n*np.pi
    A=amp if name=='fixed' else a0/np.sqrt(N)
    # Y = ell Lambda/H and lambda_lo = Y (kap*ell/Y)^eps.
    def lo(z):
        Y=N+z
        return Y*(kap*ell/Y)**eps-N
    first=int(np.floor(lo(-4)))
    # Uniform lambda spacing 1/8, one extra cell for interpolation near the ends.
    s=np.arange(8*(first-1),8*13+1,dtype=float)/8
    T,B,flux=compute(N+s,n,A,32)
    def costs(step):
        ss=s[::step]
        inte=CubicSpline(ss,np.exp(p*np.log1p(ss/N))*B[::step],extrapolate=False).antiderivative()
        return lambda z:(xi**2*N/D)*np.exp((1-p)*np.log1p(z/N))*(inte(z)-inte(lo(z)))
    cost=costs(1)
    zgrid=np.linspace(-4.,12.,513)
    grid=cost(zgrid)
    assert np.all(np.isfinite(grid)) and np.min(grid)>0
    j=int(grid.argmax())
    assert 0<j<len(zgrid)-1
    z=minimize_scalar(lambda v:-cost(v),bounds=(zgrid[j-1],zgrid[j+1]),method='bounded',options={'xatol':1e-9}).x
    # Check the peak on an independent log-p mesh, fresh mode integration and finer RK4.
    Y=N+z
    m=max(256,2*int(np.ceil(4*(z-lo(z)))))
    u=np.linspace(-np.log(Y/(kap*ell)),0.,m+1)
    # Re-evaluate the last 1.5 e-folds. Use spline only for the earlier tail.
    e=np.linspace(-1.5,0.,max(256,2*int(np.ceil(10*eps*Y)))+1)
    lam=Y*np.exp(eps*e)
    _,B2,_=compute(lam,n,A,48)
    factor=(xi*Y/ell)**2/(2*np.pi**2*eps)
    c2=factor*simpson(B2*np.exp(4*e),x=e)
    beta=CubicSpline(s,B,extrapolate=False)
    ct=factor*simpson(beta(Y*np.exp(eps*u)-N)*np.exp(4*u),x=u)
    # Hold the logarithmic width at 1. Only the upper momentum slice changes.
    u1=np.linspace(-1,0,m+1)
    moving_unit=factor*simpson(beta(Y*np.exp(eps*u1)-N)*np.exp(4*u1),x=u1)
    imid=np.argmin(abs(s))
    return ([n,N,name,A,xi,kap,T[imid],z,np.log1p(z/N)/eps,cost(z),cost(0.0),
            float(abs(cost(z)-costs(2)(z))),ct,c2,max(abs(flux)),moving_unit],grid)
if __name__=='__main__':
    rows=[];start=monotonic()
    for n in (80,160,326,652,1304,2608):
        for name,a,xi in [('single',old,1.),('moving',new,1.)]+([('fixed',0.,.04439747867331899)] if n==326 else []):
            row,grid=scan(n,name,a,xi)
            rows.append(row)
            print(n,name,'Y-N %.5f  B %.9g  centered %.9g  delta %.3g  log %.9g  last1.5 %.9g'%tuple(row[i] for i in [7,9,10,11,12,13]),round(monotonic()-start,1),flush=True)
            write('slices','n N family A xi kappa center_T offset efolds scan_max cost_at_crossing coarse_delta log_mesh last_1p5 max_flux_defect rolling_unit',rows)
            if n==326 and name=='single':saved=grid
            if n==326 and name=='moving':write('timeline','Y_minus_N single moving',zip(np.linspace(-4.,12.,513),saved,grid))

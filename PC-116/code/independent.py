"""Independent direct mode integration. Does not read the interaction solver or its mesh."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import hankel1,h1vp
import csv
l=1/.99
def modes(y):
    c=np.exp(1j*np.pi*(l+1)/2)*np.sqrt(y*np.pi/2)
    h=c*hankel1(l+.5,y)
    d=.5*h/y+c*h1vp(l+.5,y)
    return np.array([[h,h.conjugate()],[d,d.conjugate()]])
def direct(n,A,s):
    k=n*np.pi+s
    # Integrate ln c independently. Initial state in the UV is the positive mode.
    # First locate the physical end of the optical interval by a separate solve.
    def geom(t,p):
        return [np.exp(-p[1]),2*A*np.sin(np.pi*t)**2*np.cos(2*np.pi*n*t+np.pi*(1-l))]
    P=solve_ivp(geom,[1,2],[1.,0.],method='DOP853',rtol=2e-13,atol=3e-15,max_step=1/(10*n))
    assert P.success
    xR=P.y[0,-1]
    def raw(x,p):
        t,u,v,w=p
        c=np.exp(u)
        du=2*c*A*np.sin(np.pi*t)**2*np.cos(2*np.pi*n*t+np.pi*(1-l))
        return [c,du,k*w,(-k*c*c+l*(l+1)/(x*x*k))*v]
    y=solve_ivp(raw,[xR,1],np.r_[2.,0.,modes(k*xR)[:,0]],method='DOP853',
                rtol=3e-13,atol=1e-14,max_step=1/(10*n))
    assert y.success
    t,u,v,w=y.y[:,-1]
    a,b=np.linalg.solve(modes(k),[v,w])
    return [abs(a+np.exp(-1j*l*np.pi)*b)**2,abs(b)**2,abs(a)**2-abs(b)**2-1,
            abs(t-1)+abs(u),y.nfev]
if __name__=='__main__':
    with open('results/direct.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('n A s T occupation flux_defect geometry_defect nfev'.split())
        for n,A,s in [(10,0.,0.),(10,.2,0.),(10,-.2,1.15),(40,.2,-2.5),
                      (40,-.2,0.),(40,.2,5.3),(160,.2,.6),(326,.2,0.),(326,-.2,-.8)]:
            res=direct(n,A,s);print(n,A,s,res,flush=True)
            w.writerow([n,A,s]+res)

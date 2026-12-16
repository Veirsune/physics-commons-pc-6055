"""Numerical experiments. Executed from the package root."""
import csv, math, time
import numpy as np
from scipy.integrate import simpson
from model import eps,ell,ns,amp,compute,diagnostics
def write(tag,header,rows):
    with open('results/'+tag+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split());w.writerows(rows)
def centered(n,A):
    N=n*np.pi
    T,b,fl=compute(N,n,A,128)
    return [n,A,N,T[0],np.exp(A/2),b[0],fl[0]]+diagnostics(n,A)
def scan(n,A):
    # Both frequency density and propagation step are checked.
    N=n*np.pi
    m=max(16*10,4*n)
    s=np.linspace(-.25*N,.25*N,2*m+1)
    t,B,f=compute(N+s,n,A,64)
    t0,b0,f0=compute(N+s,n,A,32)
    # Difference of two integrations at identical lambda nodes.
    area=simpson(t-1,x=s)
    return [n,A,.5*N,area,area/(.5*N),2*simpson(B,x=s),
            abs(area-simpson(t[::2]-1,x=s[::2])),abs(area-simpson(t0-1,x=s)),
            max(abs(t-t0)),max(abs(f))]
def logs(n,A):
    N=n*np.pi
    u=np.linspace(-.5,.5,2049)
    T,b,flux=compute(N*np.exp(eps*u),n,A,64)
    out=[]
    for j in [32,128,256,512,1024]:
        J=slice(1024-j,1025+j)
        v=u[J]; D=2*v[-1]
        R=simpson(T[J],x=v)/D
        H=ell/(N*np.exp(eps*D/2)) # H at the common slice in units Lambda
        occ=simpson(np.exp(4*(v-v[-1]))*b[J],x=v)/(2*np.pi**2)
        lb=D*np.exp(-4*D)*(R-1)**2/(8*np.pi**2*R)
        C=occ/(eps*H**2)
        out.append([n,A,D,N*2*np.sinh(eps*D/2),R,occ,lb,C,np.sqrt(.1/C),
                    abs(R-simpson(T[J][::2],x=v[::2])/D)])
    return out
if __name__=='__main__':
    start=time.monotonic()
    cases=[(n,A) for n in ns for A in (amp,-amp)]
    write('centers','n A N T asymptote occupation flux_defect xR max_dc max_wkb min_group max_group',[centered(*x) for x in cases])
    write('logbins','n A width_logk width_lambda mean_T rho_over_Lambda4 Jensen_floor cost_if_Lambda_Mpl cutoff_for_cost_0p1 quad_change',[r for x in cases for r in logs(*x)])
    print('log bins',time.monotonic()-start,flush=True)
    s=np.linspace(-7.,7.,701)
    series=[s]
    for A in (amp,-amp):
        t,b,_=compute(ns[-1]*np.pi+s,ns[-1],A,64)
        series.extend([t,b])
    write('spectrum','s Tplus B2plus Tminus B2minus',zip(*series))
    rows=[]
    for x in cases:
        row=scan(*x);rows.append(row)
        print('area',row[:6],time.monotonic()-start,flush=True)
    write('wide','n A D area shift twice_int_n area_quad_change area_step_change max_T_step_change max_flux_defect',rows)

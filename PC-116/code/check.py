"""Local falsification tests. The Commons has no automated checker for PC-116."""
import numpy as np
import json
from model import ns,compute,amp,ell,g,eps
def table(name):
    x=np.genfromtxt('results/'+name+'.csv',names=True,delimiter=',')
    if not np.isfinite(x.view(float)).all(): raise ValueError(name)
    return x
checks={}
def small(name,v,tol):
    checks[name]={'value':float(v),'threshold':tol,'passed':bool(abs(v)<tol)}
def run():
    r=table('direct')
    err=[];db=[]
    for row in r:
        n=int(row['n']); A=row['A']; s=row['s']
        T,B,f=compute(n*np.pi+s,n,A,128)
        err.append(abs(T[0]-row['T']))
        db.append(abs(B[0]-row['occupation']))
    small('raw_vs_transfer_T',max(err),1e-9)
    small('raw_vs_transfer_occupation',max(db),2e-10)
    small('direct_flux',max(abs(r['flux_defect'])),1e-9)
    small('direct_coordinates',max(abs(r['geometry_defect'])),1e-9)
    t,b,f=compute(np.geomspace(10,2000,70),326,0,64)
    small('no_dispersion_T',max(abs(t-1)),1e-8)
    small('no_dispersion_n',max(abs(b)),1e-16)
    c=table('centers');w=table('wide');v=table('logbins');L=table('limit')
    small('center_at_largest_N',max(abs(c['T'][-2:]-c['asymptote'][-2:])),5e-8)
    small('step_change_T',max(w['max_T_step_change']),2e-8)
    small('wide_flux_before_normalization',max(w['max_flux_defect']),1e-9)
    small('wide_area_step',max(w['area_step_change']),1e-8)
    small('wide_area_quadrature',max(w['area_quad_change']),1e-6)
    small('log_bin_quadrature',max(v['quad_change']),1e-8)
    small('Jensen_violations',np.sum(v['rho_over_Lambda4']<v['Jensen_floor']),.5)
    small('area_vs_envelope',max(abs(w['area'][-2:]-L['twice_int_n'][-1])),3e-7)
    small('area_detuning_truncation',abs(L['twice_int_n'][-1]-L['twice_int_n'][-2]),2e-9)
    small('interference_truncation',abs(L['twice_int_n'][-1]-L['int_shift'][-1]),2e-6)
    small('reduced_trace_identity',abs(L['int_log1pn'][-1]-3*np.pi*amp**2/32),1e-9)
    s=table('spectrum');z=table('limit_profile')
    small('spectrum_vs_envelope',max(abs(s['Tplus']-z['T'])),.001)
    p=table('scaled')
    small('scaled_coefficient',abs(p['scaled_shift'][-1]-p['limit_shift'][-1]),1e-5)
    small('scaled_cost',abs(p['cost'][-1]-.08),.001)
    small('scaled_quadrature',max(p['quad_change']),1e-7)
    # A fixed function c (fixed n), with lambda sent far beyond resonance.
    lam=10*np.pi*np.array([1.,2.,4.,8.,16.,32.,64.])
    T,B,F=compute(lam,10,.2,4096)
    np.savetxt('results/fixed.csv',np.c_[lam,T,B,F],delimiter=',',header='lambda,T,occupation,flux_defect',comments='')
    small('fixed_profile_far_off_resonance',abs(T[-1]-1),1e-8)
    with open('results/checks.json','w') as out: json.dump(checks,out,indent=2)
    for k,t in checks.items():print(k,'PASS' if t['passed'] else 'FAIL',t['value'])
    if not all(r['passed'] for r in checks.values()):raise SystemExit(1)
if __name__=='__main__':run()

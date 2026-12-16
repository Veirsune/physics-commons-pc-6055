"""WC published posterior samples. All weights include MontePython multiplicities."""
from pathlib import Path
import csv,numpy as np
from scipy.optimize import brentq
from scipy.special import expit
root=Path('sources/chains')
def save(name,rows):
    with open('results/'+name+'.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
        w.writeheader();w.writerows(rows)
def read(tag):
    d=dict(np.load(root/(tag+'.npz')))
    assert (d['weight']%1==0).all() and (d['m_ncdm']>=0).all()
    assert np.all(np.diff(d['id'])>=0) and np.array_equal(np.unique(d['id']),np.arange(8))
    return d
def periods(d,burn=.25):
    # split each chain at the exact integer step, allowing a repeated state to straddle it
    ans=[]
    for j in range(8):
        sl=slice(*np.searchsorted(d['id'],[j,j+1]))
        t=np.cumsum(d['weight'][sl]);n=int(t[-1]*(1-burn))//2
        for k in [2,1]:
            h=np.clip(t-(t[-1]-k*n),0,n)
            ans.append((sl,np.diff(h,prepend=0)))
    return ans
def weights(d,burn=.25):
    w=np.zeros_like(d['weight'])
    for sl,h in periods(d,burn):w[sl]+=h
    return w
def average(x,w):return np.dot(x,w)/w.sum()
def stats(x,w):
    a=average(x,w);s=np.sqrt(average((x-a)**2,w))
    return a,s
def quant(x,w):
    i=np.argsort(x);c=np.cumsum(w[i])
    return x[i[np.searchsorted(c,c[-1]*np.array([.16,.5,.84]))]]
def rhat(x,pp):
    # classical split Rhat. Equalize to length of shortest split, truncating each at its end.
    n=min(w.sum() for sl,w in pp)
    means=[];vars=[]
    for sl,w in pp:
        y=x[sl];v=np.diff(np.minimum(np.cumsum(w),n),prepend=0)
        m=average(y,v);means.append(m);vars.append(v@((y-m)**2)/(n-1))
    return np.sqrt(1-1/n+np.var(means,ddof=1)/np.mean(vars))
def describe(d,w):
    a,s=stats(d['H0'],w)
    t=d['id'].astype(int);counts=np.bincount(t,weights=w)
    means=np.bincount(t,weights=w*d['H0'])/counts
    out=dict(H=a,sd=s,chain_se=means.std(ddof=1)/np.sqrt(8),chain_max=counts.max()/counts.sum(),
             kish=w.sum()**2/(w@w),maxweight=w.max()/w.sum(),Om=average(d['Omega_m'],w),
             f=average(d['fraction_axion_ac'],w),rd=average(d['rs_d'],w))
    if 'w0_fld' in d:
        u,v=d['w0_fld'],d['wa_fld']
        out.update(w0=average(u,w),wa=average(v,w),nonphantom=average(((u>=-1)&(u+v>=-1)).astype(float),w))
    return out
def bridge(p,m,burn,tag):
    # Estimate Z=E_P[K] using overlap with the chains fit with M_B. Work with M only.
    # Only the multiplicative constant of the external Gaussian is dropped.
    def parts(d):
        w=weights(d,burn);k=w>0
        return d['id'][k].astype(int),w[k],-.5*((d['M'][k]+19.253)/.027)**2
    i,w,x=parts(p);j,v,y=parts(m)
    def eq(r):
        return average(expit(x-r),w)-average(expit(r-y),v)
    r=brentq(eq,-60.,0.,xtol=1e-12)
    a=expit(x-r);b=expit(r-y)
    slope=average(a*(1-a),w)+average(b*(1-b),v)
    def chainerr(t,k,h):
        z=np.bincount(t,weights=k*(h-average(h,k)))/k.sum()
        return np.sqrt(8/7*(z@z))
    err=np.hypot(chainerr(i,w,a),chainerr(j,v,b))/slope
    z=w*np.exp(x)
    return dict(tag=tag,burn=burn,logZ=r,logZ_se=err,overlap=average(a,w),forward=np.log(z.sum()/w.sum()),
                forward_kish=z.sum()**2/(z@z),forward_max=z.max()/z.sum(),forward_H=average(p['H0'][weights(p,burn)>0],z),
                joint_H=average(m['H0'],weights(m,burn)),minus2logZ=-2*r)
if __name__=='__main__':
    rows=[];scores=[];diag=[]
    for tag in ['P_L','P_W','M_L','M_W']:
        d=read(tag)
        for burn in [.25,.1,.5]:
            w=weights(d,burn);pp=periods(d,burn)
            rec=dict(tag=tag,burn=burn,**describe(d,w))
            rec.update(zip(['q16','median','q84'],quant(d['H0'],w)))
            if tag[0] in 'PM':
                a,s=stats(d['M'],w);rec.update(M=a,sdM=s,deltaM=a+19.253,pull=(a+19.253)/np.hypot(s,.027))
            if burn==.25:
                diag.append(dict(tag=tag,neg_derived=average((d['m_ncdm_tot']<0).astype(float),w),**{k:rhat(x,pp) for k,x in d.items() if k not in ['weight','id','m_ncdm_tot']}))
                print(tag,*(round(float(t),5) for t in (rec['H'],rec['sd'],rec.get('pull',0),diag[-1]['H0'],rec.get('nonphantom',0))),flush=True)
            rows.append(rec)
    for tag in ['L','W']:
        p=read('P_'+tag);m=read('M_'+tag)
        for burn in [.25,.1,.5]:
            scores.append(bridge(p,m,burn,tag))
            if burn==.25:print({k:round(float(v),6) for k,v in scores[-1].items() if k!='tag'})
    save('posteriors',rows);save('calibration',scores);save('diagnostics',diag)

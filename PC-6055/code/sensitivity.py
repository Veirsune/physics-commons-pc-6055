"""Vary only the held-out likelihood. Mixture bridge, forward check, and two chain folds."""
from chains import *
def ratios(p,m,tag,fold):
    # Renormalize p and m separately so the mixture fractions are exactly 1/2.
    for d in (p,m):
        w=weights(d);d['u']=w*((d['id']%2==fold) if fold>=0 else 1)
        d['u']/=d['u'].sum()
    mu=-19.253
    def k(d):return np.exp(-.5*((d['M']-mu)/.027)**2)
    a=k(p);b=k(m)
    Z=np.exp(brentq(lambda r:p['u']@(a/(a+np.exp(r)))-m['u']@(np.exp(r)/(b+np.exp(r))),-60.,0.))
    u=p['u']/(1+a/Z);v=m['u']/(1+b/Z)
    assert abs(u.sum()+v.sum()-1)<1.e-9 and abs((u@a+v@b)/Z-1)<1.e-9
    for shift in [0,-.02,.02]:
        for sd in [.02,.027,.04,.06]:
            x=np.exp(-.5*((p['M']-mu-shift)/sd)**2)
            y=np.exp(-.5*((m['M']-mu-shift)/sd)**2)
            z=u@x+v@y
            yield dict(fold=fold,offset=shift,sigma=sd,tag=tag,Z=z,forward=p['u']@x,H=((u*x)@p['H0']+(v*y)@m['H0'])/z)
rows=[]
for tag in 'LW':
    p,m=read('P_'+tag),read('M_'+tag)
    for fold in [-1,0,1]:rows.extend(ratios(p,m,tag,fold))
save('sensitivity',rows)
rs=[]
for a,b in zip(rows[:36],rows[36:]):
    assert a['offset']==b['offset'] and a['fold']==b['fold'] and a['sigma']==b['sigma']
    rs.append(dict(fold=a['fold'],shift=a['offset'],sigma=a['sigma'],ratio=b['Z']/a['Z'],forward_ratio=b['forward']/a['forward'],delta_H=b['H']-a['H']))
    if a['fold']==-1 or a['sigma']==.027 and a['offset']==0:print(*[round(float(t),5) for t in rs[-1].values()])
save('ratios',rs)

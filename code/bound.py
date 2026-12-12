"""Global exclusion by a supporting plane and a scalar dual. See README.md."""
from validated import *
from tangent import support
import csv,sys,time
ONE=R(1);ZERO=R(0)

def mesh(d,n):
    points={str(t):t for t in d.x}
    cells=sorted(list(points.values())+spacing(n)+[X],key=float)
    # Near-coincident cells are allowed only when strictly ordered by Arb.
    for x,y in zip(cells,cells[1:]):assert y>x,(x,y)
    return [ZERO]+cells
def prefixes(nodes):
    # Rigorous integral bounds for k=exp(x) A^(-3/2) and k phi_p.
    cum=[[ZERO],[ZERO],[ZERO]]
    for a,b in zip(nodes,nodes[1:]):
        t=box(a,b)
        k=t.exp()/(matter(t)+L).sqrt()**3
        for c,w in zip(cum,(ONE,phi(t,1),phi(t,6))):c.append(c[-1]+(b-a)*k*w)
    return cum

def enclose_v(a,b,i,cum,da,db,alpha1,alpha6):
    # delta in [da,db]. alpha1,alpha6 enclose the initial derivative.
    t=box(a,b)
    ray=box(-db+alpha1*phi(a,6),-da+alpha6*phi(b,1))
    assert da>=0 and db<R('.14') and alpha6<R('1.05')
    # Effective match weight bounded below and above using the ray.
    if a==0:return ray
    K,U,V=cum
    A=box(U[i],U[i+1]);B=box(V[i],V[i+1])
    m=A/phi(t,1)+(V[-1]-B)/phi(t,6)
    h=B/phi(t,6)+(U[-1]-A)/phi(t,1)
    if not (m>0 and h>0):return ray
    # v <= alpha6*x < 3*x, so rho/(B+rho) <= L/(M+L)<.71 everywhere.
    # log derivative is in [-.065,1]. Bound the effective mean slope ratio.
    assert L/(M+L)<R('.71')
    eps=(alpha6.expm1()/alpha6)/(1-db.max(R('.065')*alpha6)/2)
    assert alpha6>db and eps>1
    ratios=box(K[-1]/h/eps,K[-1]/m*eps)
    return ray.intersection(box(da,db)*(ratios-1))

def taylor(t,span,v):
    """At log-density centre v.mid(), B fixed, H=C/sqrt(B+L exp(v)).
    Return affine intercept for H-H(0), slope, Taylor error, sup |slope|.
    """
    y=v.mid();rho=y.exp()*L;B=matter(t)
    h=C/(B+rho).sqrt();m=-h*rho/(2*(B+rho))
    # |H''| <= |H'|, bound at fixed t over v by exp(radius).
    rad=(v-y).abs_upper()
    width=(5*span/2).exp()
    # Width factor covers variation of exp(x) H' in the cell.
    return h-C/(B+L).sqrt()-m*y,m,abs(m)*width*rad.exp()*rad*rad/2,abs(m)*width

def curvature(a,b,v):
    if L*v.upper().exp()<=2*matter(a):return -1
    if L*v.lower().exp()>=2*matter(b):return 1
    return 0

def upper_step(V,f,h):
    # Backwards step of optimal support for a constant forcing.
    # f and V are upper endpoints. Handle a zero crossing analytically.
    V=V.upper();f=f.upper()
    p=1 if V>=0 else 6
    end=V+(V-f/p)*(-h*p).expm1()
    if (V>=0 and end>=0) or (V<0 and end<=0):return end.upper()
    if (V>=0 and end<0) or (V<0 and end>0):
        assert (V>=0 and f<0) or (V<0 and f>0)
        remain=h-(1-p*V/f).log()/p
        return (-(f/(7-p))*(-remain*(7-p)).expm1()).upper()
    return ((-h*p).exp()*V-f/(1 if f>=0 else 6)*(-h*(1 if f>=0 else 6)).expm1()).upper()

def certify(d,lo,hi,n=2500,eta0=None):
    start=time.monotonic(); gain,intercept,gd,gh,g,(dt,ht)=d.tangent(hi)
    da=-offset(lo) if lo else ZERO
    db=-offset(hi);al=3*certq(lo,1);au=3*certq(hi,6)
    dl,_=d.obs(lo,6);du,_=d.obs(hi,1)
    snerr=ZERO;idxsn=12
    for gi,a,b,t in zip(g[13:],dl[13:],du[13:],dt[13:]):
        idxsn+=1
        if gi<0 and b.upper()>a.lower():
            left=a.lower();right=b.upper()
            coef=gi*(right/left).log()/(right-left)
            base=d.base[0][idxsn]
            intercept+=gi*(left/t).log()+coef*(base-left)-gd[idxsn]*(base-t)
            gd[idxsn]=coef
            continue
        r=box(a/t,b/t)
        snerr+=(-gi).max(ZERO)*(r-1).abs_upper()**2/(2*ONE.min(r.lower())**2)
    nodes=mesh(d,n);cum=prefixes(nodes)
    assert nodes[-1] is X and nodes[1]>0
    idx={str(t):i for i,t in enumerate(nodes)}
    cm=[ZERO]*len(nodes);atoms=[ZERO]*len(nodes)
    radial=ZERO;dv=ZERO;derrs=ZERO
    for i,t in enumerate(d.x):
        j=idx[str(t)];cm[j]+=gd[i]
        if i>=13:continue
        # use the enclosing cell on the left instead; contains its right endpoint.
        v=enclose_v(nodes[j-1],t,j-1,cum,da,db,al,au)
        z,m,e,_=taylor(t,ZERO,v)
        radial+=gh[i]*z
        if not gh[i]*curvature(t,t,v)<0:derrs+=abs(gh[i])*e
        atoms[j]+=gh[i]*m
        if d.kind[i]=='V':
            a=box(dl[i],du[i])/dt[i];b=C/(matter(t)+L*v.exp()).sqrt()/ht[i]
            dv+=(-g[i]).max(ZERO)*(a-b).abs_upper()**2/(9*ONE.min(a.lower()).root(3)**4*ONE.min(b.lower()).root(3)**5)
    rows=[];tail=ZERO
    for i in range(len(nodes)-2,-1,-1):
        a,b=nodes[i:i+2];m=(a+b)/2;h=b-a
        tail+=cm[i+1]
        v=enclose_v(a,b,i,cum,da,db,al,au)
        z,l,e,maxl=taylor(m,h,v)
        # |A''| <= 26 max|A| for A=exp(x) H'(x,y); see proof.
        # The intercept is int_0^y [A(x,r)-A(x,y)] dr.
        amp=m.exp()*maxl
        mass=h*m.exp()*l+range_error(26*amp*h**3/24)
        ic=h*m.exp()*z+range_error(26*amp*h**3/24*2*abs(v.mid())*abs(v.mid()).exp())
        rows.append((h,tail,atoms[i+1],mass,ic,h*m.exp()*e,amp,curvature(a,b,v)))
    if eta0 is None:
        t,a,r,m=np.array([[float(x.mid()) for x in row[:4]] for row in rows]).T
        def estimate(eta):
            l=(a+eta)*m
            return support(t[::-1],(np.cumsum(r+l)-l/2)[::-1])
        eta0=brentq(estimate,-10,10)
    eta=R(str(round(eta0,10)))
    ic=radial;err=derrs;F=ZERO;V=ZERO
    for h,tail,atom,mass,const,rem,amp,curv in rows:
        w=tail+eta
        ic+=w*const
        if not w*curv<0:err+=abs(w)*rem
        F+=atom
        # F(y) is the tail mass of the slope measure. Enclose its u-weighted cell mean.
        # |mean F - (F_l+F_r)/2| <= 5*w*amp*h^2/12.
        # Oscillation(F)*oscillation(u)/min(u) <= w*amp*h*(exp(6h)-1).
        shift=abs(w)*amp*h*(5*h/12+(6*h).expm1())
        V=upper_step(V,F+w*mass/2+shift,h)
        F+=w*mass
    final=intercept+snerr+dv+ic+err+box(-db,-da)*F+au*V.max(ZERO)
    out=dict(lo=lo,hi=hi,n=n,eta=str(eta),witness=str(gain),sn=str(snerr),dv=str(dv),hubble=str(err),
             tail=str(F),dual=str(V),upper=str(final.upper()),ceiling=float(final.upper())+1e-9)
    print(lo,hi,n,'witness',round(float(gain),6),'upper',round(out['ceiling'],7),'sn dv H V',
          *[round(float(i),6) for i in [snerr,dv,err,V]],'s',round(time.monotonic()-start,2),flush=True)
    return out
if __name__=='__main__':
    d=Dataset()
    for a,b in [(0,.45),(.45,.54),(.54,.565),(.565,.57)]:certify(d,a,b)

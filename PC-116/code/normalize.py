"""Reference scalar amplitude at the central k, before adding the feature."""
import numpy as np
from scipy.special import gamma
from model import ell,eps
from run import write
p0=2.1e-9
C=2**ell*gamma(ell+.5)/np.sqrt(np.pi)
rows=[]
for r in np.genfromtxt('results/logbins.csv',names=True,delimiter=','):
    n=int(r['n']);N=n*np.pi
    cut=np.sqrt(8*np.pi**2*eps*p0)*N**ell/C
    Hstar=cut*(ell/N)**ell
    cost=r['cost_if_Lambda_Mpl']*cut**2
    floor=r['Jensen_floor']*cost/r['rho_over_Lambda4']
    rows.append([n,r['A'],r['width_logk'],cut,Hstar,cost,floor])
write('normalized','n A width_logk Lambda_Mpl Hexit_Mpl cost Jensen_floor_cost',rows)

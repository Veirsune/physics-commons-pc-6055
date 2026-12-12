"""Heuristic for selecting eta. The certificate recomputes the bound with Arb."""
import math
def support(dt,f,lo=1.,hi=6.):
    """Backwards optimal reward per unit amplitude at the current node."""
    v=0.
    for t,g in zip(reversed(dt),reversed(f)):
        p=lo if v>=0 else hi
        end=v+(v-g/p)*math.expm1(-p*t)
        if (v>=0) != (end>=0):
            t-=math.log1p(-p*v/g)/p
            p=hi if v>=0 else lo
            end=-(g/p)*math.expm1(-p*t)
        v=end
    return v


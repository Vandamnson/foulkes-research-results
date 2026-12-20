"""Compare the binary raw final-position equations with the desired test span over Q."""
from collections import defaultdict,Counter
from functools import cache
from itertools import product,combinations
from math import comb,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'alternating-recovery'))
from operators import rank
from degrees import ceil
assert __debug__


@cache
def powers(v):
    # Evaluate x=(1,c) on points (1,t_i), then set c=1. The weight
    # decomposition below separates its coefficients, including at z.
    return {u:prod(comb(i,j) for i,j in zip(v,u))
            for u in product(*(range(k+1) for k in v))}


def run(a,q,r,s,beta,nT,cap):
    g=q+r
    b=a+g
    f=a-1
    u=a-s-1
    assert u>0 and 0<nT<f
    K=beta+2*(1+ceil(q,u))
    ext=(0,)*(f-nT)+(r,)*nT
    src=defaultdict(list)
    goal=defaultdict(list)

    def add(line,factor,d,j,c,indices=()):
        if not c:
            return
        assert j>=0
        v=tuple(d+x-indices.count(i) for i,x in enumerate(ext))+(b-j,)
        base=tuple(indices.count(i) for i in range(f))+(j,)
        assert min(v)>=0
        for e,h in powers(v).items():
            line[tuple(i+k for i,k in zip(e,base))]+=h*factor*c

    def save(line,d,store):
        # Fix all ordinary completion monomials and take each coefficient in c.
        for off in product(range(K-d+1),repeat=f):
            z=defaultdict(dict)
            for mon,t in line.items():
                if not t:
                    continue
                weight=sum(mon)+sum(off)
                if cap is None or weight<=cap:
                    z[weight][tuple(e+l for e,l in zip(mon,off+(0,)))]=t
            for h,row in z.items():
                store[h].append(row)

    def lift_sum(line,N,j,d,extra,sign):
        # Sum over the old role among N lifted tests, j directions y
        # and N-j directions x. extra means P_A contributed y(z).
        add(line,1,d,j+extra,N+f*j,sign)
        if j:
            for i in range(f):
                add(line,1,d,j-1+extra,-j,sign+(i,))

    for j in range(q+2):
        row=Counter()
        lift_sum(row,g+1,j,beta-1,0,())
        save(row,beta-1,src)
    for k in range(a-s+1):
        for j in range(q+1):
            row=Counter()
            # Raw test x^(a-k)y^k in the old role, then in a receiving role.
            add(row,comb(a,k),beta,k+j,1)
            for extra in (0,1):
                if k>=extra:
                    for I in combinations(range(f),k-extra):
                        lift_sum(row,g,j,beta,extra,I)
            save(row,beta,src)
    for j in range(a+q-s+1):
        row=Counter()
        add(row,1,K,j,1)
        save(row,K,goal)
    dim=tests=0
    for w in sorted(goal):
        t=rank(src[w])
        assert rank(src[w]+goal[w])==t
        dim+=t
        tests+=len(goal[w])
    print("a q r s beta T",a,q,r,s,beta,nT,"max weight",max(goal),
          "equation rank",dim,"target rows",tests,flush=True)
    powers.cache_clear()


if __name__=="__main__":
    for args in [(3,0,1,1,2,1,None),(3,1,2,1,2,1,None),
                 (3,2,1,1,3,1,6),(4,2,2,1,2,2,4),(4,3,2,2,2,1,4)]:
        run(*args)

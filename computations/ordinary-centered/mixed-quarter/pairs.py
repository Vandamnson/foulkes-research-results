"""Small finite examples of the three ordinary comparisons in Section 5.

Form the entire mixed Euler character for each side in ordinary
monomials. Use two trailing X variables and two Y variables.
"""
from collections import Counter
from itertools import product

from extractions import LIMIT, direct, labels, multiply, reduced, splits


def floor_zero():
    # a>=v fills the scalar count. Keep the degree-one terms and
    # the signed Euler factors separately, testing their cancellation.
    table = {(0,)*6:1}
    for i in range(1,LIMIT+1):
        for (u,v),(y,z) in product(splits(i),repeat=2):
            table = multiply(table,(0,0,u,v,y,z))
    for (u,v),(y,z) in product(splits(1),repeat=2):
        table = multiply(table,(0,0,u,v,y,z),True)

    def coefficient(u,v,y,z):
        def b(i,j):
            return table.get((0,0,u+i,v-i,y+j,z-j),0)
        return b(0,0)-b(1,0)-b(0,1)+b(1,1)
    return coefficient


def as_partition(c,a,N,f,kappa):
    # Two excesses N,f and the specified deficits.
    deficits = [z for z in kappa if z]
    assert a>=2+len(deficits)
    return tuple(x for x in [c+N,c+f]+[c]*(a-2-len(deficits))+
                 [c-x for x in reversed(deficits)] if x>0)


def main():
    zero = floor_zero()
    lhs = {h:direct(h,LIMIT+h) for h in [1,2]}
    rhs = {h:reduced(h,LIMIT+h) for h in [1,2]}
    for w,g in [(1,1),(2,1),(2,2)]:
        d = w-g
        examples = Counter()
        seen = set()
        for c,(N,f),(u,v) in product(range(8,34,2),labels(),labels()):
            a,b = c-w,c-d
            V = N+f
            if f<3-w or N<f:
                continue
            if d:
                t = u+v+2-V
                if t<0 or c-t<max(2*V,u):
                    continue
                kappa = (c-t,u,v)
                S = lhs[1]((c-t,),u,v,N,f)
                assert S==rhs[1](0,u,v,N,f)
            else:
                if u+v!=V or V>a:
                    continue
                t = 0
                kappa = (u,v)
                S = zero(u,v,N,f)
            if (2*V if w==1 else t+u+2*V+N)>c:
                continue
            shape = as_partition(c,a,N,f,kappa)
            assert (a,shape) not in seen
            seen.add((a,shape))
            assert sum(shape)==a*b and all(x>=y for x,y in zip(shape,shape[1:]))
            assert a<b and shape[1]>=a+3
            assert a>=len([x for x in kappa if x])+g+2
            core = (c,c-t) if w==2 else (c,)
            T = lhs[w](core,u,v,N,f)
            assert T==rhs[w](t,u,v,N,f)
            assert 0<=S<=T,(a,b,shape,S,T)
            examples["shapes"] += 1
            examples["positive sources"] += S>0
            examples["strict positive"] += 0<S<T
            examples["larger multiplicities"] += S>1
            if w==2 and t+u+v+3*V>c:
                examples["using sharper estimate"] += 1
        assert examples["positive sources"]>0
        print("floor",w,"gap",g,dict(sorted(examples.items())))


if __name__ == "__main__":
    main()

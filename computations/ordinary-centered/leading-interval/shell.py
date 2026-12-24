"""Exterior coefficients near a minimum, using holes and particles by excess cost."""
from collections import Counter
from itertools import permutations
from reciprocity import exterior
assert __debug__


def shell(L,r,s,budget):
    # Energy 2v+2ri+2sj. Occupy every site below 2L-1 in the reference set.
    # Use only shells on which a change can fit the energy budget.
    core=[0,0,0,0]
    band=[]
    F=(budget+2*L-1)//2
    for u in range(F+1):
        for i in range(u//r+1):
            for j in range((u-r*i)//s+1):
                v=u-r*i-s*j
                sign=1 if u>=L else -1
                if sign<0:
                    for t,x in enumerate((1,v,i,j)):
                        core[t]+=x
                price=abs(2*u-(2*L-1))
                if price<=budget:
                    band.append((price,sign,i*sign,j*sign))
    # Highest price first to avoid expanding low layers prematurely.
    data=[Counter() for _ in range(budget+1)]
    data[0][0,0,0]=1
    for cost,sign,i,j in sorted(band,reverse=True):
        for b in range(budget,cost-1,-1):
            for (n,q,w),c in data[b-cost].items():
                data[b][n+sign,q+i,w+j]+=c
    return data,tuple(core),F


def evaluate(data,r,s,dn,p,q,w):
    L=(len(data)-1)//4
    ans=0
    for perm in permutations(range(4)):
        sign=(-1)**sum(x>y for i,x in enumerate(perm) for y in perm[i+1:])
        a,b,c=p+perm[1]-1,q+perm[2]-2,w+perm[3]-3
        budget=2*(a+r*b+s*c)-(2*L-1)*dn
        assert budget<len(data)
        if budget>=0:
            ans+=sign*data[budget][dn,b,c]
    return ans


def main():
    comparisons=controls=ties=0
    for L,r,s in ((3,2,2),(4,2,3),(6,3,3),(8,3,4),(10,4,4),(12,4,5),
                  (14,4,4),(16,5,5),(18,5,6)):
        data,(n,B,q,w),F=shell(L,r,s,4*L)
        assert evaluate(data,r,s,0,0,0,0)==1
        assert evaluate(data,r,s,1,L-1,0,0)==0
        for dn in (0,1):
            for extra in range(0,2*L+1,2):
                val=evaluate(data,r,s,dn,extra,0,0)
                assert val>=0
                ties+=q==w
                if L<=4:
                    assert val==exterior(n+dn,F,(B+extra,q,w))
                    controls+=1
                comparisons+=1
        # Keep the same leading budgets, allow one fewer distinct site.
        smaller=evaluate(data,r,s,0,2*L,0,0)
        larger=evaluate(data,r,s,1,2*L,0,0)
        print("level",L,"base",(n,B,q,w),"counts at n and n+1",smaller,larger)
    print("coefficients",comparisons,"tied",ties,"direct subset controls",controls)


if __name__=="__main__":
    main()

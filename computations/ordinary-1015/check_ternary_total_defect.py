"""Check the Laurent recurrence and adjacent endpoint against original ternary weights."""
from collections import defaultdict

from check_third_part_three import multiplicity


def series(maximum, capped):
    layers=[defaultdict(int) for _ in range(maximum+1)]
    layers[0][0]=1
    for degree in range(1,maximum+1):
        charges=([-1] if not capped else []) if degree==1 else range(0 if capped else -1,degree+1)
        for charge in charges:
            for size in range(degree,maximum+1):
                for weight,value in layers[size-degree].items():
                    layers[size][weight+charge]+=value
    return layers


def ordinary(outer,inner,cap):
    layers=[[[0]*(cap+1) for _ in range(cap+1)] for _ in range(outer+1)]
    layers[0][0][0]=1
    for z in range(min(inner,cap)+1):
        for y in range(min(inner-z,cap)+1):
            for k in range(1,outer+1):
                for i in range(z,cap+1):
                    dest,prev=layers[k][i],layers[k-1][i-z]
                    for j in range(y,cap+1):
                        dest[j]+=prev[j-y]
    return layers[outer]


def run():
    max_a=12
    maximum=2*max_a+1
    g,p=series(maximum,False),series(maximum,True)
    part=[1]+[0]*maximum
    for n in range(2,maximum+1):
        for s in range(n,maximum+1):
            part[s]+=part[s-n]
    total=edge=0
    for a in range(2,max_a+1):
        for b in range(a+1, min(2*a+1,a+4)+1):
            cap=2*a+3
            left=ordinary(a,b,cap)
            right=ordinary(b,a,cap)
            for w in range(b,2*a+2):
                for s in range(min(w,2*a+1-w)+1):
                    if a*b-w-s<w:
                        continue
                    direct=multiplicity(right,(a*b-w-s,w,s))-multiplicity(left,(a*b-w-s,w,s))
                    terms=[]
                    for n in range(a+1,b+1):
                        j,l,k=w+s-n,w-n,n+1-s
                        terms.append(g[j][l]-p[j][l]-g[j][-k])
                    assert sum(terms)==direct and direct>=0,(a,b,w,s,direct,terms)
                    if a>=3:
                        assert min(terms)>=0
                    total+=1
            if b==a+1:
                m=b
                for s in range(m+1):
                    if a*b-m-s<m:
                        continue
                    direct=multiplicity(right,(a*b-m-s,m,s))-multiplicity(left,(a*b-m-s,m,s))
                    h=m+1-s
                    val=g[s][0]-g[s][-h]-part[s]+(1+m%2 if s==m else 0)
                    assert val==direct and direct>=0,(m,s,val,direct)
                    edge+=1
    print(total,'termwise-defect formula comparisons')
    print(edge,'full adjacent-boundary comparisons, including small degrees')


if __name__=='__main__':
    run()

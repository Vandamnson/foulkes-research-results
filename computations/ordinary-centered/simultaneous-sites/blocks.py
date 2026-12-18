"""Test block capacities, the explicit square-block formula and ordinary multiplicities."""
from pathlib import Path
from math import prod
from random import Random
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mixed-center'))
from mixed import mixed,mixed_weight
assert __debug__


def blocks(b,q,unit=None):
    e=unit or q+q%2
    k=b//e
    return [tuple(range(i*e,(i+1)*e if i<k-1 else b)) for i in range(k)]


def assign(parts,B):
    capacity=list(map(len,B))
    out=[[] for _ in B]
    for i in reversed(range(len(parts))):
        for j in range(parts[i]):
            k=next(j for j in range(len(B)) if capacity[j] and B[j][0]>i)
            capacity[k]-=1
            out[k].append(i)
    return out


def cases():
    rng=Random(40167)
    size=border=overlap=0
    for q in range(1,18):
        for b in range(2*q+2,100,2):
            B=blocks(b,q)
            assert all(q<=len(z)<=2*q and len(z)%2==0 for z in B)
            for i in range(12):
                M=b-2*q if i<2 else rng.randint(1,b-2*q)
                t=M if i==0 else rng.randint(1,M)
                marks=[0]+sorted(rng.sample(range(1,M),t-1))+[M]
                parts=[v-u for u,v in zip(marks,marks[1:])]
                A=assign(parts,B)
                assert sorted(sum(A,[]))==[i for i,k in enumerate(parts) for _ in range(k)]
                assert all(len(z)>=len(a) and all(i<z[0] for i in a) for a,z in zip(A,B))
                size+=1
                border+=int(M==b-2*q)
                overlap+=int(any(a and z[0]<t for a,z in zip(A,B)))
    print('Block assignments:',size,'at capacity bound:',border,'receiving and occupied:',overlap)


def two(x,y):
    # Determinant in the two upper coordinates.
    return x[0]*y[1]-x[1]*y[0]


def multiply(p,q):
    out=Counter()
    for i,x in p.items():
        for j,y in q.items(): out[i+j]+=x*y
    return {i:x for i,x in out.items() if x}


def square_blocks():
    rng=Random(902)
    count=0
    for n in range(8,26,2):
        B=blocks(n,2)
        a=[(1,i+1) for i in range(n)]
        for length in [1,2,3,4]:
            for k in range(8):
                M=n-4
                t=rng.randint(1,M)
                parts=[1]*t
                for _ in range(M-t): parts[rng.randrange(t)]+=1
                slots=assign(parts,B)
                label=[[rng.randrange(length) for _ in z] for z in slots]
                y=[[rng.randint(1,50) for i in a] for _ in range(length)]
                def polynomial(Y):
                    # At m=q=2 the dummy map is the actual block, determinant squared.
                    p={0:1}
                    for (u,v),positions,rows in zip(B,slots,label):
                        det=two(a[u],a[v])
                        p=multiply(p,{0:det**(2-len(positions))})
                        for i,j in zip(positions,rows):
                            term={i:det*Y[j][i],u:-two(a[i],a[v])*Y[j][u],
                                  v:-two(a[u],a[i])*Y[j][v]}
                            p=multiply(p,term)
                    return p
                coeff=polynomial(y)
                w=sum(i*d for i,d in enumerate(parts))
                assert min(coeff)==w
                g=prod(two(a[u],a[v])**2 for u,v in B)
                assert coeff[w]==g*prod(y[j][i] for I,J in zip(slots,label) for i,j in zip(I,J))
                L=[(rng.randint(-9,9),rng.randint(-9,9)) for _ in y]
                shifted=[[v+L[j][0]+L[j][1]*(i+1) for i,v in enumerate(z)] for j,z in enumerate(y)]
                assert sum(coeff.values())==sum(polynomial(shifted).values())
                count+=1
    print('Two-column blocks, exact leading terms and shear tests:',count)


def trial(b,q,x,y):
    a=b-q
    M=sum(x)
    assert M==sum(y) and b>=M+2*(q+len(y))-1
    s=mixed(a,0,1,x,y)
    t=mixed(b,q,1,(b,)*q+y,x)
    assert 0<=s<=t
    return s,t


def samples():
    count=pos=border=multi=0
    for b,q in [(6,1),(8,1),(10,1),(12,1),(8,2),(10,2),(12,2),(12,3)]:
        for m in range(2,b-2*(q+1)+2):
            s,t=trial(b,q,(m,),(m,))
            count+=1
            pos+=s>0
            border+=int(m+2*(q+1)-1==b)
            multi+=s>1
            if m+2*(q+1)-1==b:
                print('b',b,'q',q,'M',m,'one row each, at bound, S',s,'T',t)
        mixed_weight.cache_clear()
    for b,q,x,y in [(12,1,(3,3),(3,3)),(12,1,(4,2),(4,2)),(12,1,(6,),(4,2)),
                    (12,2,(4,),(2,2)),(12,1,(7,),(4,3))]:
        s,t=trial(b,q,x,y)
        print('b',b,'q',q,'upper',x,'lower',y,'S',s,'T',t)
        count+=1
        pos+=s>0
        border+=int(sum(x)+2*(q+len(y))-1==b)
        multi+=s>1
    print('Multiplicity checks:',count,'positive sources:',pos,'at bound:',border,'S>1:',multi)


if __name__=='__main__':
    cases()
    square_blocks()
    samples()


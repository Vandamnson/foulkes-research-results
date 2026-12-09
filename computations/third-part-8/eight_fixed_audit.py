"""Cross-check the fixed-eight proof using Newton power sums and direct division."""
from functools import cache
from collections import Counter
from check_eight_fixed import extract, residue, match

bits=200
q=1<<bits


@cache
def rectangle(i,j):
    if i==0 or j==0:return 1
    return rectangle(i,j-1)+(rectangle(i-1,j)<<(bits*j))


@cache
def raw(m,k,z):
    if k==0:return int(z==0)
    if z<k:return 0
    v=0
    for i in range(1,k+1):
        for y in range(1,min(m,z//i)+1):
            p=((1<<(bits*i*(m-y+1)))-1)//((1<<(bits*i))-1)
            v+=p*raw(m,k-i,z-i*y)
    assert v%k==0
    return v//k


@cache
def marked(m,k):
    return q*(raw(m,k,8)-raw(m,k,7))+raw(m,k,6)-raw(m,k,7)


def packed_slice(n,m):
    return sum(marked(m,k)*rectangle(n-k,m) for k in range(1,min(n,8)+1))


def prefix():
    total=count=ties=0
    for d in range(1,22,2):
        for a in range(3,37):
            b=a+d
            if a*b<24:continue
            total+=1
            z=(1-q)*(packed_slice(b,a)-packed_slice(a,b))
            # Recover signed low digits successively using a centered remainder.
            for digit in range((a*b-8)//2+2):
                c=((z+q//2)&(q-1))-q//2
                z=(z-c)>>bits
                if digit<9:continue
                assert c>=0,(a,b,digit-1,c)
                count+=1
                ties+=c==0
    assert (total,count,ties)==(371,125111,3578)
    print('Independent Newton prefix:',total,count,ties,flush=True)


def at(E,a):
    R=Counter()
    for (i,j),v in E.items():R[0,i*a+j]+=v
    return {k:v for k,v in R.items() if v}


def subtract(E,P,c):
    V=Counter(E)
    V.subtract({k:c*v for k,v in P.items()})
    return {k:v for k,v in V.items() if v}


def rules(d,E,A):
    out=[]
    for n in [4,5,6,3]:
        period=6 if n==3 else n
        for a in range(A,A+period):
            def R(x):
                val=at(E,x)
                if n==3:
                    for prev in out:
                        if prev[0]==6 and (x-prev[1])%6==0:
                            val=subtract(val,numerator(d,x,prev),prev[3])
                return residue(val,n,0,int(n==3))
            init=R(a)
            if not any(init):
                if n==3:assert not any(R(a+6))
                continue
            rule,c,_,_=match(d,n,a,init)
            rec=(n,a,rule,c,0)
            if n==3:
                T=residue(numerator(d,a,rec),n,0,1)
                i=next(i for i,v in enumerate(T) if v)
                slope=R(a+6)[i]//T[i]-c
                assert slope>=0
                rec=(n,a,rule,c,slope)
            out.append(rec)
    return out


def numerator(d,a,rec):
    n,_,(s,j),_,_=rec
    u,v=(a-4,a+d-3) if s>0 else (a+d-4,a-3)
    L=v-n+j if abs(s)==1 else 1+j
    assert (v+abs(s)-1)%n==0
    # Build D6 times the bracket quotient with no Laurent helper routines.
    P={n-1:1}
    for length in [L]+[u-i for i in range(abs(s))]:
        T=Counter()
        for e,c in P.items():
            for t in range(1-length,length,2):T[e+t]+=c
        P=T
    for k in range(1,7):
        # D6/[n]=t^(n-1) (1-q) times all factors apart from n.
        step=2 if k==n else 2*k
        V=Counter(P)
        V.subtract({e+step:c for e,c in P.items()})
        P={e:c for e,c in V.items() if c}
    return {(0,e):v for e,v in P.items()}


def exact_div(P):
    assert all(i==0 and j%2==0 for i,j in P)
    V={j:c for (i,j),c in P.items() if c}
    for step in (12,10,8,6,4,2):
        L=min(V)
        T=V
        V={}
        for e in range(max(T),L+step-1,-2):
            if e not in T:continue
            v=T.pop(e)
            V[e-step]=-v
            T[e-step]=T.get(e-step,0)+v
            if not T[e-step]:del T[e-step]
        assert not T
    assert all(c==V.get(-e,0) for e,c in V.items())
    assert all(V.get(e,0)>=V.get(e+2,0) for e in range(0,max(V)+1,2))


def corrections():
    count=0
    for d in range(1,22,2):
        A=37 if d==21 else 35
        _,E=extract(8,d,4)
        plan=rules(d,E,A)
        for a in range(A,A+60):
            P=at(E,a)
            for rec in plan:
                n,start,rule,c,slope=rec
                steps,rem=divmod(a-start,6 if n==3 else n)
                if rem:continue
                P=subtract(P,numerator(d,a,rec),c+steps*slope)
            exact_div(P)
            count+=1
        print('Gap',d,'rules',len(plan),'residue classes verified',60,flush=True)
    print('Direct corrected numerator divisibility and central signs:',count)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    prefix()
    corrections()

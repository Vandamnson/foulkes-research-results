"""Finite multiplicities by two differences of one-letter alphabets."""
from collections import Counter, defaultdict
from pathlib import Path
import sys
assert __debug__


def spectrum(d, h, p, v, r):
    # tuple (s, z, t, x, number of occupied sites, first core exponent)
    # Z = z-u and X = x-y. Track totals s,t and positive degrees z,x.
    factors = Counter()
    for s in range(h+1):
        for t in range(v+1):
            if not s+t or s>t+d or s>p or t>r:
                continue
            for i in (range(1+d+t-s) if d==2 else (0,)):
                for du in range(min(s,1)+1):
                    for dy in range(min(t,1)+1):
                        factors[s,s-du,t,t-dy,1,i] += (-1)**(du+dy)
    for s,t,exponents in [(1,0,(-1,0)),(0,1,(0,1)),(1,1,(0,))]:
        for i in (exponents if d==2 else (0,)):
            for du in range(s+1):
                for dy in range(t+1):
                    factors[s,s-du,t,t-dy,0,i] -= (-1)**(du+dy)
    dp = {(0,0,0,0,0,0):1}
    for term,mult in sorted(factors.items(),key=lambda item:-sum(item[0][:4])):
        a,b,c,f,l,j=term
        if b>=p or f>=r:
            continue
        assert abs(mult)==1
        out=defaultdict(int,dp)
        for (s,z,t,x,k,i),count in dp.items():
            while s+a<=h and z+b<p and t+c<=v and x+f<r:
                s,z,t,x,k,i=s+a,z+b,t+c,x+f,k+l,i+j
                out[s,z,t,x,k,i]+=mult*count
                if mult<0:
                    break
        dp={key:n for key,n in out.items() if n}
    signed=Counter()
    for (s,z,t,x,k,i),count in dp.items():
        if (s,t)==(h,v):
            signed[k,i]+=(-1)**(h-p+v-r)*count
    return signed


def compare(b,h,p,v,r):
    e=h+2-v
    spec=spectrum(1,h,p,v,r)
    source=sum(n for (k,i),n in spec.items() if k<b)
    stable=sum(spec.values())
    target=limit=0
    chars=spectrum(2,h,p,v,r)
    for k in range(h+v+1):
        for j in range(k+1,3*k+e+v+2):
            if j%2: continue
            multiplicity=sum(chars[k,j-m]-chars[k,j+1-m] for m in range(e+1))
            limit+=multiplicity
            if j<=b+1:
                target+=multiplicity
    assert 0<=source<=stable<=limit and source<=target<=limit
    return source,target,stable,limit


if __name__=="__main__":
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'binary-stability'))
    from orbits import test
    trials=0
    for h,p,v,r in [(1,1,3,2),(2,1,4,4),(2,2,4,3),(3,2,4,4),(3,2,5,4),
                    (3,1,5,5),(4,3,5,5),(4,4,6,6),(4,2,5,5)]:
        sigma=(p,)+(1,)*(h-p)
        theta=(r,)+(1,)*(v-r)
        for b in (5,7):
            ans=test(b,sigma,theta,b==5)
            if ans is not None:
                assert compare(b,h,p,v,r)==ans
                trials+=1
    print("Mixed character and orbit cross-checks",trials)
    for g in (1,2,3):
        b=5*g+10+(g%2==0)
        vals=compare(b,3*g+2,g+1,3*g+4,g+3)
        print("g b",g,b,"S T A B",*vals,"B-T",vals[-1]-vals[1])
        assert vals[0]==vals[2]==1 and vals[1]>1

"""Check both signs by exact Newton sums against the ordinary cycle traces."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ternary-deviations"))
from exact import alternant, splits, reference
from cluster import parts
assert __debug__


def data(n, lam, r, sign):
    rows = lam[3:] + (0,)*(n-len(lam))
    p = tuple(v-r for v in rows if v>r)
    h = tuple(r-v for v in reversed(rows) if v<r)
    k = len(p if sign == 1 else h)
    if sign == 1:
        p = tuple(i-1 for i in p if i>1)
    else:
        h = tuple(i-1 for i in h if i>1)
    return k,p,h


@cache
def sites(n,k,d,sign,M,Q,p,h):
    # Undo the normalization by z. The n sites include k multiset sites.
    if k<0 or k>n or min(M,Q)<0 or M+Q+sum(p)-sum(h)+k*sign>n*d:
        return 0
    if n==0:
        return int(M==Q==sum(p)==sum(h)==0)
    ans = 0
    for t in range(1,n+1):
        for marked in (0,1):
            if t > (k if marked else n-k):
                continue
            weight = 1 if marked or t%2 else -1
            for i,a in splits(p,t):
                for j,b in splits(h,t):
                    cap = d+j-i-sign*marked
                    for u in range(min(cap,Q//t)+1):
                        for v in range(min(cap-u,M//t)+1):
                            ans += weight*sites(n-t,k-t*marked,d,sign,M-v*t,Q-u*t,a,b)
    assert ans>=0 and ans%n==0
    return ans//n


@cache
def small(p,h,sign,mode):
    # Shift M,Q,k by the root and contraction factors for the small alphabets.
    f = Counter()
    for a,c in alternant(p):
        for b,e in alternant(h):
            f[(0,0,0)+a+b] += c*e
    P = tuple(range(3,3+len(p)))
    R = tuple(range(3+len(p),3+len(p)+len(h)))
    for i in P+R:
        for t in (-1,0,1):
            for key,c in list(f.items()):
                if not key[i] or not c:
                    continue
                w = list(key)
                w[i] -= 1
                if t>=0:
                    w[t] += 1 if i in P else -1
                f[tuple(w)] -= c
        same = (i in P)==(sign==1)
        if mode==("no-insertion" if same else "no-cross"):
            continue
        for key,c in list(f.items()):
            w = list(key)
            for l in range(1,key[i]+1):
                w[i] -= 1
                w[2] += 1 if same else -1
                f[tuple(w)] += (-1)**l*c
    for i in P:
        for j in R:
            for key,c in list(f.items()):
                if key[i] and key[j] and c:
                    w=list(key)
                    w[i] -= 1
                    w[j] -= 1
                    f[tuple(w)] -= c
    out=Counter()
    for key,c in f.items():
        if c:
            a,b = (tuple(sorted((key[i] for i in group), reverse=True)) for group in (P,R))
            out[key[:3]+(a,b)] += c
    return tuple((w,c) for w,c in out.items() if c)


def answer(lam,n,c,r,sign,mode="full"):
    k,p,h = data(n,lam,r,sign)
    M,Q = lam[1]-r,lam[2]-r
    f=Counter()
    for (a,b,k0,g,t),v in small(p,h,sign,mode):
        f[M+a,Q+b,k+k0,g,t] += v
    # Delta times the three geometric crossing series at zero.
    for i,j in ((0,-1),(1,-1),(1,0)):
        for key,v in list(f.items()):
            w=list(key)
            w[i]-=1
            if j>=0:
                w[j]+=1
            f[tuple(w)]-=v
    for i in (-1,0,1):
        for key,v in list(f.items()):
            w=list(key)
            for l in range(1,key[2]+1):
                w[2]-=1
                if i>=0:
                    w[i]+=sign
                f[tuple(w)]+=(-1)**l*v
    return sum(v*sites(n,t,c-r,sign,a,b,g,h0) for (a,b,t,g,h0),v in f.items()
               if v and 0<=t<=n and min(a,b)>=0)


def grid(n,c,r,limit,area=13):
    for lam in parts(n*c):
        if len(lam)>n or len(lam)<3 or lam[2]<=r or sum(lam[2:])>area:
            continue
        for sign in (1,-1):
            k,p,h = data(n,lam,r,sign)
            if k and sum(p)+sum(h)<=limit:
                yield lam,sign


def main():
    counts=Counter()
    for n,c,r,limit in ((4,5,1,3),(5,5,1,3),(6,5,1,3),(5,6,3,4),(6,6,3,4),(6,7,3,4)):
        old=counts['matched']
        for lam,sign in grid(n,c,r,limit):
            k,p,h=data(n,lam,r,sign)
            value=answer(lam,n,c,r,sign)
            want=reference(lam,n,c)
            assert value==want, (n,c,r,sign,lam,k,p,h,value,want)
            counts['matched']+=1
            counts['positive']+=value>0
            counts['positive length shift' if sign==1 else 'negative length shift']+=1
            counts['both small alphabets']+=bool(p and h)
            counts['nonpositive distinct exponent']+=n-k-sum(p)-sum(h)<=0
            counts['two small rows on a side']+=max(len(p),len(h))>=2
            counts['missing']+=len(lam)<n
            for mode in ("no-insertion","no-cross"):
                counts['changed with '+mode]+=answer(lam,n,c,r,sign,mode)!=want
        print('n c odd',n,c,r,'values',counts['matched']-old)
        sites.cache_clear()
    for key in sorted(counts):
        print(key,counts[key])
    assert min(counts.values())>0


if __name__=="__main__":
    main()

"""Regroup every occupied site and all three prefactors. Compare weight by weight."""
from functools import cache
from itertools import product
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'growing-odd'))
from exact import grouped, lengths, schur, data, add, tensor, colored
from holes import perms,desc,corrections,exterior
assert __debug__


@cache
def subs(outer):
    if not outer:
        return ((),)
    return tuple((i,)+s for i in range(outer[0],0,-1) for s in subs(outer[1:])
                 if not s or s[0]<=i)+((),)


def transpose(outer):
    return tuple(sum(v>i for v in outer) for i in range(max(outer,default=0)))


@cache
def paths(outer,inner):
    if outer==inner:
        return 1
    return sum(paths(s,inner) for s in subs(outer)
               if sum(s)==sum(outer)-1 and inner in subs(s))


@cache
def skew(outer,inner):
    # LR word, read across each row from the right, starting at the top.
    assert inner in subs(outer)
    cells=[(i,j) for i,row in enumerate(outer)
           for j in range(row-1,inner[i]-1 if i<len(inner) else -1,-1)]
    label={}
    out=Counter()
    def visit(k,wt):
        if k==len(cells):
            out[wt]+=1
            return
        i,j=cells[k]
        for t in range(1+label.get((i-1,j),-1),1+min(label.get((i,j+1),len(wt)),len(wt))):
            nxt=list(wt)
            if t==len(wt):
                nxt.append(0)
            if t and nxt[t]>=nxt[t-1]:
                continue
            nxt[t]+=1
            label[i,j]=t
            visit(k+1,tuple(nxt))
            del label[i,j]
    visit(0,())
    assert sum(v*paths(t,()) for t,v in out.items())==paths(outer,inner)
    return out


def unit(k):
    return {v:1 for v in range(-k,k+1,2)}


@cache
def cross(outer,inner,phi):
    # For a fixed mixed contraction shape phi, sum the two-letter crossing.
    out=Counter()
    for alpha,a in skew(outer,inner).items():
        if phi not in subs(alpha):
            continue
        for theta,b in skew(alpha,phi).items():
            if max(theta,default=0)<=2:
                add(out,unit(theta.count(1)),a*b)
    return out


@cache
def marks(d,e,g,h):
    # d,e are the assigned labels, g,h the actual singleton labels.
    x,y=sum(d)-sum(g),sum(e)-sum(h)
    out={}
    for phi in subs(d):
        if sum(phi)>min(x,y) or transpose(phi) not in subs(e):
            continue
        z=tensor(cross(d,g,phi),cross(e,h,transpose(phi)))
        if z:
            add(out.setdefault(sum(phi),Counter()),z)
    for c,z in out.items():
        assert sum(z.values())<=2**(x+y-2*c)*paths(d,g)*paths(e,h)
    return out


@cache
def merged(f,count,p,y):
    # Newton recurrence on the non-singleton colors only, by small weight.
    if not count:
        return {0:1} if sum(p+y)==0 else {}
    if sum(p+y)<2*count:
        return {}
    C=Counter()
    for j in range(1,count+1):
        for t in product(*(range(v//j+1) for v in p+y)):
            if sum(t)<2:
                continue
            rem=tuple(z-j*w for z,w in zip(p+y,t))
            R=merged(f,count-j,desc(rem[:len(p)]),desc(rem[len(p):]))
            if R:
                degree=f+sum(t)-2*sum(t[:len(p)])
                for k in range(-degree,degree+1,2):
                    add(C,R,(-1)**(j-1),j*k)
    assert all(w>=0 and w%count==0 for w in C.values())
    return {k:w//count for k,w in C.items() if w}


@cache
def merged_label(f,B,p,y):
    out=Counter()
    for u,sg in perms(len(p)):
        for v,tg in perms(len(y)):
            t=tuple(i+j for i,j in zip(p+y,u+v))
            if min(t,default=0)>=0:
                add(out,merged(f,B,desc(t[:len(p)]),desc(t[len(p):])),sg*tg)
    assert all(v>=0 for v in out.values())
    return {k:v for k,v in out.items() if v}


@cache
def singletons(f,g,h):
    N,H=lengths(f,0,g,h)
    v=schur(N,H)
    return {len(v)-1-2*j:x for j,x in enumerate(v) if x}


def bulk(f,B,rho,eta,d,e):
    out=Counter()
    for alpha,x in skew(rho,d).items():
        for beta,y in skew(eta,e).items():
            add(out,merged_label(f,B,alpha,beta),x*y)
    return out


def verify(a,q,c,rho,beta,tally):
    # Produce assigned multiplicities for both sides and every v, then
    # compare to taking the Weyl coefficients after the entire exterior power.
    source_keys={}
    for target in (False,True):
        n,f,eta,E,hole=data(a,q,c,rho,beta,target)
        old=grouped(n,f,rho,eta)
        new=[Counter() for _ in range(E+1)]
        for d,e in product(subs(rho),subs(eta)):
            rem=E-sum(d)-sum(e)
            for B in range(rem//2+1):
                v0=rem-B
                if v0>hole:
                    continue
                M=bulk(f,B,rho,eta,d,e)
                if not M:
                    continue
                tally['unmarked groups']+=1
                if B:
                    tally['groups with merged sites']+=1
                if B>1:
                    tally['groups with several merged sites']+=1
                for g,h in product(subs(d),subs(e)):
                    m=sum(d+e)-sum(g+h)
                    v=v0+m
                    if v>hole:
                        continue
                    for i0,P in marks(d,e,g,h).items():
                        key=(B,d,e,g,h,i0)
                        paired=not target
                        if not target:
                            prefix=(c,)*q
                            assert skew(eta,e)==skew(prefix+eta,prefix+e)
                            assert skew(e,h)==skew(prefix+e,prefix+h)
                            assert P==marks(d,prefix+e,g,prefix+h)[i0]
                            source_keys[B,d,prefix+e,g,prefix+h,i0]=P
                        elif key in source_keys:
                            assert source_keys.pop(key)==P
                            tally['matched source keys']+=1
                            paired=True
                        elif c==1:
                            assert len(h)<q
                            tally['column target only']+=1
                        else:
                            tally['other target only']+=1
                        if c==1 and target:
                            j=sum(h)-q
                            r=B+sum(g)
                            assert r+j==hole-v
                            assert (j>=0)==paired
                        if m:
                            tally['marked assignments']+=1
                            tally['mixed prefactor']+=int(i0>0)
                        Y=tensor(tensor(M,singletons(f,g,h)),exterior(f,hole-v))
                        Y=tensor(Y,P)
                        add(new[v],Y,(-1)**(m-i0))
        for v,(X,Y) in enumerate(zip(old,new)):
            assert X==Y,(a,q,c,rho,beta,target,v)
            tally['signed groups by loss']+=1
            tally['weight comparisons']+=len(set(X)|set(Y))
        tally['sides']+=1
        for fun in (colored,merged,merged_label,singletons):
            fun.cache_clear()
    assert not source_keys,(a,q,c,rho,beta,source_keys)


def tableaux():
    count=0
    for outer in subs((5,4,3,2)):
        for k in range(sum(outer)+1):
            total=0
            for inner in subs(outer):
                if sum(inner)==k:
                    total+=paths(inner,())*paths(outer,inner)
                    if sum(outer)<=10:
                        skew(outer,inner)
            assert total==paths(outer,())
            count+=1
    print('Cut tableau sums',count)


if __name__=='__main__':
    tableaux()
    tally=Counter()
    for c,q,rho,beta in [
          (1,1,(1,),()),(1,1,(2,1),(1,)),(1,2,(3,),()),
          (1,1,(2,2),(1,)),(1,2,(1,1),(1,)),(1,1,(3,1),()),
          (1,1,(2,1),(1,1)),(3,1,(2,),(1,)),(3,1,(1,),(2,1)),
          (3,1,(2,1),()),(3,2,(1,),()),(3,1,(),(2,2)),(5,1,(1,),(2,))]:
        for a in (10,14):
            verify(a,q,c,rho,beta,tally)
    for key,x in sorted(tally.items()):
        print(key,x)
    assert tally['matched source keys'] and tally['column target only']
    assert tally['groups with several merged sites'] and tally['mixed prefactor']

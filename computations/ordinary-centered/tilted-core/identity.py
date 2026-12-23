"""Check the full coefficient (5) by expanding sites and all Weyl factors."""
from collections import Counter
from functools import cache
from itertools import product
from math import factorial, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"exterior-ground"))
from ordinary import monos, shifts, schur, wt


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def label_values(shape):
    return {add(shape,p):e for p,e in shifts(len(shape)) if min(add(shape,p),default=0)>=0}


def active(j,eps,sigma,theta,mask=7):
    # Collect the two tail degrees first, keeping z and every core weight.
    h,v = sum(sigma),sum(theta)
    l,m = len(sigma),len(theta)
    want = {a+b:i*k for a,i in label_values(sigma).items()
            for b,k in label_values(theta).items()}
    zero = (0,)*(l+m)
    allowed = {q for target in want for q in product(*(range(t+1) for t in target))}
    weights = sorted(allowed,key=sum)
    table = {key:Counter() for key in weights}
    table[zero][0,(0,)*j] = 1

    def multiply(target,delta,negative=False):
        # A single variable. Traverse forward for a reciprocal factor.
        for key in (weights if eps==1 and not negative else reversed(weights)):
            new = add(key,target)
            if new not in table:
                continue
            for (n,a),c in table[key].items():
                table[new][n+int(not negative),add(a,delta)] += -c if negative else c
    for tail in weights[1:]:
        u,t = sum(tail[:l]),sum(tail[l:])
        if j+t-u>=0:
            for core in monos(j,j+t-u):
                multiply(tail,core)
    for t in range(l+m):
        if not (mask & (1 if t<l else 2)):
            continue
        for i in range(j):
            multiply(tuple(int(k==t) for k in range(l+m)),
                     tuple((-1 if t<l else 1)*int(k==i) for k in range(j)),True)
    if mask&4:
        for t,u in product(range(l),range(l,l+m)):
            multiply(tuple(int(k in (t,u)) for k in range(l+m)),(0,)*j,True)
    out = Counter()
    for tail,e in want.items():
        for (n,a),c in table[tail].items():
            assert sum(a) == j*n+v-h
            out[n,a] += c*e
    return {k:v for k,v in out.items() if v}


def integrated(j,n,c,delta,extra):
    label = (c,)*(j-len(delta))+tuple(c-i for i in reversed(delta))
    ans = 0
    for shift,sgn in shifts(j):
        target = add(label,shift)
        for (k,alpha),coeff in extra.items():
            if k>n:
                continue
            beta = tuple(sorted((a-b for a,b in zip(target,alpha)),reverse=True))
            assert sum(beta)==j*(n-k)
            ans += sgn*coeff*wt(n-k,j,(-1)**c,beta)
    return ans


def test(b):
    a,s,c = b-1,2,b+2
    stats = [0]*6
    labels = [(),(1,),(2,),(1,1),(3,),(2,1),(1,1,1)]
    for sigma,theta in product(labels,repeat=2):
        count = a-s-len(sigma)-len(theta)
        if count<0 or (sum(sigma)+sum(theta)>3 and not sum(sigma)==sum(theta)==2):
            continue
        e = 6+sum(sigma)-sum(theta)
        tails = [(e-i,i) for i in range(e//2+1) if e-i<c and e-i<=c-max(sigma,default=0)]
        if not tails:
            continue
        for j,n in [(2,a),(3,b)]:
            variants = {m:active(j,(-1)**c,sigma,theta,m) for m in [7,6,5,3]}
            for delta in tails:
                lam = (tuple(c+i for i in theta)+(c,)*count
                      +tuple(c-i for i in reversed(sigma))+tuple(x for x in delta if x))
                assert sum(lam)==a*b
                direct = schur(n,a*b//n,1,lam,{(0,)*len(lam):1})
                value = integrated(j,n,c,delta,variants[7])
                assert value==direct,(j,n,lam,direct,value)
                stats[0] += 1
                stats[1] += int(value!=0)
                stats[2] = max(stats[2],value)
                for i,m in enumerate([6,5,3]):
                    stats[3+i] += int(integrated(j,n,c,delta,variants[m])!=value)
    print(b,(-1)**c,*stats)
    wt.cache_clear()
    return stats


# An independent calculation without weight recursion or Weyl shifts.
# Average symmetric-group characters over S_t wr S_n by outer cycle type.
@cache
def partitions(n,limit):
    if n==0:
        return [()]
    return [(i,)+u for i in range(min(n,limit),0,-1)
            for u in partitions(n-i,i)]


def class_size(rho):
    return factorial(sum(rho))//prod(i**k*factorial(k) for i,k in Counter(rho).items())


@cache
def wreath(n,t):
    out = Counter()
    for rho in partitions(n,n):
        z = Counter({():class_size(rho)})
        for l in rho:
            # A cycle of length l acts by a uniform permutation on
            # one block after l steps, multiplying its cycle lengths by l.
            new = Counter()
            for nu in partitions(t,t):
                part = tuple(l*x for x in nu)
                count = class_size(nu)
                for x,m in z.items():
                    new[tuple(sorted(x+part,reverse=True))] += m*count
            z = new
        # There are (t!)^(n-len(rho)) free internal permutations.
        repeats = factorial(t)**(n-len(rho))
        for x,m in z.items():
            out[x] += m*repeats
    assert sum(out.values())==factorial(n)*factorial(t)**n
    return out


@cache
def mn(beads,cycles):
    # Murnaghan-Nakayama on beta numbers in descending order.
    if not cycles:
        assert beads==tuple(reversed(range(len(beads))))
        return 1
    ans = 0
    for i,num in enumerate(beads):
        q = num-cycles[0]
        if q<0 or q in beads:
            continue
        start = beads[:i]+beads[i+1:]
        shift = sum(x>q for x in beads[i+1:])
        ans += (-1)**shift*mn(tuple(sorted(start+(q,),reverse=True)),cycles[1:])
    return ans


def extra():
    count = positive = 0
    for a,b,s in [(4,6,2),(5,7,2),(5,6,3),(5,7,3)]:
        c,d = b+s,b-a+s
        stats = []
        for sigma,theta in product([(),(1,)],repeat=2):
            free = a-s-len(sigma)-len(theta)
            e = s*d+sum(sigma)-sum(theta)
            delta = tuple(e//s+int(i<e%s) for i in range(s))
            lam = tuple(c+i for i in theta)+(c,)*free+tuple(c-i for i in reversed(sigma))+delta
            assert delta[0]<c and c-max(sigma,default=0)>=delta[0]
            beads = tuple(x+a-1-i for i,x in enumerate(lam))
            for j,n in [(s,a),(d,b)]:
                counts = wreath(n,a*b//n)
                average,rem = divmod(sum(m*mn(beads,t) for t,m in counts.items()),
                                      sum(counts.values()))
                assert rem==0 and average>=0
                computed = integrated(j,n,c,delta,active(j,(-1)**c,sigma,theta))
                assert average==computed
                count += 1
                positive += int(average>0)
                stats.append(average)
        print(a,b,s,*stats)
        wt.cache_clear()
        mn.cache_clear()
    print("independent character checks",count,"positive",positive)


if __name__ == "__main__":
    print("b sign counts positive maximum changes omitting Z/core, X/core, ZX")
    rows = [test(b) for b in (5,6,7)]
    assert all(sum(r[k] for r in rows)>0 for k in (3,4,5))
    print("individual ordinary multiplicities checked",sum(r[0] for r in rows))
    print("a b s and four pairs of multiplicities from wreath characters")
    extra()

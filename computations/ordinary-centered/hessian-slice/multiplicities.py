"""Compare exact mixed multiplicities with the graded normal-space lower bound."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product


@cache
def weights(D,k):
    if k<0:
        return ()
    return tuple(tuple(word.count(i) for i in range(D))
                 for word in combinations_with_replacement(range(D),k))


def sign(p):
    return (-1)**sum(i>j for k,i in enumerate(p) for j in p[k+1:])


def ground(D,cap):
    # All symmetric powers on degree D, cutting off individual letter degrees.
    zero = (0,)*D
    table = [{zero:1}]+[Counter() for n in range(cap)]
    for alpha in weights(D,D):
        for n in range(1,cap+1):
            target = table[n]
            for wt, val in table[n-1].items():
                key = tuple(a+b for a,b in zip(wt,alpha))
                if max(key)<=cap:
                    target[key] += val
    return table


@cache
def active(D,v,remove):
    # One X letter of total degree 0, 1, or 2. There are no Z letters.
    assert 0<=v<=2
    singles = tuple(z for z in weights(D,D+1) if not remove or min(z)==0)
    result = list(combinations_with_replacement(singles,v))
    if v==2:
        result += [(w,) for w in weights(D,D+2)]
    return result


@cache
def profiles(D,v):
    ans = Counter()
    for word in active(D,v,False):
        z = (0,)*D if not word else tuple(map(sum,zip(*word)))
        ans[len(word),z] += 1
    return ans


def mixed(table,D,b,v,delta):
    n = b-3+D
    c = b+2
    top = (c,)*(D-2)+(c-delta[1],c-delta[0])
    assert sum(top)==D*n+v
    ans = 0
    # Weyl alternation and the mixed contraction factor prod_i(1-x_i X).
    for p in permutations(range(D)):
        for l in range(v+1):
            for selected in combinations(range(D),l):
                z = tuple(top[i]+p[i]-i-int(i in selected) for i in range(D))
                for (k,wt), mult in profiles(D,v-l).items():
                    base = tuple(a-e for a,e in zip(z,wt))
                    ans += sign(p)*(-1)**l*mult*table[n-k].get(base,0)
    return ans


@cache
def orbit_count(D,v,r,s,l):
    # Balanced tensor monomials, modulo permuting the D letters.
    # The auxiliary tensor is Sym^r H times Sym^s H.
    if min(r,s)<0:
        return 0
    assert l==0 or D==3
    group = tuple(permutations(range(D)))
    midpoint = (v+r+s)//D+l
    assert D*(midpoint-l)==v+r+s
    count = 0
    for free in active(D,v,True):
        wt = (0,)*D if not free else tuple(map(sum,zip(*free)))
        for a,p in product(weights(D,r),weights(D,l)):
            z = tuple(midpoint+len(free)-wt[i]-a[i]-3*p[i] for i in range(D))
            if min(z)<0:
                continue
            assert sum(z)==s
            def key(perm):
                change = lambda w:tuple(w[i] for i in perm)
                return (tuple(sorted(map(change,free))),change(a),change(z),change(p))
            here = key(range(D))
            if all(here<=key(perm) for perm in group):
                count += 1
    return count


def slice_dim(D,v,delta,l):
    # Jacobi-Trudi for a two-row auxiliary Schur module.
    r,s = delta
    return orbit_count(D,v,r,s,l) - orbit_count(D,v,r+1,s-1,l)


def run():
    widths = [16,28,40,52,64,76]
    tables = {D:ground(D,max(widths)+4) for D in (2,3)}
    cases = pos = 0
    for v in range(3):
        for i in range((6-v)//2+1):
            delta = (6-v-i,i)
            source_bound = slice_dim(2,v,delta,0)
            data = []
            for b in widths:
                if b<24*v+16:
                    continue
                L = (b-4-24*v)//12
                assert L>=1 and b-8*v-4*L>=6
                S = mixed(tables[2],2,b,v,delta)
                T = mixed(tables[3],3,b,v,delta)
                lower = sum(slice_dim(3,v,delta,l) for l in range(L+1))
                copies = 1+(L-1)//3
                assert 0<=S==source_bound and T>=lower>=copies*S
                cases += 1
                pos += int(S>0)
                data.append((b,L,S,lower,T))
            print('v, delta, (b, L, S, jet bound, T):', v,delta,data)
    print('comparisons, positive sources:',cases,pos)


if __name__=='__main__':
    run()

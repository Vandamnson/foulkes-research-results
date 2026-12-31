"""Local signs, exterior coefficients and ordinary labels for determinant cycles."""
from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial


def sign(items):
    return (-1)**sum(x>y for x, y in combinations(items,2))


def check_cancellation(s):
    # All other exterior blocks can be fixed as spectators. We put the
    # old block containing z first, use natural orientations and sort
    # the two output symbols explicitly.
    labels = tuple(range(2*s-1))
    cancellations = 0
    for z in labels:
        coeff = Counter()
        for marker in combinations((x for x in labels if x!=z),s-1):
            old = tuple(x for x in labels if x not in marker)
            new = tuple(sorted((z,*marker)))
            key = tuple(sorted((new,old)))
            coeff[key] += sign((*marker,*old))*sign((z,*marker))*sign((new,old))
        assert coeff and all(c==0 for c in coeff.values())
        cancellations += len(coeff)
    assert 2*cancellations == (2*s-1)*comb(2*s-2,s-1)
    return cancellations


def check_block(s, power):
    labels = tuple(range(2*s))
    pairs = []
    for u in combinations(labels,s):
        v = tuple(x for x in labels if x not in u)
        if u<v:
            pairs.append((u,v))
        if len(pairs)==power:
            break
    assert len(pairs)==power
    symbols = tuple(x for pair in pairs for x in pair)
    valid = {(u,v) for u,v in combinations(sorted(symbols),2) if set(u).isdisjoint(v)}
    assert len(set(symbols))==2*power and valid==set(pairs)
    # The order of the factors contributes both the signs of the
    # alternating letter tensors and the final exterior sorting sign.
    coeff = 0
    for terms in permutations(pairs):
        c = sign(tuple(y for pair in terms for y in pair))
        for u,v in terms:
            c *= sign((*u,*v))
        coeff += c
    assert abs(coeff)==factorial(power)
    return coeff


def check_lift(s,h,d=0):
    assert s>=3 and s%2 and h%2==0 and h>s
    q = s*h+s-1
    a = q-s
    assert 0<=d<=h-s
    prim = [s-1+d]*(s-1) + [s-1]*(q-s+1)
    extras = []
    for i in range(s,h-d):
        args = (*range(1,s),i)
        extras.append(args)
        for k in args:
            prim[k-1] += 1
    assert len(extras)==len(set(extras))==h-s-d
    assert (s-1)*(h+1)+d+len(extras)==a
    assert prim==sorted(prim,reverse=True)
    sigma = tuple(sum(x>=l for x in prim) for l in range(1,max(prim)+1))
    assert sigma==(q,)*(s-1)+(h-1-d,)+(s-1,)*(h-s-1)
    assert sum(sigma)==s*a-(s-1)-d
    lam = (2*s*h-1-d,) + (q,)*(a-1-len(sigma))+tuple(q-x for x in reversed(sigma))
    assert len(lam)==a and lam[1]==q and sum(lam)==a*(a+1)
    assert lam==tuple(sorted(lam,reverse=True))
    assert 2*s+2<q
    if d == 0:
        assert (2*s+2)*(a-s-len(sigma)+1)>=sum(sigma)+q
    assert (q-1)*(a-s-d-len(sigma)+1)>=sum(sigma)+q
    assert (s+2)*(q-1)-sum(sigma)-q==s*h+s*s+s-4+d
    assert (s*a)//(q+1)==s-1
    return tuple(x for x in lam if x)


def main():
    for s in (3,5,7,9):
        cancels = check_cancellation(s)
        low = check_block(s,s-1)
        high = check_block(s,s) if s<=7 else None
        print('odd threshold',s,'canceled pairs',cancels,'block coefficients',low,high)
        if high is not None:
            h = s+1
            q = s*(h+1)
            assert (s+1)*q//(q+1)==s
            print('even threshold',s+1,'dimension',q,'embedded power',s)
    print('first partition',check_lift(3,4))
    checked = 0
    for s in range(3,32,2):
        for h in range(s+1,s+22,2):
            for d in range(h-s+1):
                check_lift(s,h,d)
                checked += 1
    print('ordinary label and lift capacity tests',checked)


if __name__=='__main__':
    main()

"""Permutation orbits, weight balancing, and detection of the assigned copies."""
from itertools import combinations_with_replacement, permutations
from collections import Counter
from math import comb


def weights(d,n):
    for word in combinations_with_replacement(range(d),n):
        yield tuple(word.count(i) for i in range(d))


def tags(d):
    return ([tuple(d*int(j==i) for j in range(d)) for i in range(d)],
            [tuple((d-1)*int(j==i)+int(j==(i+1)%d) for j in range(d))
             for i in range(d)])


def tag(d,eta,A,R,s,k):
    P,T = tags(d)
    assert sum(eta)==d*(k+s) and max(eta)<=s*(k+d)
    vec = [a+sum(z[i] for z in A) for i,a in enumerate(eta)]
    t = []
    last = 0
    for i,v in enumerate(vec):
        top = R+(i+1)*d
        last = top-(top-v-last)%d
        t.append(last)
    assert t[-1]%d==0
    lam = (s*(k+d)+2*d*R+d**3+d-1)//d*d
    counts = Counter(A)
    for i in range(d):
        div,rem = divmod(lam-vec[i]-(d-1)*t[i]-t[i-1],d)
        assert rem==0 and div>=0
        counts[P[i]] += div
        counts[T[i]] += t[i]
    assert sum(counts.values())==lam-k-s<=d*(k+2*R+2*d*d)
    for i in range(d):
        assert eta[i]+sum(v*z[i] for z,v in counts.items())==lam
    return counts


def act(counts,p):
    return {tuple(z[i] for i in p):v for z,v in counts.items() if v}


def test(s,d,R,k):
    P,T = tags(d)
    free = [z for z in weights(d,d)
            if z.count(0)>=2 and z not in P+T]
    assert len(free)==comb(2*d-1,d)-1-d*d-d
    # Simulate different monomial coefficients with varying old weights.
    etas = list(weights(s,s*(k+d)))
    seen = set()
    cases = 0
    for n in range(R+1):
        for i,A in enumerate(combinations_with_replacement(free,n)):
            eta = etas[i%len(etas)]+(k,)*(d-s)
            counts = tag(d,eta,A,R,s,k)
            for r in range(2):
                sample = counts.copy()
                for z in P:
                    sample[z]+=r
                survivors = 0
                for p in permutations(range(d)):
                    result = act(sample,p)
                    if all(R+j*d<result.get(z,0)<=R+(j+1)*d for j,z in enumerate(T)):
                        assert p==tuple(range(d))
                        survivors += 1
                        key = tuple(sorted(result.items()))
                        assert key not in seen
                        seen.add(key)
                assert survivors==1
                cases+=1
    print('s, d, free variables, R, disjoint orbit representatives:',
          s,d,len(free),R,cases)


def two(d):
    P,_ = tags(d)
    new = {P[i]:1 for i in range(2,d)}
    perms = list(permutations(range(d)))
    keep = [p for p in perms if act(new,p)==new]
    assert all(set(p[:2])=={0,1} for p in keep)
    assert len(keep)*comb(d,2)==len(perms)
    print('two rows, dimension, stabilizer size:', d,len(keep))


if __name__=='__main__':
    for d in range(3,8):
        two(d)
    test(3,4,3,4)
    test(3,5,1,2)
    test(4,5,1,0)

"""Check finite prefix corrections and the bound for repeated pure powers."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(1099)


def blocks():
    count = residues = cases = 0
    for n, r in product(range(2, 19), [17, 18, 19, 32, 55, 100]):
        R = 100*(n+r)
        for _ in range(35):
            cuts = [0]+[i for i in range(1,n) if rng.randrange(2)]+[n]
            Q = [R**25]
            for i in range(len(cuts)-2):
                Q.append(Q[-1]+Q[-1]//rng.randint(1,5*n))
            Q.reverse()
            z = [j for j,(i,k) in enumerate(zip(cuts,cuts[1:])) for _ in range(k-i)]
            q = [Q[i] for i in z]
            lam = [100*n*q[i] for i in range(n)]
            lam[0] += (-sum(lam))%r
            sigma = [l-t+rng.randint(-1,1)*(t//R**22//2) for l,t in zip(lam,q)]
            for h,k in zip(cuts,cuts[1:]):
                sigma[h:k] = sorted(sigma[h:k], reverse=True)
            sigma[0] += (-sum(sigma))%r
            assert list(reversed(sorted(sigma))) == sigma
            assert all(R**22*abs(l-x-t) <= t for x,t,l in zip(sigma,q,lam))
            assert all(lam[i-1]-lam[i]>=4*q[i-1] for i in cuts[1:-1])
            current = sigma
            for j in range(len(Q)-1,-1,-1):
                e,h = cuts[j:j+2]
                new = [x+Q[j] for x in sigma[:e]]+lam[e:]
                if e:
                    v = (-sum(new))%r
                    residues += v>0
                    new[0] += v
                assert new == sorted(new, reverse=True)
                assert new[h:]==current[h:]
                changes = [x-y for x,y in zip(new[:h],current[:h])]
                assert min(changes)>0 and sum(changes)%r == 0
                d = sum(changes)//r
                ell = r*d - min(changes)*h
                assert d*20*n*r >= Q[j]
                assert ell*R**22 <= 4*n*Q[j]
                assert d >= ((16*(r+h))**16+h)*(ell+1)
                current = new
                count += 1
            assert current == lam
            cases += 1
    print("Examples, prefix steps, nonzero adjustments", cases, count, residues)


def atoms(n, r):
    if n == 1:
        yield (r,)
    else:
        for t in range(r+1):
            for y in atoms(n-1, r-t):
                yield (t,)+y


def repeated():
    count = edges = 0
    for n in range(2, 6):
        for r in range(2, 7):
            A = list(atoms(n, r))
            for _ in range(12):
                B = Counter({x: rng.randint(1,9) if max(x)<r else rng.randint(10,10**6)
                             for x in A})
                w = [sum(t*x[i] for x,t in B.items()) for i in range(n)]
                m = n+1
                K = min(F(w[i]+m,t) for x,t in B.items() if t and max(x)<r
                        for i in range(n) if x[i])
                trace = F()
                for i in range(n):
                    for j in range(i+1,n):
                        for x, t in B.items():
                            if not (t and x[j]):
                                continue
                            y = list(x)
                            y[j] -= 1
                            y[i] += 1
                            u = B[tuple(y)]
                            assert max(x)<r or max(y)<r
                            trace += F(t*(u+1)*(x[i]+1)*x[j],(w[i]+m)*(w[j]+m))
                            edges += 1
                assert trace <= n*n*(r+1)**2*(2/K+F(1,m))
                count += 1
    print("Repeated-power lists and root moves", count, edges)


if __name__ == "__main__":
    blocks()
    repeated()

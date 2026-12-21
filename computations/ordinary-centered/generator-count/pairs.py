"""Check the choices in Lemma 3 with exact counts of unused pairs."""
from collections import Counter
from itertools import accumulate
from math import factorial
from random import Random

assert __debug__


def counts():
    cases = 0
    for n in (4, 5, 6, 8, 10):
        for d in (16, 17, 24, 27):
            for u in (14, 21):
                # Start with occupied pairs, concentrated close to the mean.
                blocked = {(d+(j % 3)-1, 1+j//3) for j in range(2*n)}
                total = n*d+n//3
                choices = Counter({(0, 0): 1})
                for i in range((total+2*n-1)//(2*n), 2*total//n+1):
                    # Add all allowed pairs of a fixed degree at once.
                    size = sum((i, k) not in blocked for k in range(1, u+1))
                    ways = [1]
                    for j in range(1, min(n, size)+1):
                        ways.append(ways[-1]*(size+1-j)//j)
                    prev = list(choices.items())
                    for (length, mass), value in prev:
                        for j in range(1, min(len(ways), n-length+1)):
                            if mass+i*j <= total:
                                choices[length+j, mass+i*j] += value*ways[j]
                actual = choices[n, total]
                assert actual*factorial(n)*(32*n)**(n-1) >= (u*total)**(n-1)
                cases += 1
    print("unordered counts at a fixed degree sum", cases)


def example():
    rng = Random(24539)
    cases = 0
    for n in (32, 48, 64, 83, 120, 160):
        for _ in range(40):
            total = n*rng.randrange(40, 100)+rng.randrange(n)
            u = 4*n
            old = {(rng.randint(1, 110), rng.randint(1, u)) for j in range(4*n)}
            used = set(old)
            new = []
            dev = 0
            for i in range(n-2):
                side = 1 if dev <= 0 else -1
                available = []
                for w in range((7*total+8*n-1)//(8*n), 9*total//(8*n)+1):
                    if (n*w-total)*side >= 0:
                        available.extend((w,k) for k in range(1,u+1) if (w,k) not in used)
                assert len(available)*32*n >= u*total
                pair = rng.choice(available)
                dev += n*pair[0]-total
                assert 8*abs(dev) <= total
                used.add(pair)
                new.append(pair)
            available = []
            for w in range((7*total+8*n-1)//(8*n), 9*total//(8*n)+1):
                v = total-sum(p[0] for p in new)-w
                if w != v:
                    available.extend(((w,k),(v,k)) for k in range(1,u+1)
                                     if (w,k) not in used and (v,k) not in used)
            assert 32*n*len(available) >= u*total
            new.extend(rng.choice(available))
            assert len(set(new)) == n and not set(new).intersection(old)
            assert all(total <= 2*n*i <= 4*total for i,k in new)
            assert sum(i for i,k in new) == total
            # Test the ordered product inclusion with random input rows.
            cuts = [0]+sorted(rng.sample(range(1, total+2), n//10-1))+[total+2]
            rows = [v-u for u,v in zip(cuts,cuts[1:])]
            out = [2]+[i for i,k in new]
            assert all(x >= y for x,y in zip(accumulate(sorted(rows, reverse=True)),
                                              accumulate(sorted(out, reverse=True))))
            cases += 1
    print("disjoint assignments and prefix comparisons", cases)


def costs():
    # Use scaled integers for the elementary room inequalities.
    cases = 0
    for a in (10**10, 10**12):
        for L in (10, 20, 40, 80):
            B = a*a//(L*L)
            for s in (2, 3, 4, 5):
                P = B//(10**s)
                m = (24*a*P+B-1)//B
                assert m*(B//2) >= 3*P*(2*a)
                assert 3*P > 2*P+a*3 and B//4-2*P >= 2
                cases += 1
    print("deletion and partition budget inequalities", cases)


if __name__ == "__main__":
    counts()
    example()
    costs()

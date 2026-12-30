"""Cost inequalities and the common transfer schedule in Sections 5 and 7."""
from math import prod
from random import Random

rng = Random(711)
cases = 0
for g in range(3, 31):
    for m in range(18):
        for lost in range(1, g+1):
            for hits in range(lost+1):
                allowed = 2*m + lost - hits
                needed = 2*(max(0, m-hits) + (g-1)*hits + lost)
                assert needed > allowed
                cases += 1
        for paid in range(1, m+1):
            assert m-paid+paid//2 < m
print('wrong receiver inequalities', cases)

counts = [0,0,0]
for g in range(3, 26):
    for _ in range(80):
        s = rng.randint(2*g+5, 5*g+10)
        k = rng.randint(2*g+2, s+2*g+2)
        h = s-k+2*g+2
        high = rng.randrange(30)
        low = rng.randrange(15)
        free = rng.randrange(10)
        a = s+(2*g+1)+high+low+free
        b = a+g
        K = high+k
        D = b-K
        assert D-g+1 == h+low+free
        marks = [set(rng.sample(range(s), s-h)) for i in range(g)]
        m = [sum(j in q for q in marks) for j in range(s)]
        degrees = [rng.randrange(x, g+4) for x in m]
        for j, (e, c) in enumerate(zip(degrees, m)):
            d = e-c
            assert D+d-(g-c) == D-g+e
            counts[0] += 1
        target = [h]*g
        for j in range(free+low):
            donor = D + int(j >= free)
            for i in range(g):
                assert donor > target[i]
                donor -= 1
                target[i] += 1
                counts[1] += 1
        assert set(target) == {D-g+1}
        for i in range(g):
            for _ in range(2):
                assert D > target[i]
                target[i] += 1
                counts[2] += 1
        assert set(target) == {D-g+3}
print('internal degree checks and strict common and private donations', *counts)


def falling(b, j):
    return prod(range(b-j+1,b+1))


obs = 0
for g in range(3, 16):
    for k in range(1, 30):
        b = k+g+3
        for e in range(k+1):
            for m in range(min(g,e)+1):
                assert falling(b,g)*falling(b-g,k-e) == falling(b,k-e+m)*falling(b-k+e-m,g-m)
                obs += 1
print('falling factorial identities', obs)

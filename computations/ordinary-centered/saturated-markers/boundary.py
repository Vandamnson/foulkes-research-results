"""Necessary numerical conditions for Sections 8-10, no partition enumeration."""
from collections import Counter
from itertools import product

assert __debug__

count = Counter()
for a in range(5, 129):
    v = a-1
    for s in range(3, a-1):
        for w in range(s, a-1):
            N = a-w
            if a+s+w-1 < 2*(a-1):
                continue
            assert N <= s+1
            count["potential"] += 1
            if s*(N-1) >= a+s:
                assert N >= 4 and w >= 4
                assert s+w <= 2*v-6 and s+w < v+w-2
                count["residual"] += 1
            # It suffices to use the smallest possible count w' above w.
            if N <= 3:
                continue
            u = w+1
            assert s <= w <= a-4
            count["above"] += 1
            for c, miss in product([0, 1], repeat=2):
                if miss > c:
                    continue
                total = v+s+w+c
                x = total-(v-1+miss)
                assert x == s+w+1+c-miss
                assert x <= 2*v-4 and x < v+u-2+c-miss
                if miss == 0:
                    y = total-v
                    assert y < x
                count["single"] += 1
            required = 2*(v-1)+u-2
            available = v+s+w
            assert available <= required
            if required == available:
                assert s == w == a-4 and u == a-3
                assert u >= 4 and 2 < v-1
                count["double"] += 1
print("5 <= a <= 128")
for key, number in sorted(count.items()):
    print(key, number)

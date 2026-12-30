"""Independent weight orbit extraction for both ternary plethysms."""
from itertools import combinations_with_replacement, permutations
from collections import Counter


def highest(weights, shape):
    ans = 0
    for p in permutations(range(3)):
        inv = sum(x > y for i,x in enumerate(p) for y in p[i+1:])
        ans += (-1)**inv*weights[tuple(l-i+p[i] for i,l in enumerate(shape))]
    return ans


def source(b):
    weights = [(i,j,b-i-j) for i in range(b+1) for j in range(b-i+1)]
    return Counter(tuple(map(sum,zip(A,B,C))) for A,B,C in combinations_with_replacement(weights,3))


def target(B):
    ans = [Counter() for _ in range(B+1)]
    ans[0][0,0,0] = 1
    for x in range(4):
        for y in range(4-x):
            z = 3-x-y
            for d in range(1,B+1):
                for (a,b,c), k in ans[d-1].items():
                    ans[d][a+x,b+y,c+z] += k
    return ans


def predict(b,B,C):
    delta = C%2
    c = b-C-2*delta
    q = B-C-3*delta
    if min(q,c) < 0:
        return 0
    L = max(0,(q-c+1)//2)
    d = q-6*L
    return sum((d-3*i)%2 == 0 for i in range(d//3+1))


def main():
    tgt = target(42)
    for b in range(3,16):
        src = source(b)
        ct = 0
        for C in range(b+1):
            for B in range(C,(3*b-C)//2+1):
                shape = (3*b-B-C,B,C)
                A = highest(src,shape)
                H = highest(tgt[b],shape)
                assert A == predict(b,B,C) <= H, (b,shape,A,H)
                ct += bool(A)
        print('b', b, 'nonzero sources', ct)
    assert highest(tgt[5], (6,6,3)) == 1
    for q in range(1,11):
        assert highest(tgt[4*q+2],(6*q+2,6*q+2,2)) == 1
    print('verified target multiplicity one in the exceptional case and first ten shifts')


if __name__ == '__main__':
    main()

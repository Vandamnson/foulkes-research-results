"""Coverage by the four cubic tests and descent by two splits."""
from itertools import combinations
from collections import Counter


def covered(p):
    p = list(p)
    for k in range(4):
        target = [2]*(3+k)+[1]*(6-2*k)
        if len(p) >= len(target) and all(x >= y for x, y in zip(p, target)):
            return True
    return False


def prof(h):
    return (2,)*h+(1,)*(20-2*h)


def verify():
    for s in range(26):
        for h in range(s+1):
            p = (2,)*h+(1,)*(s-h)
            assert covered(p) == (h >= 3 and s+h >= 12)
    for h in range(7, 11):
        p = prof(h)
        tests = Counter()
        for k in (3, 4):
            for I in combinations(range(len(p)+4), k):
                r = [x for i, x in enumerate(p) if i not in I]
                assert covered(r)
                tests[k] += 1
        print(h, "doubles: three-sets", tests[3], "four-sets", tests[4])
    dead = set(range(7, 11))
    for h in range(6, 2, -1):
        base = prof(h+2)
        assert base[:2] == (2, 2) and covered(base[2:])
        assert h+1 in dead and h+2 in dead
        assert base[1:]+(1, 1) == prof(h+1)
        assert base[2:]+(1,)*4 == prof(h)
        dead.add(h)
    for s in range(3, 40):
        for h in range(3, s+1):
            if h+s >= 20:
                k = min(h, 10)
                assert k in dead and s >= len(prof(k))
            elif h+s >= 16 and h > 4:
                assert covered((2,)*(h-2)+(1,)*(s-h))
    print("forbidden doubles at cost 20", sorted(dead))


if __name__ == "__main__":
    verify()

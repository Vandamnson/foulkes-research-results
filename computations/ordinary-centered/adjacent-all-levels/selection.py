"""Finite tests for Sections 4-8, with odd-height edge configurations."""
from itertools import combinations, product
from random import Random

assert __debug__


def chains():
    checks = 0
    for t in range(1,6):
        for u in product((2,3), repeat=t):
            for occupied in product((0,1),repeat=t):
                pos = [i for i,b in enumerate(occupied) if b]
                p = len(pos)
                for b0 in range(7):
                    initial = [d-x for d,x in zip(u,occupied)]
                    for L in range(1,min(sum(initial),p+b0-1,7)+1):
                        avail = initial.copy()
                        r = min(L,max(0,p-1))
                        edges = list(zip(pos[:r], pos[1:r+1]))
                        assert b0 >= L-r
                        for _,i in edges:
                            avail[i] -= 1
                        unused = [i for i,k in enumerate(avail) for _ in range(k)]
                        edges += [(-1,i) for i in unused[:L-r]]
                        assert len(edges) == L
                        for switched in range(1,1 << L):
                            count = list(occupied)
                            for n,(i,k) in enumerate(edges):
                                if (switched >> n)&1:
                                    if i >= 0:
                                        count[i] -= 1
                                    count[k] += 1
                            assert sum(count)>p or max(count)>1
                            checks += 1
    return checks


def deficient(M,a):
    for x in range(a):
        if all(x not in b for b in M):
            return {x}
    left = set(range(a))
    while left:
        J = {min(left)}
        while True:
            neighbours = [b for b in M if b & J]
            nxt = J.union(*neighbours)
            if len(nxt) == len(J):
                break
            J = nxt
        if len(neighbours) < len(J):
            return set(sorted(J)[:len(neighbours)+1])
        left -= J
    raise AssertionError("not deficient")


def incidence():
    # Enumerate all labelled incidence patterns up to ordering of the sites.
    count = 0
    nontrivial = 0
    for a in range(2,6):
        choices = [set(i for i in range(a) if mask >> i & 1)
                   for mask in range(1,1 << a)]
        for m in range(a):
            for M in combinations(choices,m):
                J = deficient(M,a)
                assert sum(bool(X & J) for X in M) < len(J)
                assert len(J) <= max(1,sum(map(len,M))-a+2)
                count += 1
                nontrivial += len(J) > 1
    return count, nontrivial


def bounds():
    count = 0
    for S in range(4,129):
        for H in {1,S}:
            B = S+H
            a = 4*S+18
            q = a+H+1
            assert 2*a-20-B >= a+B-2
            for w in range(2,S-1):
                U = S-w+2
                for j in range(2,S-w+1):
                    D = min(2*U,2*j+2*((U+1)//2))
                    ell = q-D
                    assert B+w+D <= a
                    assert H+1+B < ell
                    assert (ell+j-1)//j+D+H < ell
                    # Largest possible number of odd parts of a composition.
                    h = U-j
                    odd = min(h,j)-((h-min(h,j))%2)
                    assert D-h >= 2*j+odd and (D-h-odd) % 2 == 0
                    count += 1
    return count


def extract():
    # Model symbols by their V sets and the number of missing A letters.
    # Some incidence patterns have no obligation to be actual highest types.
    rand = Random(704)
    checks = compulsory = different = 0
    for S in range(4,29):
        H = S
        a = 4*S+19
        letters = set(range(a))
        for trial in range(100):
            w = rand.randint(2,S-2)
            j = rand.randint(2,S-w)
            U = S-w+2
            D = min(2*U,2*j+2*((U+1)//2))
            old_count = a-j-w
            F = S if trial%2 else rand.randint(0,S)
            path = [i % a for i in range(old_count+F)]
            rand.shuffle(path)
            # Use the first F pairs (disjoint except for wrapped entries).
            if trial%2:
                path = [i % a for i in range(old_count+F)]
            M = [set(path[2*i:2*i+2]) for i in range(F)]
            M.extend([{b} for b in path[2*F:]])
            assert len(M) == old_count
            J = deficient(M,a)
            assert len(J) <= U-j and sum(bool(J & b) for b in M) < len(J)
            compulsory += len(J)>1
            large = []
            for b in range(w):
                miss = H if b == 0 else 0
                large.append((miss,set(rand.sample(range(a),rand.randint(miss+2,a)))))
            R = [set() for _ in range(j)]
            R[0] = set(rand.sample(sorted(letters-J),S-F))
            sizes = [0]*j
            for x in sorted(J):
                i = rand.randrange(j)
                sizes[i] += 1
                R[i].add(x)
            c = [2+t%2 for t in sizes]
            c[-1] += D-len(J)-sum(c)
            assert min(c)>=2 and all((n+t)%2==0 for n,t in zip(c,sizes))
            used = J.union(*R)
            for b in M:
                used.update(sorted(b-J)[:len(b)-1])
            for miss,X in large:
                used.update(sorted(X-J)[:miss+1])
            allowed = sorted(letters-used)
            assert len(allowed)>=sum(c)
            cuts = []
            for n in c:
                cuts.append(set(allowed[:n]))
                allowed = allowed[n:]
            whole = set().union(*cuts)
            assert len(whole | J) == D
            for b in M:
                assert len(b & whole)<=1
            for miss,X in large:
                assert not (X & whole) or len(X-(whole | J))>miss
            different += any(X & whole for miss,X in large)
            for i,block in enumerate(cuts):
                new = R[i] | block
                assert new & whole == block
                assert new not in M
                delay = len(R[i]-J)
                assert (delay,new) not in large
            # Direction sum (14) divided by (j-1)!.
            scalar = sum((j-1)**(n+t) for n,t in zip(c,sizes))
            assert scalar > 0
            for p in range(1,j+1):
                assert sum(sorted(c)[:p])>p
            checks += 1
    return checks,compulsory,different


if __name__ == "__main__":
    print("nonempty switches checked", chains())
    print("incidence patterns, including non-singleton J", *incidence())
    print("parameter triples with endpoint H", bounds())
    print("outputs, non-singleton J, C meeting large sites", *extract())

"""Constants in the adjacent-layer proof and finite profile matchings."""
from itertools import combinations_with_replacement
from random import Random
from collections import Counter

assert __debug__


def constants(H,B,m):
    s = H+1
    W,U = m+1,m+2
    n = 4*(B+U)
    D = 10*n
    K,J = 4*D,32*D
    R = 2*(s+1)
    Db = 4*J+6*U*R+2*B+6*U
    Ds = Db+U*R+12*U
    q = 10*Ds
    assert q == 51220*B+(140*s+51520)*(m+2)
    # Test at the first odd value of a.
    a = q-s
    if a%2==0:
        a += 1
        q += 1
    return n,D,K,J,R,Db,Ds,q,a


def margins():
    rng = Random(51220)
    trials = 0
    for trial in range(50000):
        m = rng.choice((1,2,3,rng.randint(4,1000000)))
        H = rng.choice((1,2,3,rng.randint(4,1000000)))
        B = rng.choice((2*H,2*H+1,2*H+rng.randint(2,100000)))
        s = H+1
        W,U = m+1,m+2
        n,D,K,J,R,Db,Ds,q,a = constants(H,B,m)
        e = m*(a+1)-B
        assert a>39*J and e>2*J+B+2 and e>3*K+1
        assert (e+B)//2+J+1<e and 2*(a-J)-B>a+1
        assert J>B+2*K and a>2*B+4*K
        # Bound in the all-large allocation.
        assert q>35*U*R and q>=2*W*R and q-Ds>W*R+s
        assert Db-R*5*U-4*(J+W)-B>W*R+s
        assert s<s+3<R
        t = a-B-J-W-2*U*(R+4)
        assert t>=q-Ds and 10*t>=9*q and t*t>Ds*(t+6*a)
        assert (q-Ds+1)//2+Ds+s<q-Ds
        # Promotion and the intersection with the middle.
        d_promote = 4*J+2*B+8*m+2
        assert d_promote<=Db and 4+s+2*B+8*m+2<D
        assert s+2*D<3*D<q-d_promote
        assert s+2*D+(q-d_promote+J-1)//J<q-d_promote
        assert 3*n//2>=2*(2*m+1)
        for d in (4*n,D):
            cap = s+K+n-d
            assert cap>3*D and H+d+(cap+n-1)//n<cap
            assert H+d<3*D
            assert 3*n+B<=d<=2*n+8*n
            assert 2*n+2+B<=d-B and 2*n+2+18*(n-B-2)>d
        # Choices of fresh tags, polarization and endpoint separation.
        assert J+D-B-20*D-2*B>D
        assert 2*B+20*(B+D)<J
        assert 3*B+m+20*(B+D)<24*D<J-n-B
        assert K-(B+D)-B-m>D+H
        trials += 1
    print("Width settings",trials)


def matching(m):
    H,B = 1,2
    n,D,K,J,R,Db,Ds,q,a = constants(H,B,m)
    size = 2*m+1
    first = 4*((4*J+2*B+3)//4)
    choices = {("promote",0):tuple(first+4*i for i in range(size))}
    counts = 0
    for j in range(J+1,J+1+8*size):
        p = j-n
        r = 1 if p%2 else 2
        block = (p+4*n-r+4*size-1)//(4*size)
        start = 4*size*block+r
        opts = tuple(start+4*i for i in range(size))
        assert all(x%4==r and 4*n<=x-p<=D and (x-p)%2==0 for x in opts)
        choices["middle",start] = opts
        counts += 1
    # Use small subgraphs that allow the appended sizes of either family
    # to occur in ordinary input multisets of the other family.
    universe = sorted(set(x for group in choices.values() for x in group))
    assert len(universe)==len(choices)*size
    universe = universe[:10]+universe[-8:] if len(universe)>18 else universe
    graph = {}
    for key,opts in choices.items():
        for h in range(m+1):
            for Q in combinations_with_replacement(universe,h):
                graph[key,Q] = [tuple(sorted(Q+(x,))) for x in opts if x not in Q]
    right = Counter(y for row in graph.values() for y in row)
    assert min(map(len,graph.values()))>=m+1>=max(right.values())
    owners = {}
    def augment(k,visited):
        for y in graph[k]:
            if y in visited:
                continue
            visited.add(y)
            if y not in owners or augment(owners[y],visited):
                owners[y] = k
                return True
        return False
    for k in graph:
        assert augment(k,set())
    assert len(owners)==len(graph)
    return counts,len(graph),sum(right.values())


if __name__=="__main__":
    margins()
    print("Blocks selected, keys matched, edges",tuple(map(sum,zip(*(matching(m) for m in (1,2,3,4))))))

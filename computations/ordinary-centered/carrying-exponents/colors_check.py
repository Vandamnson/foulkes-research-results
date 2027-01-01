"""Finite checks of Stages.md and Orbits.md. Python 3, no dependencies."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product
from math import factorial, isqrt, prod
from random import Random


@lru_cache(None)
def parts(n, r, cap):
    if not r:
        return ((),) if n == 0 else ()
    return tuple((j,) + tail
                 for j in range((n+r-1)//r, min(n, cap)+1)
                 for tail in parts(n-j, r-1, j))


@lru_cache(None)
def horizontal_predecessors(mu):
    return tuple(product(*(range(a, b+1) for a, b in zip(mu[1:]+(0,), mu))))


@lru_cache(None)
def skew_weight(lam, mu, wt):
    """Chains of horizontal strips from mu to lam."""
    if any(x < 0 for x in wt) or any(x < y for x, y in zip(lam, mu)):
        return 0
    if not wt:
        return int(lam == mu)
    return sum(skew_weight(prev, mu, wt[:-1])
               for prev in horizontal_predecessors(lam) if sum(prev) == sum(lam)-wt[-1])


def sign(p):
    return (-1)**sum(i > j for r, i in enumerate(p) for j in p[r+1:])


def cas(t):
    return sum(x*(x+len(t)-1-2*i) for i, x in enumerate(t))


def casimir_check():
    count = 0
    for r in range(1, 5):
        perms = [(p, sign(p)) for p in permutations(range(r))]
        for n in range(1, 11):
            for lam in parts(n, r, n):
                for mu in product(*(range(x+1) for x in lam)):
                    if mu != tuple(sorted(mu, reverse=True)):
                        continue
                    for rho in parts(n-sum(mu), r, n):
                        # Weyl numerator gives the LR coefficient.
                        lr = sum(s*skew_weight(lam, mu, tuple(x-i+p[i]
                                     for i, x in enumerate(rho))) for p, s in perms)
                        assert lr >= 0
                        if not lr:
                            continue
                        assert sum(x*x for x in rho) >= sum((x-y)**2 for x,y in zip(lam, mu))
                        for N in (2, 3, 8, 31):
                            lhs = N*cas(mu)+(N-1)*N*cas(rho)-(N-1)*cas(lam)
                            rhs = sum((N*x-(N-1)*y)**2 for x,y in zip(mu, lam))
                            assert lhs >= rhs
                            count += 1
    print("Casimir inequalities on positive LR triples", count)


def determinant(mat):
    if not mat:
        return 1
    if len(mat) == 1:
        return mat[0][0]
    out = 0
    for i, x in enumerate(mat[0]):
        if x:
            out += (-1)**i*x*determinant(tuple(row[:i]+row[i+1:] for row in mat[1:]))
    return out


@lru_cache(None)
def h(k, cycles):
    if k < 0:
        return 0
    values = [1]+[0]*k
    for c in cycles:
        for i in range(c, k+1):
            values[i] += values[i-c]
    return values[k]


@lru_cache(None)
def schur(lam, mu, cycles):
    mu = mu+(0,)*(len(lam)-len(mu))
    return determinant(tuple(tuple(h(x-y+j-i, cycles) for j,y in enumerate(mu))
                             for i,x in enumerate(lam)))


@lru_cache(None)
def cycle_weights(blocks):
    if not blocks:
        return (((), Fraction(1)),)
    b = blocks[0]
    out = Counter()
    for row in parts(b, b, b):
        row = tuple(u for u in row if u)
        v = Fraction(1, prod(row)*prod(factorial(x) for x in Counter(row).values()))
        for rem, mult in cycle_weights(blocks[1:]):
            out[tuple(sorted(row+rem, reverse=True))] += v*mult
    assert sum(out.values()) == 1
    return tuple(out.items())


@lru_cache(None)
def refinements(blocks, d):
    if not blocks:
        return ((),) if d == 0 else ()
    b = blocks[0]
    return tuple(tuple(sorted(tuple(Counter(row).values())+tail, reverse=True))
                 for i in range(d+1) for row in parts(i, b, d)
                 for tail in refinements(blocks[1:], d-i))


@lru_cache(None)
def invariant(lam, mu, blocks, twist):
    val = sum(schur(lam, mu, cyc)*co*twist**(sum(cyc)-len(cyc))
              for cyc, co in cycle_weights(blocks))
    assert val.denominator == 1 and val >= 0
    return int(val)


def orbit_check():
    count = terminal = 0
    for m in range(1, 8):
        cases = {(m,), (1,)*m, (m//2, m-m//2) if m > 1 else (1,)}
        for blocks in cases:
            for lam, mu in (((2,1),()), ((3,2,1),(2,1)), ((4,2),(2,1)), ((2,),(2,))):
                for d in range(6):
                    q = 11
                    for cyc, _ in cycle_weights(blocks):
                        assert schur((q,)+lam,(q-d,)+mu,cyc) == h(d,cyc)*schur(lam,mu,cyc)
                    for twist in (1,-1):
                        old = sum(invariant(lam,mu,small,twist)
                                  for small in refinements(blocks,d))
                        new = invariant((q,)+lam,(q-d,)+mu,blocks,twist)
                        assert old == new
                        count += 1
        for lam in ((),(2,),(1,1),(3,1),(2,1,1)):
            if len(lam)>m:
                continue
            for q in range(4, 10):
                for cyc, _ in cycle_weights((m,)):
                    lhs = schur((q,)+lam,(),cyc+(1,))
                    rhs = 0
                    row = lam+(0,)*(m-len(lam))
                    for theta in product(*(range(lo,hi+1)
                                     for lo,hi in zip(row,(q,)+row[:-1]))):
                        rhs += schur(tuple(x for x in theta if x),(),cyc)
                    assert lhs == rhs
                    for d in range(q-row[0]+1):
                        small = sum(schur(theta,(),cyc)
                            for theta in parts(sum(lam)+d,m,q)
                            if all(lo<=v<=hi for lo,v,hi in zip(row,theta,(q,)+row[:-1])))
                        assert small == schur(lam,(),cyc)*h(d,cyc)
                        terminal += 1
    print("Skew separation and exact color orbit equalities", count)
    print("Terminal branching and Pieri characters", terminal)


def grid_check():
    checked = 0
    for t in range(2, 101):
        for J in range(1, 12):
            M = 2**J
            for k in range(J):
                c = 2**k
                d, r = divmod(t*c, M)
                num = d*(d-1)*(M-r) + r*d*(d+1)
                assert num*M <= c*c*t*(t-1)
                assert num*M >= (c*c*t*(t-1) - c*M*t)
                checked += 1
    print("Exact stratified grid covariance bounds", checked)


def scalar_cost(data):
    return sum(i*n for i,n in data.items())


def profile(rng,T,kind):
    b=Counter()
    if kind % 2 == 0:
        b.update(range(1,T))
    for i in range(1,4*T+1):
        b[T+i] += rng.randint(1,9)
    for _ in range(T):
        b[rng.randrange(10*T, 500*T)] += rng.randint(1,4)
    if kind>=2:
        b[100*T] += 10*T
    b[0] += 1000*T
    return b


def code(rng,T,b):
    J = 20
    M = 1 << J
    t = T//4
    copy = b.copy()
    old_cost = scalar_cost(b)
    assert len(b) >= 4*T
    if sum(i<T for i in b)<T//2:
        for i in range(1,t+1):
            assert i not in b
            b[0] -= 1
            b[i] += 1
    F = set(rng.sample(list(b), T//1000))
    slots = [i for i in range(T,2*T) if i not in F]
    rng.shuffle(slots)
    n = len(slots)
    pieces=[]
    a=0
    for s in range(J):
        v=1 if s==0 else 1<<(s-1)
        z=(n*v+M-1)//M
        pieces.append(slots[a:a+z])
        a+=z
    pieces.append(slots[a:])
    assert len(pieces[-1])>=t
    posbatch = {x:s for s, piece in enumerate(pieces) for x in piece}
    out=Counter()
    readback={}
    total_colors=0
    decoder={}
    for g in sorted({(i-2*T)//t for i in b if i>=2*T}):
        order=list(range(t))
        rng.shuffle(order)
        shift=rng.randrange(M)
        rank=Counter()
        for k,v in enumerate(order):
            i=2*T+g*t+v
            u=k*M+shift
            stage=(u//t).bit_length()
            slot=pieces[stage][rank[stage]]
            rank[stage]+=1
            assert (slot,g+1) not in decoder
            decoder[slot,g+1]=i
            if i in b and i not in F:
                assert slot<i and posbatch[slot]==stage
                readback[slot,g+1]=b[i]
                out[slot]+=b[i]
                total_colors+=b[i]*(g+1)
    assert total_colors<=old_cost//t
    for i in b:
        if i<2*T and i not in F:
            out[i]+=b[i]
            readback[i,0]=b[i]
            decoder[i,0]=i
    reserved=[i for i in range(2*T,3*T) if i not in F]
    fresh=iter(reserved)
    fixed={}
    for i in sorted(F):
        z=i if i<3*T else next(fresh)
        assert z not in out and z<=i
        fixed[z]=i
        out[z]=b[i]
    out[3*T]=out[3*T+1]=1
    assert sum(out.values())==sum(b.values())+2
    assert scalar_cost(out)<=old_cost+6*T+1
    recovered=Counter({decoder[tag]: count for tag,count in readback.items()})
    recovered.update({i:out[z] for z,i in fixed.items()})
    assert recovered==b and sum(copy.values())==sum(recovered.values())


def main():
    casimir_check()
    orbit_check()
    grid_check()
    rng=Random(289176)
    checks=0
    for T in (1000,2000,3000):
        for k in range(4):
            for _ in range(3):
                code(rng,T,profile(rng,T,k))
                checks+=1
    print("Many-class profiles with full position and color decoding", checks)


if __name__=="__main__":
    main()

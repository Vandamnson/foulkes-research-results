"""Lower bounds by explicit modular minors for the marked coefficient map.

The codomain is counted by horizontal strips. Full row rank of values on
integer columns modulo a prime proves the same surjectivity over Q.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations
from random import Random

P = 10007


@lru_cache(None)
def steps(k, shape, weight, left):
    # Add a horizontal strip, leaving 'left' more labels.
    n = len(shape)
    out = []

    def walk(i, u, mu):
        if i == n:
            if u == 0:
                out.append(tuple(mu))
            return
        lo = k if i < n-left else shape[i]
        hi = min(k if i == 0 else shape[i-1], shape[i]+u)
        for x in range(lo,hi+1):
            walk(i+1,u-x+shape[i],mu+[x])

    walk(0,weight,[])
    return out


def count(n,k,d):
    @lru_cache(None)
    def rec(i, shape):
        if i == len(d):
            return int(shape == (k,)*n)
        return sum(rec(i+1,mu) for mu in steps(k,shape,d[i],len(d)-i-1))
    return rec(0,(0,)*n)


def standard(n,k,d):
    def rec(i,shape,rows):
        if i == len(d):
            assert shape == (k,)*n
            yield tuple(zip(*rows))
            return
        for mu in steps(k,shape,d[i],len(d)-i-1):
            new = tuple(r+(i,)*(x-y) for r,x,y in zip(rows,mu,shape))
            yield from rec(i+1,mu,new)
    yield from rec(0,(0,)*n,((),)*n)


def sign(p):
    return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])


def restrict(word,r,g,marks):
    # In each determinant, choose an ordered tuple of g columns for
    # the new rows. Extract all required exponents simultaneously.
    m = len(marks)
    choices = {}
    for col in set(word):
        options = []
        for pick in permutations(range(r+g),g):
            if not all(marks[col[i]] for i in pick):
                continue
            rest = tuple(i for i in range(r+g) if i not in pick)
            indices = tuple(m*j+col[i] for j,i in enumerate(pick))
            options.append((indices,tuple(col[i] for i in rest),sign(pick+rest)))
        choices[col] = options
    remaining = list(marks)*g
    result = Counter()

    def dfs(t,small,c):
        if t == len(word):
            assert not any(remaining)
            result[tuple(sorted(small))] += c
            return
        for indices,minor,s in choices[word[t]]:
            if all(remaining[i] for i in indices):
                for i in indices:
                    remaining[i] -= 1
                dfs(t+1,small+(minor,),c*s)
                for i in indices:
                    remaining[i] += 1
    dfs(0,(),1)
    return {x:c for x,c in result.items() if c}


def rank_at_points(r,g,d,marks):
    k = sum(marks)
    assert sum(d)==r*k and len(d)==len(marks)
    big = tuple(x+g*y for x,y in zip(d,marks))
    dim = count(r,k,d)
    top = count(r+g,k,big)
    rng = Random(923457)
    values = []
    perms = [(sign(p),p) for p in permutations(range(r))]
    for _ in range(dim+4):
        rows = [[rng.randrange(P) for i in d] for j in range(r)]
        values.append(rows)

    @lru_cache(None)
    def minors(col):
        out = []
        for rows in values:
            z = 0
            for s,p in perms:
                v = s
                for j,i in enumerate(p):
                    v *= rows[j][col[i]]
                z += v
            out.append(z%P)
        return out

    @lru_cache(None)
    def evaluate(word):
        if not word:
            return [1]*len(values)
        return [x*y%P for x,y in zip(minors(word[0]),evaluate(word[1:]))]

    pivots = {}
    for word in standard(r+g,k,big):
        col = [0]*len(values)
        for small,v in restrict(word,r,g,marks).items():
            col = [(x+v*y)%P for x,y in zip(col,evaluate(small))]
        for j in range(len(values)):
            if not col[j]:
                continue
            if j not in pivots:
                c = pow(col[j],-1,P)
                pivots[j] = [x*c%P for x in col]
                break
            col = [(x-col[j]*y)%P for x,y in zip(col,pivots[j])]
        if len(pivots) == dim:
            break
    print("r g k",r,g,k,"d",d,"marks",marks,"domain",top,
          "codomain",dim,"certified rank at least",len(pivots),flush=True)
    return dim, len(pivots)


if __name__ == "__main__":
    assert all(P%i for i in range(2,101))
    examples = [
        (1,1, (1,)*6, (1,)*6),
        (2,1, (2,2,2,2,2,2), (1,)*6),
        (2,1, (1,2,3,2,1,2,1), (1,1,1,1,1,1,0)),
        (2,1, (1,1,2,3,1,1,3), (2,1,1,1,1,0,0)),
        (2,1, (3,2,1,2,3,2,0,1,2), (1,2,2,1,0,1,0,1,0)),
        (3,1, (6,6,6,5,5,2,0,0,0,0), (1,)*10),
        (4,1, (6,6,6,6,6,1,1,0), (1,)*8),
        (1,2, (1,)*6, (1,)*6),
        (2,2, (2,)*6, (1,)*6),
        (2,2, (1,1,1,2,2,2,3), (2,1,1,1,1,0,0)),
    ]
    for test in examples:
        n,s = rank_at_points(*test)
        assert n and s == n
    for r in [3,4]:
        # Small even k can fail by the dimension comparison alone.
        n,s = rank_at_points(r,1,(r,)*6,(1,)*6)
        assert s == count(r+1,6,(r+1,)*6) < n
    for k in [3,5,7]:
        # At these uniform weights the second extraction is zero
        # by swapping the two original rows.
        n,s = rank_at_points(2,1,(2,)*k,(1,)*k)
        assert n == s
    for d,m in [((1,1,2,2,3,1),(1,1,1,1,1,0)),
                ((1,2,2,2,3),(1,1,1,1,1)),
                ((1,2,3,3,2,2,1),(1,)*7)]:
        # Here the second extraction on the small rectangle has
        # rank one. The first image is contained in its kernel by
        # swapping the new row and the second extracted row.
        k = sum(m)
        assert k%2 and all(i>=j for i,j in zip(d,m))
        assert any(restrict(w,1,1,m) for w in standard(2,k,d))
        n,s = rank_at_points(2,1,d,m)
        assert n == s+1
        print("odd, one obstruction, image equals its kernel")
    for k in [3,5,7,9]:
        # At odd k every extracted scalar vanishes already over Z.
        words = list(standard(2,k,(2,)*k))
        assert words
        assert all(not restrict(w,1,1,(1,)*k) for w in words)
        print("odd k",k,"integer zero coefficients",len(words))

"""Test the local inequalities and the highest-weight exclusion at first occurrence."""
from itertools import product
from math import comb
assert __debug__


def local(g):
    for a,b in zip(g,g[1:]):
        if a and b and a+b>2:
            return False
    for a,b,c in zip(g,g[1:],g[2:]):
        if a and c and a+b+c>4:
            return False
    return True


def main():
    patterns = valid = tests = adjacent = 0
    minimum = None
    shifts = [(0,0),(1,1),(1,2),(2,3),(2,4),(2,5)]
    for n in range(1,9):
        for g in product(range(4),repeat=n):
            patterns += 1
            nu = [sum(g[i:])+1 for i in range(n+1)]
            pairs = [(w,v) for w in range(1,n+1) for v in range(w+1,n+1)
                     if g[w-1] and g[v-1]]
            ans = all(nu[w-1]-1-nu[v]<=comb(v-w+1,2) for w,v in pairs)
            assert ans==local(g)
            if not ans:
                continue
            valid += 1
            for w,v in pairs:
                l = v-w+1
                adjacent += (l==2)
                for old_h in range(nu[w],nu[w-1]):
                    for new_h in range(nu[v],nu[v-1]):
                        for t,sigma in shifts:
                            J = l+t
                            # Subtract the offsets from the same common weight.
                            source = -2*(new_h-v)-J*(J+1)
                            target = -2*(old_h-w+sigma)
                            assert source<target
                            gap = target-source
                            minimum = gap if minimum is None else min(minimum,gap)
                            tests += 1
    print("drop sequences",patterns,"satisfying the local conditions",valid)
    print("pairs of neighboring positive drops in valid sequences",adjacent)
    print("weight exclusions",tests,"minimum weight gap",minimum)
    # The excluded two-step pattern (2,1) reaches equality.
    assert 2+1-1+1==comb(3,2)
    print("outside the criterion, drops (2,1) allow equality in (9)")


if __name__=="__main__":
    main()

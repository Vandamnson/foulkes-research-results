"""Exact comparison of virtual zero-site evaluation with the closed formula."""
from fractions import Fraction
from itertools import permutations
from math import factorial
from functools import cache

assert __debug__


def determinant(matrix):
    n = len(matrix)
    work = [list(row) for row in matrix]
    answer = 1
    for c in range(n):
        pivot = next((i for i in range(c, n) if work[i][c]), None)
        if pivot is None:
            return 0
        if pivot != c:
            answer = -answer
            work[c], work[pivot] = work[pivot], work[c]
        answer *= work[c][c]
        for r in range(c + 1, n):
            mult = Fraction(work[r][c], work[c][c])
            for j in range(c, n):
                work[r][j] -= mult * work[c][j]
    return answer


def scalar(x, A, B, E, T, J):
    return (((x[A]-x[E])*(x[B]-x[T]))**(J-1)
            * (x[A]-x[T])*(x[B]-x[E]))


def direct(H, q, g, J):
    b = q+H+g
    # Actual centered rows of Section 1, before any row addition.
    sites = [(b*(int(i==0)-int(i==1)),)+tuple(
             b*int(j==i)-1 for j in range(1,H)) for i in range(H+1)]
    sites.append((0,)*H)
    x = [v[0]//b for v in sites]

    @cache
    def volume(chosen):
        delta = [[u-v for u,v in zip(sites[c], sites[chosen[-1]])]
                 for c in chosen[:-1]]
        return Fraction(determinant(delta),b**H)**q

    def value(z):
        weights = [1]*H+[q+g,z]
        total = 0
        for chosen in permutations(range(H+2),H+1):
            # Two copies of the same site in the determinant give zero.
            residual = weights[:]
            mult = 1
            for label in chosen:
                mult *= residual[label]
                residual[label] -= 1
            A,B = chosen[:2]
            E = chosen[-1]
            v = sum(r*scalar(x,A,B,E,T,J) for T,r in enumerate(residual))
            if v and mult:
                total += mult*v*volume(tuple(sorted(chosen)))
        return total

    # At most two of the appended zero labels can be used.
    a, b1, c = [value(z) for z in range(3)]
    y = a-g*(b1-a)+g*(g+1)//2*(c-2*b1+a)
    assert y==value(-g)
    return y


def closed(H, q, g, J):
    assert H>=2 and q>=2 and q%2==0 and H<J<=H+g
    w = q+g
    b = w+H
    t = (q-1)*(w-g*Fraction(w,b)**q) - Fraction(g*w*((H-2)*(q-1)+H), b**q)
    assert t>q*(q-1)
    return 2*(-1)**J*factorial(H-1)*t


if __name__=="__main__":
    print("H q gap J evaluation")
    for case in [(2,2,1,3),(2,2,2,3),(2,2,2,4),(2,4,4,4),
                 (3,2,1,4),(3,2,3,5),(3,4,1,4),(3,4,7,4),
                 (4,2,1,5),(4,6,4,8),(5,2,2,6),(5,6,7,9),(6,2,1,7)]:
        y = direct(*case)
        assert y == closed(*case)
        print(*case,y)
    assert closed(2,2,1,3)==Fraction(-24,5)

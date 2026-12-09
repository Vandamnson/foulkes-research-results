"""Character checks of both positive algebras against symmetric-group invariants."""

from collections import defaultdict
from fractions import Fraction
from math import factorial
from sys import argv

from check_near_rectangle_wreath import character, class_size, expected, parts


def algebra_coefficients(cutoff, target):
    """Power sums, via the logarithmic derivative of the plethystic exponential."""
    logarithmic = [defaultdict(Fraction) for _ in range(cutoff+1)]
    for s in range(1, cutoff+1):
        degrees = range(s+2) if target else [s]
        for r in degrees:
            if s == 1 and r in (0, 1):
                continue
            for partition in parts(r):
                coefficient = Fraction(class_size(partition), factorial(r))
                for k in range(1, cutoff//s+1):
                    if k*r <= cutoff:
                        dilation = tuple(k*i for i in partition)
                        logarithmic[k*s][dilation] += s*coefficient
    values = [{(): Fraction(1)}]
    for n in range(1, cutoff+1):
        result = defaultdict(Fraction)
        for step in range(1,n+1):
            for left, a in logarithmic[step].items():
                for right, b in values[n-step].items():
                    if sum(left)+sum(right) <= cutoff:
                        joined = tuple(sorted(left+right, reverse=True))
                        result[joined] += a*b/n
        values.append(result)
    return values


def coefficient(power_sums, shape):
    degree = sum(shape)
    beads = tuple(x+i for i,x in enumerate(reversed(shape)))
    value = sum(a*character(beads,p) for p,a in power_sums.items() if sum(p)==degree)
    assert value.denominator == 1
    return int(value)


def check(m, cutoff):
    if m%2==0:
        assert 2*cutoff<=m
        source = algebra_coefficients(cutoff,False)
        target = algebra_coefficients(cutoff,True)
    else:
        assert m>=cutoff+3
    for c in range(cutoff+1):
        count = strict = equal = 0
        for deficit in parts(c):
            if len(deficit)>m-3 or (deficit and deficit[0]>m):
                continue
            tail = (m,)*(m-2-len(deficit)) + tuple(m-x for x in reversed(deficit))
            s,t = expected(m,tail)
            if m%2==0:
                assert (s,t)==(coefficient(source[c],deficit),coefficient(target[c],deficit))
            else:
                assert s==0
            assert s<=t
            count+=1
            strict+=s<t
            equal+=s==t
        print(f'm={m} c={c} pairs={count} equal={equal} strict={strict}',flush=True)


if __name__=='__main__':
    check(int(argv[1]),int(argv[2]))

"""Check (2), the GT growth factor and (6) independently on rectangular two-row examples.

Compute traces from the Jacobi--Trudi two-row alternant by cycle index
and exact rational series extraction, with no enumeration of GT patterns.
Use the full proposed rectangle size. Scaled trials use small m,J and
satisfy (4) and the prefix margins, not the large-a hypotheses of (1).
"""
from collections import Counter
from functools import cache
from itertools import accumulate
from math import comb, factorial, gcd, lcm, prod

@cache
def decompose(cycles):
    # 1/prod(1-x**d) = P(x)/(1-x**period)**k.
    period = lcm(*cycles)
    coeff = [1]
    for d in cycles:
        nxt = [0]*(len(coeff)+period-d)
        for i,c in enumerate(coeff):
            for j in range(i,i+period,d):
                nxt[j] += c
        coeff = nxt
    return period, coeff

@cache
def unbounded(cycles,target):
    if target < 0:
        return 0
    period, P = decompose(cycles)
    k = len(cycles)
    return sum(P[i]*comb((target-i)//period+k-1,k-1)
               for i in range(target%period,min(target+1,len(P)),period))

def trace(factors,u):
    # Weight per member w, permutation cycle length d.
    # Each cycle contributes 1+x^d+...+x^(dw). Multiply by 1-x
    # to take the binary highest multiplicity at u.
    factors = tuple(factors)
    assert sum(w*d for w,d in factors) == 2*u
    cycles = tuple(sorted(d for w,d in factors))
    poly = {0:1, 1:-1}
    for w,d in factors:
        shift = d*(w+1)
        nxt = poly.copy()
        for i,c in poly.items():
            if i+shift <= u:
                nxt[i+shift] = nxt.get(i+shift,0)-c
        poly = nxt
    return sum(c*unbounded(cycles,u-t) for t,c in poly.items() if c)

def K(weights,u):
    return trace(((w,1) for w in weights),u)

def partitions(n,lb=1):
    if n==0:
        yield ()
    for d in range(lb,n+1):
        for tail in partitions(n-d,d):
            yield (d,)+tail

def divisors(n):
    return [i for i in range(1,n+1) if n%i==0]

@cache
def mu(n):
    return int(n==1)-sum(mu(i) for i in divisors(n)[:-1])

def projected(n,c,u):
    # Uniform c in all slots. Return (group order, character-space dimension)
    # for both linear characters of S_n and every character of C_n.
    data = {cy:trace(((c,d) for d in cy), u) for cy in partitions(n)}
    size = factorial(n)
    sym = alt = classes = 0
    for cy,value in data.items():
        count = size//prod(d**z * factorial(z) for d,z in Counter(cy).items())
        classes += count
        sym += count*value
        alt += count*value*(-1)**(n-len(cy))
    assert classes==size and sym%size==alt%size==0
    result = [(size,sym//size),(size,alt//size)]
    for k in range(n):
        total = 0
        for d in divisors(n):
            ramanujan = sum(j*mu(d//j) for j in divisors(gcd(k,d)))
            total += ramanujan*data[(d,)*(n//d)]
        assert total%n==0
        result.append((n,total//n))
    assert sum(z for _,z in result[2:]) == data[(1,)*n]
    return result

@cache
def bridges(b,J):
    # Dynamic programming counts nonnegative walks with steps -J,...,J.
    a = [1]
    for _ in range(b):
        pref = [0]+list(accumulate(a))
        a = [pref[min(len(a),i+J+1)]-pref[max(0,i-J)]
             for i in range(len(a)+J)]
    assert a[0]*b*(J*b+1) >= (2*J+1)**b
    return a[0]

def test():
    cases = projections = 0
    maxu = 0
    for n in range(6,14):
        D0 = 2*n*(n-3)*(n**4-1)
        for r in (2,3,4):
            m = n-r
            if m<4: continue
            for q,J in [(0,1),(1,2),(2,3),(3,17)]:
                h = 2*(m//2)
                L = 2*J*(q+1)
                H = D0+h*L//2
                u = n*(3*n*n*H+q+1)
                c = 2*u//n
                v = u-(n-2)*q//2
                alpha = [v,2*u-v-(n-2)*q]+[q]*(n-2)
                assert u-m*q-1 >= 2*r*r*H and v>=2*H*n**3
                assert all((s-j*c)*n**3>=v for j,s in enumerate(list(accumulate(alpha))[:-1],1))
                ap = [alpha[0]-H,alpha[1]-H]+[q]*(n-h-2)+[q+L]*h
                before = K(alpha,u)
                tiny = K(ap,u-D0)
                after = K([c-2*D0//n]*n,u-D0)
                paths = bridges(h-2,J)
                assert before>0 and after>=tiny>=before*paths
                # No subset losses here since the first two entries force
                # both shifts. The stronger comparison checks the whole count.
                for order,dim in projected(n,c,u):
                    assert order*dim>=after
                    assert order*dim*(h-2)*(J*(h-2)+1)>=before*(2*J+1)**(h-2)
                    projections += 1
                cases += 1
                maxu = max(maxu,u)
    print('two-row cases',cases,'character comparisons',projections,'largest row length',maxu)
    for b in (2,4,6,10,20,50):
        for J in (1,2,3,17,128):
            bridges(b,J)
    # For J=1 the exact counts are Motzkin numbers. Include m=10000.
    a,b = 1,1
    for i in range(2,9999):
        a,b = b, ((2*i+1)*b+3*(i-1)*a)//(i+2)
        if i<=50:
            assert b==bridges(i,1)
    assert b*9998*(9998+1)>=3**9998
    print('bridge counts up to J=128, plus J=1 b=9998, pass')

if __name__ == '__main__':
    test()

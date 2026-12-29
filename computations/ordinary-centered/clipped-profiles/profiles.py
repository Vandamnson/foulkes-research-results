"""Exact threshold and score comparisons on finite test sets."""
from itertools import product
from random import Random


def term(n, k, K, gain, cost):
    return gain*min(n,K) - cost*max(n-k+1,0)


def check_local():
    count = 0
    for k in range(3,24):
        for K in range(1,k):
            for n in range(2*k):
                x_bound = max(n-k+1,0)
                misses_bound = max(k-1-n,0)
                for x,m,y in product(range(x_bound+1),range(misses_bound+1),range(2)):
                    n1 = n-x+m+y
                    assert min(K,n1)>=min(K,n)
                    assert term(n1,k,K,17,3)-term(n,k,K,17,3)>=3*(x-y)
                    if n<K and m+y>0:
                        assert min(K,n1)>n
                    count += 1
    return count


def check_vector():
    # Synthetic ordinary degrees, without requiring determinant realizability.
    gen = Random(657223)
    count = protected = outside = 0
    for R in range(1,7):
        k = 140*(R+1)**2
        K = [k-(i+1)*20*(R+1) for i in range(R)]
        for _ in range(1600):
            # The number of labels in the top k-1 at each level is min(n,k-1).
            N = sorted([gen.randint(k//2,k+50) for _ in range(R)], reverse=True)
            if all(n>=z for n,z in zip(N,K)):
                continue
            j = next(i for i in range(R) if N[i]<K[i])
            top = [k-1]+[min(n,k-1) for n in N]
            exterior = [max(0,n-k+1) for n in N]+[0]
            cost = [i+1 for i in range(R)]
            gain = 1+sum(cost)
            e = gen.randrange(0,R+4)
            x = [gen.randint(0,min(4,exterior[i]-exterior[i+1])) for i in range(R)]
            misses = [gen.randint(0,min(4,top[i]-top[i+1])) for i in range(R)]
            # Include superfluous arrays with no exponent balance imposed.
            after = [n+m+(e<i+1)-v for i,(n,m,v) in enumerate(zip(N,misses,x))]
            change = sum(term(b,k,z,gain,a)-term(n,k,z,gain,a)
                         for n,b,z,a in zip(N,after,K,cost))
            assert top[j]-top[j+1]>0
            if misses[j] or e<=j:
                assert change>0
                protected+=1
            elif any(x):
                assert change>0
                outside+=1
            else:
                assert change>=0
                assert after[j]==N[j]
            count+=1
    return count,protected,outside


def check_patterns():
    count = 0
    for t,p in product(range(2,14),range(8)):
        h = p+t+1
        for e,a,v,c in product(range(30),range(2),range(t+1),range(p+1)):
            m = e-h+a+v+c
            if m<0:
                continue
            if a==0:
                assert m<e
            if e==t and v<t and a==0:
                assert m<=t-2
            assert a+c+1<h
            count+=1
    return count


if __name__=='__main__':
    print('single-level changes',check_local())
    print('profile comparisons, protected gains, other exterior gains',*check_vector())
    print('bounded receiver patterns',check_patterns())

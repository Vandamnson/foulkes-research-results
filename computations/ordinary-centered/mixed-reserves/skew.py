"""Direct Weyl-alternant tests of the skew identity and iterated extraction."""
from functools import cache
from itertools import permutations, product


@cache
def labels(n,k,cap):
    if not n:
        return ((),) if not k else ()
    return tuple((a,)+tail for a in range(min(cap,k),-1,-1)
                 for tail in labels(n-1,k-a,a))


@cache
def signs(n):
    return tuple((p,(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:]))
                 for p in permutations(range(n)))


@cache
def wt(label,weight):
    # Weight multiplicity computed by recursively branching one letter.
    assert len(label)==len(weight) and sum(label)==sum(weight)
    if not label:
        return 1
    if min(weight)<0:
        return 0
    if len(label)==1:
        return 1
    total = sum(label)-weight[0]
    return sum(wt(eta,weight[1:]) for eta in labels(len(label)-1,total,label[0])
               if all(label[j]>=e>=label[j+1] for j,e in enumerate(eta)))


@cache
def joint(a,b,target):
    # Coefficient at target in s_a s_b, or s_a s_b(1+Y).
    n = len(target)
    assert n==len(a)
    k = sum(a)+sum(b)-sum(target)
    assert len(b)==n+1 or not k
    extra = (k,) if len(b)>n else ()
    value = 0
    for p,s in signs(n):
        left = tuple(target[i]-i-a[j]+j for i,j in enumerate(p))
        if min(left)>=0:
            value += s*wt(b,extra+left)
    assert value>=0
    return value


def second():
    cases = positive = missing = 0
    examples = []
    for n in (2,3,4):
        for v in range(2,13):
            for delta in labels(n,v,v):
                N = delta[0]
                tau = delta[1:]
                if not tau[0]:
                    continue
                for P in range(0,N+1):
                    for M in range(min(sum(tau),5)+1):
                        for omega in labels(n-1,M,min(P,tau[0])):
                            beta = (P,)+omega
                            for part in labels(n,v-P-M,v):
                                x = joint(beta,part,delta)
                                y = joint(omega,part,tau)
                                if P>=tau[0]:
                                    assert x==y,(delta,beta,part,x,y)
                                    cases += 1
                                    positive += x>0
                                elif x!=y:
                                    missing += 1
                                    if x and not examples:
                                        examples.append((delta,beta,part,x,y))
    print('disjoint skew tests',cases,'positive',positive)
    print('differences for P below first part',missing,'example',examples)
    assert missing and examples


def combined():
    # W_I=s_alpha, D_*=s_beta. Compute [s_delta]h_R W_I D_*
    # first with the unrestricted tensor product, then with the
    # two-stage decomposition summed over all selected M.
    tests = positive = strict = first = maximum = 0
    for n in (2,3,4):
        for Q,R,D in product(range(2,6),range(1,5),range(1,6)):
            v = Q+R+D
            row = (R,)+(0,)*(n-1)
            for alpha in labels(n,Q,Q):
                parts = [(eta,joint(row,alpha,eta)) for eta in labels(n,Q+R,Q+R)]
                parts = [(eta,val) for eta,val in parts if val]
                for eta,x in parts:
                    M = sum(eta[1:])
                    if M<=R:
                        assert x==joint((0,)*(n-1),alpha,eta[1:])
                        first += 1
                for delta in labels(n,v,v):
                    N,f = delta[:2]
                    if not f or 2*f>Q or Q>N:
                        continue
                    for beta in labels(n,D,D):
                        full = sum(mult*joint(eta,beta,delta) for eta,mult in parts)
                        kept = sum(mult*joint(eta,beta,delta) for eta,mult in parts
                                   if sum(eta[1:])<=R)
                        result = 0
                        for M in range(min(R,Q,v-N)+1):
                            for omega in labels(n-1,M,M):
                                result += (joint((0,)*(n-1),alpha,omega)
                                           *joint(omega,beta,delta[1:]))
                        assert full>=kept==result
                        tests += 1
                        positive += kept>0
                        strict += full>kept
                        maximum = max(kept,maximum)
    print('first branching on present labels',first)
    print('combined products',tests,'retained nonzero',positive,
          'strict lower bounds',strict,'maximum retained',maximum)


def successive():
    # Three Schur factors and the low factor. Retain paths where
    # M_j <= P_{j-1}, including different prefixes with a common endpoint.
    from collections import Counter
    from random import Random
    rng = Random(7211)
    tests = strict = active = multiple = largest = 0
    for k in range(600):
        n = rng.choice((3,4))
        R = rng.randint(1,4)
        degrees = [rng.randint(1,4) for _ in range(4)]
        factors = [rng.choice(labels(n,q,q)) for q in degrees]
        l = k%3
        items = factors[l:3]+factors[:l]
        A = factors[-1]
        v = sum(degrees)+R
        row = (R,)+(0,)*(n-1)
        actual = Counter({row:1})
        kept = Counter(actual)
        paths = Counter({((),row[1:]):1})
        w = R
        for part in items:
            w += sum(part)
            counts,restricted,small = Counter(),Counter(),Counter()
            for out in labels(n,w,w):
                M = sum(out[1:])
                for prev in actual:
                    c = joint(prev,part,out)
                    if not c:
                        continue
                    counts[out] += actual[prev]*c
                    if prev[0]>=M and kept[prev]:
                        restricted[out] += kept[prev]*c
            for (prefix,omega),value in paths.items():
                P = w-sum(part)-sum(omega)
                for b in range(min(sum(part),P-sum(omega))+1):
                    for tail in labels(n-1,b+sum(omega),P):
                        c = joint(omega,part,tail)
                        if c:
                            small[prefix+(b,),tail] += value*c
            restored = Counter()
            for (prefix,tail),value in small.items():
                restored[(w-sum(tail),)+tail] += value
            assert restored==restricted
            paths,actual,kept = small,counts,restricted
        for delta in labels(n,v,v):
            if not delta[1]:
                continue
            full = sum(m*joint(prev,A,delta) for prev,m in actual.items())
            select = sum(m*joint(prev,A,delta) for prev,m in kept.items()
                         if prev[0]>=delta[1])
            by_prefix = Counter()
            for (prefix,omega),value in paths.items():
                if delta[1]<=w-sum(omega)<=delta[0]:
                    c = joint(omega,A,delta[1:])
                    if c:
                        by_prefix[prefix] += c*value
            assert full>=select==sum(by_prefix.values())
            tests += 1
            strict += full>select
            active += select>0
            multiple += len(by_prefix)>1
            largest = max(largest,select)
    assert multiple and strict
    print('three high factors and a final factor',tests,'positive',active,
          'strict',strict,'multiple marked paths',multiple,'maximum retained',largest)


if __name__=='__main__':
    second()
    combined()
    successive()

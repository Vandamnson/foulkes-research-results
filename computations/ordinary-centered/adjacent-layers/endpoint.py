"""Component tests for the endpoint insertion in characteristic zero."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial

assert __debug__


def sign(seq):
    return (-1)**sum(b < a for i, a in enumerate(seq) for b in seq[i+1:])


def donor_signs():
    """Use exterior unshuffle, local wedge order, and OE C site conversion."""
    tested = 0
    for H, k, p in product(range(1, 5), range(2, 6), (2,4,6)):
        a = 2*k+p-1
        q = a+H+1
        A = tuple(range(H))
        u = q-1
        allold = [A[:-1]+(H+i%(k-1),) if i%2 else A for i in range(p)]
        for h in range(k):
            v = iter(range(H,u))
            pairs = [(next(v),u) if j==h else (next(v),next(v)) for j in range(k)]
            literals = [(next(v),) for _ in range(p)]
            assert next(v,None) is None
            # Generators of the assignment permutations including every donor.
            orders = list(permutations(range(k)))
            fixes = list(permutations(range(p))) if p<=4 else [
                tuple((i+c)%p for i in range(p)) for c in range(p)]
            original = None
            for positions in orders:
                for literal_order in fixes:
                    tags = [pairs[j] for j in positions]+[literals[i] for i in literal_order]
                    tags[0] = A+tags[0]
                    old = [()]+[A]*(k-1)+[allold[i] for i in literal_order]
                    assert sorted(sum(tags,())) == list(range(q))
                    coef = sign(sum(tags,()))
                    sites = []
                    for t, b in zip(tags,old):
                        assert not set(t).intersection(b)
                        coef *= sign(t+b)
                        sites.append(tuple(sorted(t+b)))
                    # The reordering of tags past old blocks is constant.
                    if q%2:
                        coef *= (-1)**sum((len(sites)-i-1)*len(z)
                                         for i,z in enumerate(sites))
                    odd = [z for z in sites if (q+len(z))%2]
                    assert len(set(odd)) == len(odd) == p
                    coef *= sign(odd)
                    if original is None:
                        original = coef
                    assert coef == original
                    tested += 1
    return tested


@lru_cache(None)
def pairings(v):
    if not v:
        return ((),)
    return tuple(((v[0],v[i]),)+rest for i in range(1,len(v))
                 for rest in pairings(v[1:i]+v[i+1:]))


@lru_cache(None)
def tag_terms(a,k,b):
    """H=1, one u pair, k-1 V pairs, b deficient and p-b plain literals.

    After checking OE donor signs separately, suppress the common positive
    factorials by using unordered pairs of V letters and sorted plain slots.
    """
    out = []
    for ordered in permutations(range(a), b+1):
        h, tags = ordered[0], ordered[1:]
        rem = [i for i in range(a) if i not in ordered]
        for group in combinations(rem, 2*(k-1)):
            plain = tuple(i for i in rem if i not in group)
            coef = sign((h,)+group+tags+plain)
            for pairs in pairings(group):
                out.append((h,pairs,tags,plain,coef*sign(sum(pairs,()))))
    return out


def column(a,k,markers,oldplain,oldodd,oldlarge):
    """Compute one old monomial under actual exterior tag multiplication."""
    col = Counter()
    for h,pairs,tags,plain,coef in tag_terms(a,k,len(markers)):
        if set(plain).intersection(oldplain):
            continue
        odd = list(oldodd)
        coef *= sign(plain+oldplain)
        for x,y in zip(tags,markers):
            if x==y:
                break
            coef *= 1 if x<y else -1
            odd.append(tuple(sorted((x,y))))
        else:
            if len(set(odd))<len(odd):
                continue
            coef *= sign(odd)
            key = (h,tuple(sorted(pairs+oldlarge)),
                   tuple(sorted(odd)),tuple(sorted(plain+oldplain)))
            col[key] += coef
    return {row:n for row,n in col.items() if n}


def rank(cols,prime=1000003):
    pivots = {}
    for orig in cols:
        cur = {r:c%prime for r,c in orig.items() if c%prime}
        while cur:
            z = next(iter(cur))
            if z not in pivots:
                inv = pow(cur[z],-1,prime)
                pivots[z] = {r:c*inv%prime for r,c in cur.items()}
                break
            val = cur[z]
            for r,c in pivots[z].items():
                new = (cur.get(r,0)-val*c)%prime
                if new:
                    cur[r] = new
                elif r in cur:
                    del cur[r]
    return len(pivots)


def exterior_tests():
    """Fix two spectators above s+1, k0 total s+1 outputs and B0 small
    nonplain outputs. Include every distribution of old slots consistent
    with these counts. By relabelling, one weight of each shape suffices.
    """
    blocks = cols = cases = mixed = 0
    for a,k0,B0 in [(5,2,1),(7,2,2),(7,3,1),(9,3,2),(9,4,0),(9,4,1)]:
        d = k0-2+B0
        letters = range(d)
        pairs = list(combinations(letters,2))
        grouped = {}
        for k in range(2,k0+1):
            large = k0-k
            small = k-2-large
            for z in range(min(B0,small)+1):
                r = small-z
                b = B0-z
                assert a-2*k+1-b >= b + 2*z + 2*large
                for data in product(combinations_with_replacement(letters,b),
                                    combinations(letters,r), combinations(pairs,z),
                                    combinations_with_replacement(pairs,large)):
                    markers,pl,od,lg = data
                    mult = Counter(markers+pl+sum(od+lg,()))
                    weight = tuple(mult[i] for i in letters)
                    assert sum(weight) == d
                    if weight!=tuple(sorted(weight,reverse=True)):
                        continue
                    grouped.setdefault(weight,[]).append((k,data))
        for weight,inputs in grouped.items():
            matrix = [column(a,k,*data) for k,data in inputs]
            assert rank(matrix) == len(inputs), (a,k0,B0,weight)
            blocks += 1
            mixed += int(len(set(k for k,_ in inputs))>1)
            cols += len(inputs)
            cases += sum(len(tag_terms(a,k,len(data[0]))) for k,data in inputs)
        tag_terms.cache_clear()
    return blocks, mixed, cols, cases

def lower(mono,slot,v):
    ix = 3*slot+v
    n = mono[ix]
    if n:
        return mono[:ix]+(n-1,)+mono[ix+1:], n
    return None,0


def differential(k,r,markers,old,P,vec):
    """Expand the operators of section 5 on two old letter colours."""
    degrees = markers+old
    b = len(markers)
    mono = (P,vec[0],r-vec[0]) + (1,0,0) + (2,0,0)*(k-1)
    for i,d in enumerate(degrees):
        mono += (int(i<b),vec[i+1],d-vec[i+1])
    factor = 1
    for slot in range(1,k+b+1):
        power = 2 if 1+r < slot <=k else 1
        for _ in range(power):
            mono,t = lower(mono,slot,0)
            factor *= t
    states = {(mono,(0,)*(1+k+len(degrees))): factor}
    for slot,d in [(i,1) for i in range(2,r+2)]+[
            (i+k+1,cnt) for i,cnt in enumerate(degrees)]:
        for _ in range(d):
            out = Counter()
            for (z,aux),c in states.items():
                for dest,src,sgn in [(slot,0,1),(0,slot,-1)]:
                    z1,t = lower(z,dest,0)
                    if not t:
                        continue
                    for v in (1,2):
                        z2,l = lower(z1,src,v)
                        if l:
                            next_aux = aux[:slot]+(aux[slot]+int(v==1),)+aux[slot+1:]
                            out[z2,next_aux] += c*t*l*sgn
            states = out
    return {row:v for row,v in states.items() if v}


def bracket_tests():
    blocks = cols = 0
    for k in range(2,7):
        for r in range(k-1):
            for markers,old in [((),()),((1,),()), ((2,1),(2,)), ((),(3,)),
                                ((1,),(2,3))]:
                degrees = markers+old
                L = sum(degrees)
                P = L + ((L+len(markers))%2)
                matrix = []
                coeff = (-1)**L * 2**(k-1)*factorial(P)//factorial(P-L)
                for d in degrees:
                    coeff *= factorial(d)
                for v in product(*(range(d+1) for d in (r,)+degrees)):
                    col = differential(k,r,markers,old,P,v)
                    assert len(col)==factorial(r)//(factorial(v[0])*factorial(r-v[0]))
                    for (mono,aux),c in col.items():
                        assert sum(mono)==mono[0]==P-L
                        assert sum(aux[2:r+2])==v[0] and aux[k+1:]==v[1:]
                        assert c==coeff*factorial(v[0])*factorial(r-v[0])
                    matrix.append(col)
                assert rank(matrix)==len(matrix)
                blocks += 1
                cols += len(matrix)
    return blocks, cols


if __name__=="__main__":
    print("Donor signs",donor_signs())
    print("Exterior blocks, mixed k, columns, tag terms",exterior_tests())
    print("Differential blocks and columns", bracket_tests())

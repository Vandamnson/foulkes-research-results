"""Check the multiplication of sections and determine its rank over Q."""
from itertools import product
from math import comb
from collections import Counter
P = 1000003
assert all(P % i for i in range(2,1001))

def exponents(k,n):
    if n==1:
        yield (k,)
    else:
        for e in range(k+1):
            for x in exponents(k-e,n-1):
                yield (e,)+x

def basis(a,u,g,c):
    for x in exponents(g+c,a+1):
        for z in product(*(range(c+k+1) for k in range(u))):
            yield x,z

def multiply(a,u):
    # Coefficients of the product of one form and u linear forms.
    out = [[] for _ in range(a+u+1)]
    for j in range(a+1):
        for mask in product((0,1),repeat=u):
            out[j+sum(mask)].append((j,mask))
    return out

def insert(col,pivots):
    while col:
        r = min(col)
        t = col[r]
        if r not in pivots:
            s = pow(t,-1,P)
            pivots[r] = {i:v*s%P for i,v in col.items()}
            return
        for i,v in pivots[r].items():
            w = (col.get(i,0)-v*t)%P
            if w:
                col[i] = w
            else:
                col.pop(i,None)

def test(a,u,g,c):
    inputs = list(basis(a,u,g,c))
    outputs = {x:k for k,x in enumerate(basis(a,u,g,c+1))}
    pivots = {}
    for z in multiply(a,u):
        for x,mask in inputs:
            col = Counter()
            for j,bit in z:
                y = list(x)
                y[j] += 1
                target = tuple(y),tuple(i+k for i,k in zip(mask,bit))
                col[outputs[target]] += 1
            insert(dict(col),pivots)
    assert len(pivots)==len(outputs)
    return (a+u+1)*len(inputs),len(outputs),len(pivots)

cases = [ (a,u,g,c) for a in range(1,5) for g in range(1,5) for u in range(g)
         for c in range(3) if comb(a+g+c+1,a)*comb(c+u+1,u)<=1300
         and not (u==3 and (a>=3 or c>=2)) ]
largest = 0
for v in cases:
    nn = test(*v)
    if nn[1]>largest:
        largest = nn[1]
        data = v,nn
    if v in [(2,0,1,2),(3,2,3,1),(2,3,4,1),(4,1,4,0)]:
        print("Parameters",v,"domain, range, rank",nn)
print("Surjections",len(cases),"largest by range",data)
# Check the Koszul index arithmetic on a wider grid.
total = 0
for a in range(1,28):
    for u in range(23):
        for g in (u,u+1,u+6):
            for n in range(1,16):
                for k in range(2,a+u+2):
                    total += 1
                    t = n-k
                    assert g+t>=-a
                    if t<0 and not (-u<=t<0) and g+t>=0:
                        assert k-1>u
print("Cohomology index checks",total)

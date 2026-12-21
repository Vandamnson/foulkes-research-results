"""Actual evaluations of the filled two-stage construction, with modular ranks."""
from collections import Counter
from itertools import permutations, product
from math import factorial, prod
from layers import edges

P=1000003


def rank(mat):
    assert all(len(row)==len(mat[0]) for row in mat)
    a=[row[:] for row in mat]
    r=0
    for j in range(len(a[0])):
        i=next((i for i in range(r,len(a)) if a[i][j]%P),None)
        if i is None:
            continue
        a[i],a[r]=a[r],a[i]
        v=pow(a[r][j],-1,P)
        tail=[x*v%P for x in a[r][j:]]
        for k in range(r+1,len(a)):
            if (w:=a[k][j]%P):
                a[k][j:]=[(x-w*y)%P for x,y in zip(a[k][j:],tail)]
        r+=1
    return r


def minor(x,I):
    # Small integer determinants, rows always form an initial segment.
    if len(I)==1:
        return x[0][I[0]]
    return sum((-1)**(len(I)-1+i)*x[len(I)-1][u]*minor(x,I[:i]+I[i+1:])
               for i,u in enumerate(I))%P


def fill(tests,sets,w):
    degrees=Counter(u for I in tests for u in I)
    ends=[[u for u in group for _ in range(w-degrees[u])] for group in sets]
    a,b,c=map(len,ends)
    assert 2*max(a,b,c)<=a+b+c and (a+b+c)%2==0
    for i,j,z in [(0,1,a+b-c),(1,2,b+c-a),(2,0,c+a-b)]:
        for _ in range(z//2):
            tests.append((ends[i].pop(),ends[j].pop()))
    assert not any(ends)
    assert set(Counter(u for I in tests for u in I).values())=={w}


def full_block():
    # A reduced allocation. Color sizes in the three sets are (1,1,2), (3), (4).
    sets=[range(4),range(4,7),range(7,11)]
    groups=[range(2),range(2,4),range(4,7),range(7,11)]
    w=80
    n=11
    t,s=7,11
    x=[[1]*n,[1+t,1+t*t]+[1+t**3]*2+[2+t]*3+[3+t]*4,
       [0,0]+[s**(4-i) for g in groups[1:] for i in range(len(g))]]
    base=sum(edges([1,1,2,3,4]),[])
    perms=[sum(tup,()) for tup in product(*(permutations(g) for g in groups))]
    table={(i,j):minor(x,(i,j)) for i in range(n) for j in range(n)}
    table.update({(i,j,k):minor(x,(i,j,k)) for i,j in [(0,1),(1,0)] for k in range(2,n)})
    mat=[]
    for desired in perms:
        tests=base+[(desired[0],2)]
        for g in groups[1:]:
            for rank_i,i in enumerate(g):
                tests.extend([(0,1,desired[i])]*(2*rank_i))
        fill(tests,sets,w)
        assert Counter(map(len,tests))=={2:410,3:20}
        # The first two coordinates depend only on the singleton permutation.
        # Keep the actual values of the tall minors in the remaining columns.
        pairs=[I for I in tests if len(I)==2]
        triples=[I for I in tests if len(I)==3]
        vals=[prod(table[pi[i],pi[j]] for i,j in pairs)%P
              for pi in [perms[0],perms[-1]]]
        row=[]
        for pi in perms:
            val=vals[pi[0]]
            for i,j,k in triples:
                val=val*table[pi[i],pi[j],pi[k]]%P
            row.append(val)
        mat.append(row)
    r=rank(mat)
    assert r==len(perms)==576
    print("Slots, common degree, height-two and height-three factors",n,w,len(pairs),len(triples))
    print("Full surviving block over",P,"rank",r,"of",len(perms))
    print("Unlabeled partitions of the slots, total rank",
          factorial(n)//r,factorial(n))


def two_digits():
    # Two independent sets of five singleton columns and one four-slot class.
    s=23
    anchors=[tuple(range(5)),tuple(range(5,10))]
    masks=[(0,0),(0,1),(1,0),(1,1)]
    x=[[1]*14,list(range(1,11))+[29]*4]
    for i in range(2):
        x.append([0 if j in anchors[i] else (j+1)**2 for j in range(10)]
                 +[s**(2-v[i]) for v in masks])
    x.extend([[j**d for j in range(1,15)] for d in (3,4)])
    perms=list(permutations(range(4)))
    distinct=0
    for heights in product((4,5,6),repeat=4):
        vals={(I,k):minor(x,I+(10+k,)) for h in set(heights) for g in anchors
              for I in (g[:h-1],) for k in range(4)}
        mat=[]
        for row in perms:
            tests=[]
            pos=0
            for i,v in enumerate(masks):
                for j,r in enumerate(v):
                    if not r:
                        continue
                    h=heights[pos]
                    pos+=1
                    tests.extend([(anchors[j][:h-1],row[i])]*2)
            mat.append([prod(vals[I,pi[k]] for I,k in tests)%P for pi in perms])
        assert rank(mat)==24
        distinct+=1
    print("Two-digit tall matrices with heights 4 through 6 at rank 24",distinct)


if __name__=="__main__":
    full_block()
    two_digits()

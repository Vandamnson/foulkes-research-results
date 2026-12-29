"""Exact examples of the main-list symmetric part of Theorem 2 at r=2.

Symmetrize N cubic column arguments by evaluating with all of their
polarizations set equal to the same tensor. At the ordinary value use
XYZ. Derivative tests replace one copy by X^3 or any binary cubic.
X is the prescribed direction. See README.md for coverage.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations,product
from random import Random
from math import gcd

def random_test(n,t,rng):
    k=sum(t)
    while True:
        slots=sum(([i]*3 for i in range(n)),[])
        rng.shuffle(slots)
        if all(len(set(slots[2*i:2*i+2]))==2 for i in range(k)) and all(
           len(set(slots[j:j+3]))==3 for j in range(2*k,3*n,3)):
            break
    labels=sum(([i]*x for i,x in enumerate(t)),[])
    rng.shuffle(labels)
    return [tuple(sorted(slots[2*i:2*i+2]))+(n+lab,) for i,lab in enumerate(labels)]+[
        tuple(sorted(slots[j:j+3])) for j in range(2*k,3*n,3)]

def contract(n,word,t):
    # Record counts of x and y at each auxiliary label in nibbles.
    # Include one possible exceptional cubic in the state at the end.
    def val(i,c):
        if c==2:
            return 0
        return 1<<(8*i+4*c)
    main=val(len(t),0)+val(len(t),1)
    # Contract in order of vertices, keeping only colors of crossing edges.
    todo=set(range(n))
    color=[0]*len(word)
    seq=[]
    while todo:
        i=max(todo,key=lambda i:sum(color[j] for j,a in enumerate(word) if i in a))
        todo.remove(i)
        here=[j for j,a in enumerate(word) if i in a]
        es=[]
        for j in here:
            color[j]+=1
            arity=2 if word[j][-1]>=n else 3
            es.append((3*j, color[j]==arity, word[j][-1]-n))
        seq.append(tuple(es))
    # Edge mask has three bits, one for each color.
    # Edge sign from inversions at the moment of completion where applicable,
    # with order of incidences taken from the chosen traversal.
    colors=(1,2,4)
    ordinary=list(permutations(colors))
    first=[(1,1,1)]+list(product((2,4),repeat=3))
    powers={1:0,2:1,4:2}
    @lru_cache(None)
    def step(i,state,first_flag):
        ans=[]
        es=seq[i]
        unpack=tuple((state>>sh)&7 for sh,b,l in es)
        for triple in (first if first_flag else ordinary):
            if any(c&m for c,m in zip(triple,unpack)): continue
            new=state
            weight=0
            sign=1
            if first_flag:
                weight=sum(val(len(t),powers[c]) for c in triple)
            for (sh,b,l),c,m in zip(es,triple,unpack):
                sign*=(-1)**((m//(2*c)).bit_count())
                if b:
                    new^=m<<sh
                    if l>=0:
                        e=7-m-c
                        sign*=(-1)**(((m+c)//(2*e)).bit_count())
                        weight+=val(l,powers[e])
                else: new+=c<<sh
            ans.append((new,weight,sign))
        return ans

    @lru_cache(None)
    def rec(i,state,used):
        if i==n:
            return {0 if used else main:1}
        out=Counter()
        for f in ([False] if used else [False,True]):
            for b,w,s in step(i,state,f):
                for term,c in rec(i+1,b,used or f).items():
                    out[term+w]+=s*c
        return {a:b for a,b in out.items() if b}
    v=rec(0,0,False)
    rec.cache_clear()
    step.cache_clear()
    return v

def data(t):
    # u first, C is first of the other labels. p=4. Save all y weights.
    p=sum(t)//3
    good=[]
    bad=[]
    for x in product(*(range(f+1) for f in t)):
        row=sum(x)
        if row==p and x==(3,1,0,0): main=[(1,1)]; out=good
        elif row==p and (x[0] in (1,3) or x[0]==0 and x[1]==t[1]):
            main=[(1,1)]; out=bad
        elif row==p+1 and x[0]==1 and x[1]==t[1]:
            main=[(0,j) for j in range(4)];out=bad
        elif row==p-2 and x[0]==1:
            main=[(3,0)];out=bad
        else: continue
        for a,b in main:
            for y in product(*(range(v-u+1) for v,u in zip(t,x))):
                if sum(y)+b!=p+1: continue
                key=sum((u+16*v)<<(8*i) for i,(u,v) in enumerate(zip(x+(a,),y+(b,))))
                out.append(key)
    return bad, good

def add(v, base):
    while v:
        k=min(v)
        if k not in base:
            base[k]=v
            return k
        x,w=v[k],base[k]
        y=w[k]
        d=Counter({i:z*y for i,z in v.items()})
        for i,z in w.items():
            d[i]-=z*x
        g=gcd(*d.values())
        v={i:z//g for i,z in d.items() if z}
    return -1

def run(n,t,cnt):
    rng=Random(124)
    b,g=data(t)
    pos={k:i for i,k in enumerate(b+g)}
    piv={}
    for i in range(cnt):
        w=random_test(n,t,rng)
        v=contract(n,w,t)
        add({pos[k]:c for k,c in v.items() if k in pos},piv)
    d=sum(k>=len(b) for k in piv)
    print('N',n,'auxiliary degrees',t,'tests',cnt,
          'zero rows',len(b),'target rows',len(g),
          'realized after zeros',d)
    # With XYZ fixed, exchanging Y and Z pairs the target rows, up to
    # the determinant sign. These examples have no fixed target row.
    assert 2*d==len(g)
    assert t[1]==4 and (t[1]-1)%2==1

if __name__=='__main__':
    for n in (8,9):
        run(n,(3,4,4,1),100)
        run(n,(3,4,3,2),110)

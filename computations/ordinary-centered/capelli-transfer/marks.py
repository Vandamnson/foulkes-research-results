"""Expand the binary tests against all receiver choices and squarefree marks."""
from collections import Counter, defaultdict


def bracket(i,j):
    # Separate degrees and a table indexed by sorted color labels.
    assert i!=j
    return Counter((i,j)), {(i,):1, (j,):-1}


def product(*pieces):
    d=Counter()
    p={():1}
    for g,q in pieces:
        d.update(g)
        r=defaultdict(int)
        for a,u in p.items():
            for b,v in q.items():
                r[tuple(sorted(a+b))]+=u*v
        # Two labels already marked twice cannot both be receivers.
        p={e:c for e,c in r.items() if c and sum(x>1 for x in Counter(e).values())<=1}
    return d,p


def plus(A,B):
    g,r=A
    h,s=B
    assert g==h
    p=Counter(r)
    p.update(s)
    return g,{e:c for e,c in p.items() if c}


def patterns(P):
    degrees,terms=P
    K=sum(degrees.values())//2
    for e,c in terms.items():
        marks=Counter(e)
        assert len(e)==K and c
        for u in list(degrees)+['_']:
            if marks[u]!=degrees[u] or any(marks[i]>1 and i!=u for i in marks):
                continue
            profile={i:degrees[i]-marks[i] for i in degrees if degrees[i]!=marks[i]}
            assert sum(profile.values())==K
            yield u,profile,{i for i in degrees if i!=u and not marks[i]},c


def initial():
    blocks=[]
    for i in range(3):
        p,q,t='p%d'%i,'q%d'%i,'t%d'%i
        A=product(bracket(p,'u'),bracket(q,t))
        B=product(bracket(p,t),bracket(q,'u'))
        blocks.append(product(bracket(p,q),plus(A,B)))
    T=product(*blocks)
    n=0
    values=set()
    for u,d,F,c in patterns(T):
        assert u=='u'
        assert sorted(d.values())==[1]*3+[2]*3 and F=={i for i in d if d[i]==2}
        for i in range(3):
            assert d['p%d'%i]+d['q%d'%i]==3
        values.add(c*(-1)**sum(i.startswith('p') for i in F))
        n+=1
    assert n==8 and len(values)==1
    print('initial patterns',n,'signed coefficient magnitudes',sorted(map(abs,values)))


def selector(heavy):
    blocks=[]
    private=set()
    intended=set()
    e=sum(x-1 for x in heavy)
    for i,d in enumerate(heavy):
        p,v='p%d'%i,'v%d'%i
        blocks.extend([bracket(v,p)]*2)
        for j in range(d-1):
            w='w%d.%d'%(i,j)
            private.add(w)
            blocks.append(bracket(v,w))
    for i in range(3):
        s='s%d'%i
        intended.add(s)
        if i<e:
            blocks.append(bracket('u',s))
        else:
            t,v,p='t%d'%i,'f%d'%i,'r%d'%i
            intended.add(v)
            private.add(t)
            blocks.append(plus(product(bracket('u',s),bracket(p,t),bracket(p,v)),
                               product(bracket(t,v),bracket(p,'u'),bracket(p,s))))
    P=product(*blocks)
    k=sum(P[0].values())//2
    assert len(private)==3
    n=good=0
    for u,d,F,c in patterns(P):
        n+=1
        H=sum(x>=2 for x in d.values())
        if H>len(heavy):
            if len(heavy)==2:
                assert k-len(d)<=6 and len(d)>=5
            continue
        assert u=='u' and F==intended and all(i not in d for i in private)
        assert sorted(x for x in d.values() if x>=2)==list(heavy)
        assert sum(x==1 for x in d.values())==k-sum(heavy)
        good+=1
    assert good==1
    print('repeats',heavy,'order',k,'internal donors',len(intended),
          'base singles',k-sum(heavy),'patterns',n,'survive',good)


if __name__=='__main__':
    initial()
    for row in ((2,2),(2,),()):
        selector(row)

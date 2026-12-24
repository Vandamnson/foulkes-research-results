"""Partial determinant contractions, simultaneous highest spaces and Lemma 4."""
from collections import Counter,defaultdict
from functools import cache
from itertools import combinations_with_replacement,permutations,product
from attach import parts,transpose
from sectors import multiply,product_schur,rank,raising,words,multidegree,sign
assert __debug__


@cache
def table(d,groups):
    data=defaultdict(list)
    for term in product(*(combinations_with_replacement(words(d,i),n) for i,n in groups)):
        wt=multidegree(d,sum((sum(t,()) for t in term),()))
        if wt==tuple(sorted(wt,reverse=True)):
            data[tuple(x for x in wt if x)].append((term,raising(term)))
    return data


def active(word,r,I):
    return sum(w[-1]>=r for block in word for w in block if len(w)<=I)


@cache
def restricted(gamma,groups,r,I,bound):
    if not gamma:
        return int(bound<=0 and not groups)
    cols=[c for t,c in table(len(gamma),groups).get(gamma,()) if active(t,r,I)>=bound]
    return len(cols)-rank(cols)


@cache
def upper(nu,beta,groups,taken,r,I,need):
    D=tuple((i,m-k) for (i,m),k in zip(groups,taken) if m>k)
    E=tuple((i,k) for (i,m),k in zip(groups,taken) if k)
    ans=0
    for gamma in parts(sum(i*k for i,k in E)):
        if len(gamma)>len(beta) or any(x>y for x,y in zip(gamma,beta)):
            continue
        n=restricted(gamma,E,r,I,need)
        if n:
            ans+=n*multiply(gamma,D,nu)
    assert int(ans)==ans
    return int(ans)


def contractions(term,nu,s):
    # Assign one occurrence of each required letter to each determinant.
    b=transpose(nu)[:s]
    pos=defaultdict(list)
    letters=[]
    for g,group in enumerate(term):
        for j,w in enumerate(group):
            for x in w:
                pos[x].append(len(letters))
                letters.append((g,j,x))
    out=Counter()
    for picked in product(*(permutations(pos[x],min(s,y)) for x,y in enumerate(nu))):
        used=[-1]*len(letters)
        coeff=1
        for col,y in enumerate(b):
            assigned=[picked[x][col] for x in range(y)]
            coeff*=sign(assigned)
            for i in assigned:
                used[i]=col
        selected=defaultdict(list)
        remain=defaultdict(list)
        for color,(g,j,x) in zip(used,letters):
            if color<0:
                remain[g,j].append(x)
            else:
                selected[g,j].append(color)
        output=[]
        for g,group in enumerate(term):
            records=[]
            for j,w in enumerate(group):
                subset=tuple(sorted(selected[g,j]))
                if len(set(subset))<len(subset):
                    coeff=0
                    break
                rec=(subset,tuple(remain[g,j]))
                for pre in records:
                    if pre>rec:
                        coeff*=(-1)**len(set(pre[0])&set(subset))
                    if pre==rec and len(subset)%2:
                        coeff=0
                        break
                records.append(rec)
            if not coeff:
                break
            output.append(tuple(sorted(records)))
        if coeff:
            out[tuple(output)]+=coeff
    return {k:v for k,v in out.items() if v}


def joined(cols,selector):
    return rank(({(0,k):v for k,v in c.items()}|{(1,k):v for k,v in f.items() if selector(k)})
                for t,c,f in cols)


def test(d,groups,stats,max_columns=3):
    known=product_schur(d,groups)
    for nu,terms in table(d,groups).items():
        if not known[nu+(0,)*(d-len(nu))]:
            continue
        for s in range(1,min(max_columns,nu[0])+1):
            beta=tuple(x-s for x in nu if x>s)
            cols=[(t,c,contractions(t,nu,s)) for t,c in terms]
            assert joined(cols,lambda k: True)==len(cols),(nu,groups,s)
            stats["joint injections"]+=1
            stats["basis columns"]+=len(cols)
            for I in sorted(set(i for i,n in groups)):
                @cache
                def counts(k):
                    return tuple(sum(not A for A,w in part) if i<=I else 0
                                 for (i,m),part in zip(groups,k))
                for r in range(min(3,len(nu))):
                    for q in range(1,1+sum(n for i,n in groups if i<=I)):
                        sub=[(t,c,f) for t,c,f in cols if active(t,r,I)>=q]
                        basis=rank(c for t,c,f in sub)
                        if basis==len(sub):
                            continue
                        orig=len(sub)-basis
                        assert joined(sub,lambda k: True)==len(sub)
                        stats["nonzero kernel spaces"]+=1
                        stats["proper kernels"]+=orig<known[nu+(0,)*(d-len(nu))]
                        for take in {counts(k) for t,c,f in sub for k in f}:
                            other=sum(m-u for (i,m),u in zip(groups,take) if i<=I)
                            need=max(0,q-other)
                            actual=joined(sub,lambda k: counts(k)==take)-basis
                            limit=upper(nu,beta,groups,take,r,I,need)
                            assert 0<=actual<=limit,(nu,s,groups,r,q,I,take,actual,limit)
                            stats["filtered rank bounds"]+=1
                            if need and actual:
                                stats["positive with support condition"]+=1
                                stats["positive with nonempty prefix"]+=r>0
                                stats["strict bounds at positive rank"]+=actual<limit
                            if need:
                                stats["support improved upper bound"]+=limit<upper(nu,beta,groups,take,r,I,0)
                counts.cache_clear()


if __name__=="__main__":
    stats=Counter()
    for d in (3,4):
        for groups in (((2,2),),((2,3),),((3,2),),((2,1),(3,1)),((2,2),(3,1)),
                       ((2,1),(2,2)),((2,2),(2,2)),((2,1),(3,1),(2,1)),((3,2),(2,1))):
            test(d,groups,stats)
    for groups in (((2,1),(2,1),(3,1),(3,1)),((2,2),(3,1),(3,1)),((2,1),(2,1),(3,2))):
        test(2,groups,stats,2)
    for k,v in sorted(stats.items()):
        print(k,v)
    assert stats["support improved upper bound"] and stats["proper kernels"]

"""Use the signed Young-diagram map on highest vectors and test (11) by characters."""
from collections import Counter,defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement, permutations,product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"repeated-sites"))
from groups import law,convolve,parts,chi,classes
from projection import rank,raising,words,multidegree,product_schur
assert __debug__


def sign(p):
    return (-1)**sum(t>v for i,t in enumerate(p) for v in p[i+1:])


@cache
def character(groups):
    out={():Fraction(1)}
    for degree,count in groups:
        out=convolve(out,law(degree,count))
    return out


@cache
def multiply(theta,groups,nu):
    # s_theta times the tensor product indexed by groups.
    return sum(Fraction(chi(theta,b),z)*value*chi(nu,b+p)
               for b,z in classes(sum(theta)) for p,value in character(groups).items())


@cache
def bound(nu,s,groups,profile):
    # Evaluate (11) independently of all the signed projections.
    sel=Counter(profile)
    own=Counter(pos for g,prefix in profile for pos in prefix)
    rest=[(n,1) for n in own.values()]
    priv=[]
    for g,(i,n) in enumerate(groups):
        n-=sum(m for (b,p),m in sel.items() if b==g)
        if n:
            rest.append((i,n))
    for (g,prefix),count in sel.items():
        e=groups[g][0]-len(prefix)
        if e:
            assert e%2==0
            priv.append((e,count))
    rest=tuple(sorted(rest)); priv=tuple(sorted(priv))
    answer=0
    for theta in parts(sum(d*m for d,m in priv),s):
        times=sum(chi(theta,p)*x for p,x in character(priv).items())
        if times:
            answer+=times*multiply(theta,rest,nu)
    assert answer>=0 and int(answer)==answer
    return int(answer)


def signed(term,r,tau):
    # A word of weight tau in the complementary letters is sent to the
    # signed sum of ways to label its positions by the cells of tau in
    # the prescribed rows. Output the column labels in exterior powers.
    blocks=defaultdict(list)
    for g,group in enumerate(term):
        for word in group:
            blocks[g,tuple(x for x in word if x<r)].append(tuple(x-r for x in word if x>=r))
    order=sorted(blocks)
    ordered=tuple(x for key in order for w in blocks[key] for x in w)
    indices=[tuple(i for i,x in enumerate(ordered) if x==j) for j in range(len(tau))]
    assert tuple(map(len,indices))==tau
    fixed=sign(ordered)
    out=Counter()
    for cols in product(*(permutations(range(n)) for n in tau)):
        u=fixed
        labels=[0]*len(ordered)
        for ix,p in zip(indices,cols):
            u*=sign(p)
            for i,x in zip(ix,p):
                labels[i]=x
        k=0; image=[]
        for key in order:
            group=[]
            for w in blocks[key]:
                sub=labels[k:k+len(w)]
                k+=len(w)
                if len(set(sub))<len(w):
                    u=0
                    break
                u*=sign(sub)
                group.append(tuple(sorted(sub)))
            if not u:
                break
            if len(blocks[key][0])%2:
                if len(set(group))<len(group):
                    u=0
                    break
                u*=sign(group)
            image.extend((key,col) for col in sorted(group))
        if u:
            out[tuple(image)]+=u
    return {k:v for k,v in out.items() if v}


def joined(cols,project):
    return rank(({(0,k):v for k,v in a.items()}|{(1,k):v for k,v in b.items() if project(k)})
                for a,b in cols)


def test(d,r,groups,seen):
    known=product_schur(d,groups)
    byweight=defaultdict(list)
    for term in product(*(combinations_with_replacement(words(d,i),n) for i,n in groups)):
        nu=multidegree(d,sum((sum(g,()) for g in term),()))
        if not known[nu] or (sum(nu)>7 and r==0 and max(nu)>6):
            continue
        tau=tuple(n for n in nu[r:] if n)
        byweight[nu].append((raising(term),signed(term,r,tau)))
    for weight,cols in byweight.items():
        nu=tuple(n for n in weight if n)
        dim=known[weight]
        base=rank(a for a,b in cols)
        assert base+dim==len(cols)==joined(cols,lambda k:True)
        seen["highest spaces"]+=1
        seen["basis columns"]+=len(cols)
        for s in range(1,min(4,weight[r])+1):
            @cache
            def selected(image):
                return tuple(key for key,col in image if len(col)%2==0 and all(x<s for x in col))
            profiles={selected(k) for a,b in cols for k in b}
            total=0
            for profile in profiles:
                value=joined(cols,lambda k:selected(k)==profile)-base
                upper=bound(nu,s,groups,profile)
                assert 0<=value<=upper,(nu,s,groups,profile,value,upper)
                if any(groups[g][0]>len(pre) for g,pre in profile):
                    seen["even nonempty profiles"]+=1
                    seen["positive even images"]+=value>0
                    seen["strict bounds with positive rank"]+=0<value<upper
                    seen["mixed positive images"]+=value>0 and any(0<len(pre)<groups[g][0] for g,pre in profile)
                seen["profile ranks"]+=1
                total+=value
            assert total>=dim
            seen["sum larger than source"]+=total>dim
            selected.cache_clear()


if __name__=="__main__":
    seen=Counter()
    for d in (3,4):
        for r in range(d-1):
            for groups in (((2,2),),((2,3),),((2,1),(2,2)),((3,2),),
                           ((3,1),(2,2)),((2,1),(4,1)),((3,1),(3,1)),((2,2),(2,2)),((3,2),(2,1)),((4,2),)):
                test(d,r,groups,seen)
    for k,v in sorted(seen.items()):
        print(k,v)
    assert seen["mixed positive images"] and seen["strict bounds with positive rank"]

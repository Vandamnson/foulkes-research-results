"""Upper bounds on the possible highest vectors on profiles of maximum length."""
from evaluation import columns,values,Eliminate,P,product,prod,cache,isqrt
from blocks import partitions as pp
from quadratic import operator, content, move,add,subtract
from math import comb
from collections import Counter

def raise_word(word,i):
    # E_(i,i+1) on donor and commutative product of remaining factors.
    for j,v in enumerate(word):
        if v[i+1]:
            a=list(word)
            a[j]=move(v,i+1,i)
            yield (a[0],)+tuple(sorted(a[1:])),v[i+1]

def nullspace(cols):
    rows={}
    out=[]
    for p,word in enumerate(cols):
        a=Counter()
        for i in range(len(word[0])-1):
            for u,x in raise_word(word,i):a[i,u]+=x
        a={j:x%P for j,x in a.items() if x%P}
        b={p:1}
        while a:
            j=max(a)
            q=a[j]
            if j not in rows:
                inv=pow(q,-1,P)
                rows[j]=[{k:x*inv%P for k,x in v.items()} for v in (a,b)]
                break
            for val,ref in zip((a,b),rows[j]):
                for k,x in ref.items():
                    y=(val.get(k,0)-q*x)%P
                    if y:val[k]=y
                    else:val.pop(k,None)
        if not a:out.append({cols[i]:x for i,x in b.items()})
    return out

def block(v,d):
    ans=Counter()
    for w,c in v.items():
        x=w[0]
        for j,y in enumerate(w[1:],1):
            if sum(y)!=d:continue
            for s in product(*(range(min(k,d)+1) for k in x)):
                if sum(s)!=d:continue
                value=c*prod(comb(h,i) for h,i in zip(x,s))
                ans[add(y,s),(subtract(x,s),)+w[1:j]+w[j+1:]]+=value
    return {i:t%P for i,t in ans.items() if t%P}

def central(v,shift):
    u=Counter()
    for (z,w),c in v.items():
        u[z,w]-=c*shift
        for a,t in operator(w):u[z,a]+=c*t
    return {i:t%P for i,t in u.items() if t%P}

def symmetric(v):
    # Kernel = tensors fully symmetric in all other letters.
    # Use residual quadratic or cubic slots. The cross transposition sum
    # on all residual non-donor letters has top eigenvalue binom(L,2).
    u=Counter()
    for (z,w),c in v.items():
        if len(w)<=2:continue
        x=w[0]
        tail=w[1:]
        u[z,w]-=c*comb(sum(map(sum,tail)),2)
        # Add a dummy degree-zero first group in operator().
        for a,t in operator(((0,)*len(x),)+tail):
            u[z,(x,)+a[1:]]+=c*t
    return {i:t%P for i,t in u.items() if t%P}

def special(m):
    return [(2*m-2,2,1)]+([(7,4)] if m==5 else [])

def test_image(f,n,d):
    v=block(f,d)
    for lab in special(n-d):
        v=central(v,content(lab))
    return symmetric(v)

@cache
def words(tail,d,low=()):
    if not d:return ((),)
    a=[]
    for u in product(*(range(min(i,d[0])+1) for i in tail)):
        v=(d[0]-sum(u),)+u
        if v[0]<0 or v<low:continue
        for rest in words(subtract(tail,u),d[1:],v):
            a.append((v,)+rest)
    return tuple(a)

def pivot_basis(n,lam):
    d=(2,)*((n+1)//2) if n%2 else (2,)*((n-2)//2)+(3,)
    out=[]
    sizes=d
    # Handle the possible cubic separately, then sort all the slots.
    t=lam[1:]
    if sizes[-1]==3:
        cubics=[(3-sum(v),)+v for v in product(*(range(min(3,j)+1) for j in t)) if sum(v)<=3]
        pairs=sizes[:-1]
    else:cubics=[()];pairs=sizes
    for c in cubics:
        u=subtract(t,c[1:]) if c else t
        for pp in words(u,pairs):
            w=tuple(sorted(pp+((c,) if c else ())))
            x=lam
            for y in w:x=subtract(x,y)
            if min(x)>=0:out.append((x,)+w)
    assert len(out)==len(set(out))
    return out

def shapes(n):
    for special_label in special(n-2):
        a=special_label+(0,)
        for tail in product(*(range(y,x+1) for x,y in zip(a,a[1:]))):
            lam=(2*n+1-sum(tail),)+tuple(x for x in tail if x)
            if lam[0]>=max(n,a[0]):yield lam

def test(n):
    total=highest=remaining=0
    survivors=[]
    for lam in sorted(set(shapes(n))):
        cols=pivot_basis(n,lam)
        high=nullspace(cols)
        e=Eliminate()
        for f in high:
            col={}
            for d in ([2,3] if n%2==0 else [2]):
                for u,x in test_image(f,n,d).items():col[(d,u)]=x
            e.add(col)
        k=len(high)-len(e.rows)
        allowed=int(len(lam)<=2)+int(lam in special(n))
        assert int(len(lam)<=2)<=k<=allowed,(n,lam,len(cols),len(high),k,allowed)
        if k:survivors.append((lam,k))
        highest+=len(high)
        remaining+=k
        total+=len(cols)
    print(n,len(set(shapes(n))),total,highest,remaining,flush=True)
    print("upper bounds",*survivors)
    operator.cache_clear();words.cache_clear()
if __name__=='__main__':
    assert all(P%i for i in range(2,isqrt(P)+1))
    print('prime',P)
    print('n types weight-columns highest upper-bound')
    for n in range(7,17):test(n)

"""Exact Laurent identities for the three followed by ones."""
from collections import Counter, defaultdict
from functools import cache


def term(t, plus=(), minus=()):
    out=t.copy()
    out.update(plus)
    out.subtract(minus)
    return out


# Linear forms in X, k, d, 1.
A=(1,1,0,0)
B=(1,1,1,0)
X=(1,0,0,0)
Y=(1,0,1,0)
M=(2,1,1,-2)
K=(0,1,0,0)
D=(0,0,1,0)
ONE=(0,0,0,1)
TWO=(0,0,0,2)


def shift(t,i): return (*t[:3],t[3]+i)


def ratio(t,i):
    if i<0:return Counter({shift(t,r):-1 for r in range(i+1,1)})
    return Counter(shift(t,r) for r in range(1,i+1))


def base(m,l,r,j):
    f=ratio(M,m)
    for t,i in [(X,l),(Y,r),(K,j)]:
        f.subtract(ratio(t,i))
    return f


def raw(s):
    def c(h,j):
        if s:return base(2-h+j,j-h,j,-j)
        return base(2-h+j,j,j-h,-j)
    def l(i): return shift(B if s else A,i)
    yield term(c(2,0),[l(0),l(1)],[TWO])
    yield term(c(1,0),[l(-1)])
    yield term(c(2,1),[l(0),l(-1)])
    yield term(c(1,1),[l(-2)])
    yield term(c(2,2),[l(-1),l(-2)],[TWO])


def hook_two(e):
    return term(base(1-e,-1-e,-1-e,e-1),[D],[A,B])


def table(n):
    x1,x2=shift(X,1),shift(X,-2)
    d1,d2,d3=shift(D,-1),shift(D,-2),shift(D,-3)
    k1,k2,k3=shift(K,-1),shift(K,-2),shift(K,-3)
    if n==1:
        return [
            (0,0,-1,-1,-1,Y,d3),
            (0,1,-1,-1,-1,k3,d1),
            (0,1,0,0,-1,TWO,k1),
            (1,0,-1,-1,-1,x2,shift(D,1)),
            (1,0,0,0,-1,TWO,x1),
            (1,1,-1,-1,-1,k1,d1)]
    if n==2:
        return [
            (0,0,0,0,-1,shift(Y,-2)),
            (0,0,0,-1,-1,shift(A,-1),d3),
            (0,1,-1,-1,-1,k2,D),
            (0,1,-1,0,-2,TWO,shift(X,-1)),
            (0,1,0,-1,-1,d2,D),
            (1,0,-1,-1,-1,shift(X,-1),shift(D,2)),
            (1,0,0,0,-2,TWO),
            (1,1,-1,0,-2,shift(X,-1),d2)]
    if n==3: return [
        (0,0,-1,0,-2,TWO,shift(M,2)),
        (0,0,-1,0,-2,K,d2),
        (0,1,-1,-1,-1,k3,d1),
        (0,1,0,0,-2,shift(B,-2)),
        (1,0,-1,-1,-1,shift(X,-1),shift(D,2)),
        (1,0,-1,-1,-1,d2,(1,2,0,-1)),
        (1,0,0,0,-2,TWO)]


    if n==4: return [
        (0, 0, -1, 0, -1, (1, 0, 0, -2), (2, 1, 0, -2)),
        (0, 0, -1, -1, -1, (-1, -1, 1, 1), (2, 1, 1, -4)),
        (0, 0, 0, -1, -1, (1, 1, 1, 0), (2, 2, 0, -4)),
        (0, 1, 0, 0, -1, (0, 0, 0, 2), (0, 1, 0, -1)),
        (1, 0, 0, 0, -2, (1, 1, 0, -2), (1, 1, 0, -1)),
        (1, 1, -1, -1, -1, (-1, 0, 1, 1), (1, 1, 0, -3)),
    ]
    if n==5: return [
        (0, 0, -1, 0, -1, (0, -1, 1, -1), (1, 0, 1, -1)),
        (0, 0, -1, -1, -1, (0, 0, 0, 2), (1, 2, 0, -1)),
        (0, 1, 0, 0, -1, (0, 0, 0, 2), (0, 1, 0, -1)),
        (1, 0, -1, -1, -1, (0, 0, 1, 0), (1, 0, 0, -3)),
        (1, 0, 0, 0, -2, (1, 1, 0, -2), (1, 1, 0, -1)),
        (1, 1, -1, -1, -1, (0, 0, 1, -2), (0, 1, 0, 0)),
    ]
    if n==6: return [
        (0, 0, -2, 0, -1, (0, 0, 1, 1), (1, 0, 0, -2)),
        (0, 0, -1, -1, -1, (0, -1, 1, 0), (1, 1, 1, -3)),
        (0, 1, 0, 0, -1, (0, 0, 0, 2), (0, 1, 0, -1)),
        (1, 0, 0, 0, -2, (1, 1, 0, -2), (1, 1, 0, -1)),
        (1, 1, -1, 0, -2, (-1, 0, 1, 1), (0, 0, 0, 2)),
    ]
    if n==7: return [
        (0,0,-1,-1,-1,d3,Y),
        (0,0,0,0,-1,TWO,shift(Y,-1)),
        (0,1,-1,0,-2,TWO,shift(X,-1)),
        (0,1,0,-1,-1,TWO,TWO),
        (1,0,-1,-1,-1,shift(D,1),x2),
        (1,0,0,0,-2,TWO),
        (1,1,-1,0,-2,d2,shift(X,-1)),
        ("C-",Y,shift(A,-2)),
    ]
    if n==8: return [
        (0,0,-1,0,-1,d2,shift(B,-2)),
        (0,0,0,0,-1,TWO,(1,2,1,-1)),
        (1,0,-1,0,-2,TWO,(0,1,1,0)),
        (1,0,0,0,-2,TWO),
        ("C-",d1,k3),
        ("C",d3,k1),
        ("W",x2,B),
    ]
    if n==9: return [
        (1,0,-1,-1,-1,TWO,x2),
        (0,1,0,0,-2,TWO,A),
    ]
    if n==10: return [
        (1,0,-2,-1,-1,TWO,A),
        (1,0,-1,-1,-1,TWO,shift(X,-3)),
        (0,1,0,-1,-2,TWO,shift(X,3)),
        (0,2,0,0,-3,TWO,x1),
    ]
    raise ValueError(n)


def hook_three(e,n):
    # Shift k by e, so both X and Y decrease by e.
    for row in table(n):
        if isinstance(row[0],str):
            assert e==0
            label,*strings=row
            f=Counter([D,K])
            if label!="W":
                f.subtract([shift(A,-1),shift(B,-1)])
                f.update([X,Y] if label=="C" else [shift(M,1),shift(K,-1)])
            yield term(f,strings)
            continue
        s,h,t,i,j,*strings=row
        if s: f=base(h-e,i-e,h-2-t-e,j+e)
        else: f=base(h-e,h-2-t-e,i-e,j+e)
        f.update(ratio(shift(A if s else B,t),i+j-t))
        yield term(f,[shift(z,e*(z[1]-z[0])) for z in strings])


@cache
def polynomial(terms):
    if not terms:return {(0,0,0,0):1}
    r,s,t,h=terms[-1]
    nxt=defaultdict(int)
    for (a,b,c,d),v in polynomial(terms[:-1]).items():
        nxt[a+r,b+s,c+t,d+h]+=v
        nxt[a-r,b-s,c-t,d-h]-=v
    return {k:v for k,v in nxt.items() if v}


def expand(terms):
    den=Counter()
    for _,x in terms:den|=-x
    degree=max(sum(x.values()) for _,x in terms)
    sides=[defaultdict(int),defaultdict(int)]
    for sign,x in terms:
        y=term(x,den)
        y[ONE]+=degree-sum(x.values())
        assert min(y.values())>=0
        for key,v in polynomial(tuple(sorted(y.elements()))).items():
            sides[sign<0][key]+=v
    l,r=({k:v for k,v in side.items() if v} for side in sides)
    assert l==r and l
    return len(l)


def symbolic():
    terms=[]
    for s in range(2):
        for j in (0,1):
            c=base(1+j,j-s,j-1+s,-j)
            terms.append((1-2*s,term(c,[shift(B if s else A,-j)])))
    for j in range(3):
        terms.append((-1,term(hook_two(-j),[TWO] if j==1 else [])))
    print('y, common Laurent terms',expand(terms))
    for n in (1,):
        terms=[(1-2*s,term(t,[TWO])) for s in range(2) for t in raw(s)]
        for j in range(3):
            w=[TWO] if j==1 else []
            for t in hook_three(-j,n):
                terms.append((-1,term(t,w)))
            terms.append((-1,term(hook_two(-j),w+[TWO,TWO])))
            terms.append((-1,term(hook_two(1-j),w+[TWO])))
        print('y^2, table',n,'common Laurent terms',expand(terms))
        polynomial.cache_clear()


def evaluate(t,x,k,d):
    return sum(a*b for a,b in zip(t,(x,k,d,1)))


def row_data(row,x,k,d):
    s,h,t,i,j,*strings=row
    v=tuple(evaluate(z,x,k,d) for z in strings)
    y=x+d
    if s:x,y=y,x
    return (y+k+t,x+h-2-t),(y+i,k+j),v



def specialize(terms,d):
    out=[]
    for sign,t in terms:
        q=Counter()
        for (a,b,c,f),r in t.items():
            q[a,b,0,f+c*d]+=r
        out.append((sign,q))
    return out


def compare():
    for n in range(2,11):
        terms=[(1,t) for t in hook_three(0,1)]
        terms.extend((-1,t) for t in hook_three(0,n))
        if n>=9:
            terms=specialize(terms,n-8)
        print("Table 1 vs",n,"common Laurent terms",expand(terms))
        polynomial.cache_clear()
    # d=2 and X=2. Multiply by [4]! before expansion.
    def a(i):return shift(A,i)
    def b(i):return shift(ONE,i-1)
    def double(i):return (2,2,0,i)
    def run(i,j):return [a(h) for h in range(i,j+1)]
    factorial=[b(h) for h in range(1,5)]
    terms=[
        (1,Counter([a(0)]+run(-1,2))),
        (-1,Counter([b(4)]+run(0,2))),
        (-1,Counter([a(-3),double(-6)]+factorial)),
        (-1,Counter([a(2),double(-5)]+factorial)),
        (-1,Counter([b(8),b(4)]+run(-3,-1))),
        (-1,Counter([a(8)]+run(-3,0))),
    ]
    print("Boundary X=2, d=2 common Laurent terms",expand(terms))


if __name__=="__main__":
    symbolic()
    compare()

"""Integer arithmetic and combinatorial assignments in Proof.md."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import accumulate, combinations_with_replacement
from random import Random
assert __debug__

stats=Counter()


class Inputs:
    def __init__(self,a,mu,G):
        self.a,self.mu,self.G=a,mu,G
        self.h,self.M,self.d=len(mu),mu[0],sum(mu)
        self.D0=self.M-a
        self.A=self.h-G+1
        self.S=(0,)+tuple(accumulate(mu))
        assert tuple(sorted(mu,reverse=True))==mu
        assert 1<=G<=self.D0 and 1<=self.h<a and mu[-1]>=1

    @lru_cache(None)
    def bound(self,w,distinct):
        assert w>=1
        p=0
        while self.a+1+(p+1)*w+distinct*(p+1)*p//2<=self.S[min(self.h,p+2)]:
            p+=1
        return p

    def F(self,w): return self.bound(w,1)
    def B(self,w): return self.bound(w,0)

    def criterion(self,c,D,e,f):
        # D=0 means Section 6.2, the original increments.
        A=self.A if D else self.h
        if not(1<=c<e<=f<=self.a+1-D and D>=0 and e>=self.D0
               and self.d+self.M<=self.a*c and A-f>=max(c,self.B(e))):
            return None
        if D==0 and self.mu[1]+self.D0>self.a+1:
            return None
        x0=A+1-f
        E=self.F(x0)
        Q=self.F(self.a+2-D)
        chi=int(x0<=f)
        if not D:
            return f-e+1-E-chi,E+1+chi
        lower=lambda s:max(e,s+self.B(self.a+2-s))
        direct=sum(max(0,f-lower(s)+1-E-chi) for s in range(Q+1,D+1))
        return direct,D*(E+1+chi)

    def simple(self):
        for p in range(1,self.h//6+1):
            for D,A,m in [(2*p,self.A,3),(0,self.h,2)]:
                if self.S[p+1]>=self.a+1+p*(m*p+1): continue
                if D==0 and self.mu[1]+self.D0>self.a+1: continue
                for extra in (0,3):
                    c=m*p+extra
                    width=3*p if D else 2*p+1
                    if A<2*c+width or A-self.D0+1<c+width: continue
                    if extra:
                        assert self.d+self.M<=self.a*c
                    elif self.d+self.M>self.a*c:
                        continue
                    rule=c,D,max(c+1,self.D0),A-c
                    direct,reverse=self.criterion(*rule)
                    assert direct>=reverse
                    yield rule


def possible(inp,c,D,g,j,k,alpha):
    i=inp.a+inp.G-g
    n=inp.a+g if D else inp.a
    m=j-k-1-len(alpha)
    if m<0 or k<0 or j>n or any(not(c<v<=i) for v in alpha):
        return None
    mass=inp.d-i-sum(alpha)-k
    if not(2*m<=mass<=c*m):
        return None
    low=() if m==0 else tuple(mass//m+(t<mass%m) for t in range(m))
    degrees=(i,)+tuple(sorted(alpha,reverse=True))+low+(1,)*k
    if any(d>bound for d,bound in zip(accumulate(degrees),inp.S[1:])):
        return None
    assert j>=inp.h and j-k>=inp.h-1
    return low


def maps(inp,rule,g,j,alpha,k,low,records=None):
    c,D,e,f=rule
    direct,reverse=inp.criterion(*rule)
    a=inp.a
    i=a+inp.G-g
    N=a+g+1 if D else i
    delta=i-N
    x0=(inp.A if D else inp.h)+1-f
    assignments=0
    for s in (range(1,D+1) if D else (0,)):
        u=i-s if D else a
        if u+1 in alpha:
            stats['threshold excluded']+=1
            continue
        dlt=sum(v>u for v in alpha)
        old=tuple(v-(v>u) for v in alpha)
        if D:
            assert dlt<=inp.B(a+2-s)
        else:
            assert not dlt
        assert len(set(old))==len(set(alpha))
        emin=max(e,s+inp.B(a+2-s)) if D else e
        for y in range(emin,f+1):
            z=N-j-1
            x=i-z-y
            X=x+dlt
            if X in old or X==y:
                stats['receiver excluded']+=1
                continue
            assert min(x,y)>c and x>=x0 and max(X,y)<=u
            assert x-k>=inp.B(e)>=sum(e<=v<=f for v in alpha)
            assert i+y>inp.M
            beta=tuple(sorted(old+(X,y)))
            assert max(beta)<i and len(beta)+len(low)+k+z==N
            assert sum(beta)+sum(low)+k+z==inp.d
            assert sum(v>=x0 for v in set(beta))<=inp.F(x0)+1+int(x0<=f)
            temp=list(beta)
            temp.remove(X)
            before=tuple(v+(v>u) for v in temp)
            xr=X-sum(v>u for v in temp)
            original=list(before)
            original.remove(y)
            assert tuple(original)==tuple(sorted(alpha)) and xr+y-1-delta==j
            if dlt:
                stats['shifted nonempty']+=1
            if y in alpha:
                stats['repeated inserted y']+=1
            assignments+=1
            if records is not None:
                key=(beta,s,X,low,k+z)
                vals=records[key]
                assert y not in vals
                vals[y]=(i,x,k,before)
    assert assignments>=direct>=reverse>0,(rule,g,j,alpha,direct,assignments)
    stats['staircase assignments' if D else 'original assignments']+=assignments
    stats['input profiles']+=1


def collisions():
    sample=Inputs(84,(89,87,24,24)+(3,)*68,3)
    rule=21,14,22,49
    direct,reverse=sample.criterion(*rule)
    assert direct>=reverse
    records=defaultdict(dict)
    for g in (0,2):
        i=sample.a+sample.G-g
        for large in ((),(i,),(i-2,)):
            for medium in combinations_with_replacement((22,23,24,25),2):
                alpha=large+medium
                for j in range(sample.h+1,sample.h+6):
                    k=j-sample.h-1
                    low=possible(sample,*rule[:2],g,j,k,alpha)
                    if low is not None:
                        maps(sample,rule,g,j,alpha,k,low,records)
        for (beta,s,X,low,t),vals in records.items():
            if len(vals)<2:
                continue
            stats['simultaneous distinct y groups']+=1
            for y1,y2 in combinations_with_replacement(tuple(vals),2):
                if y1==y2: continue
                i1,x1,k1,before1=vals[y1]
                i2,x2,k2,before2=vals[y2]
                assert (i1,x1,before1)==(i2,x2,before2)
                common=list(before1)
                common.remove(y1)
                common.remove(y2)
                degree=x1+t+sum(before1)
                primitive=degree-sum(common)-min(k1,k2)
                assert primitive>=i1+max(y1,y2)>sample.M
                stats['common primitive pairs']+=1
        records.clear()


def broad_profiles():
    rand=Random(20261230)
    for _ in range(400):
        a=rand.randint(24,140)
        h=rand.randint(14,a-1)
        G=rand.randint(1,min(h//8,6))
        D0=rand.randint(G,max(G,h//3))
        A=h-G+1
        p=max(1,A//9)
        M=a+D0
        old=[rand.randint(2,max(2,min(3*p,8))) for _ in range(h-1)]
        for j in range(rand.randrange(p+1)):
            old[j]=rand.randint(3*p+1,M)
        mu=(M,)+tuple(sorted(old,reverse=True))
        inp=Inputs(a,mu,G)
        vals=list(inp.simple())
        c=(inp.d+inp.M+a-1)//a
        if c>=2:
            for D,e,f in [(max(1,A//6),max(c+1,D0,A//4),A//2),
                          (max(1,A//5),max(c+1,D0,A//4),3*A//5)]:
                pair=inp.criterion(c,D,e,f)
                if pair and pair[0]>=pair[1]:
                    vals.append((c,D,e,f))
        if not vals: continue
        stats['random tails meeting criterion']+=1
        rule=rand.choice(vals)
        c,D,e,f=rule
        for _ in range(14):
            g=rand.randrange(G)
            n=a+g if D else a
            i=a+G-g
            j=rand.randint(h,n)
            k=rand.randint(0,j-h+1)
            alpha=tuple(min(i,v) for v in mu[1:] if v>c)
            if alpha and rand.randrange(2):
                alpha=alpha[:rand.randrange(len(alpha)+1)]
            low=possible(inp,c,D,g,j,k,alpha)
            if low is not None:
                maps(inp,rule,g,j,alpha,k,low)


def arithmetic():
    for h in range(9,171):
        for D0 in range(2,h):
            for a in (h+1,h+2,2*h,10*h):
                value=a*(h-1)-2*(a+D0)-(h-1)*(h-D0)
                assert value==(h-3)*(a-h+D0-2)-6 and value>=0
                stats['one-marker endpoint checks']+=1
        for G in range(1,h):
            A=h-G+1
            for p in range(1,A//9+1):
                for extra in (0,3):
                    if A<9*p+2*extra: continue
                    for D0 in {G,3*p,3*p+1,A-6*p+1-extra}:
                        if not(G<=D0<=A-6*p+1-extra): continue
                        f=A-3*p-extra
                        e=max(3*p+extra+1,D0)
                        assert f-e+1>=3*p
                        assert (p+1)*2*p>=2*p*(p-1+2)
                        for a in (h+1,2*h):
                            if extra:
                                assert a+3*p*h-2*p+a+D0<=a*(3*p+3)
                            else:
                                assert a+1+3*p*p+a+D0<=a*3*p
                        stats['prefix and area endpoints']+=1
                        if p==1:
                            stats['including p=1']+=1


if __name__=='__main__':
    arithmetic()
    collisions()
    broad_profiles()
    assert stats['common primitive pairs']>0 and stats['shifted nonempty']>0
    for label,n in stats.items():
        print(label,n)
    print('All integer and profile checks passed.')

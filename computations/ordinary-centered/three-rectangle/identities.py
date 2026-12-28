"""Compare the pairs with the alternating characters and marked partition sums."""
from math import comb
from collections import Counter
import sys
sys.path.insert(0,"../rectangular-correction")
from correction import parameters,split,clean,add
from partitions import polynomials
from character import G,mul,hw

def check(a,b,row,original,stats):
    g,t,M,beta=row
    n,H=t-1,g-1
    K=M-H
    x,y=a-M-t,b-M-t
    C=t*g+comb(t,2)
    c0=M*M+2*t*K-t+beta+1
    expected=polynomials(b,a,g,t,M)
    expected.subtract(polynomials(a,b,g,t,M))
    total=Counter()
    chars=Counter()

    def piece(F,J,sign=1,part=None):
        E=a*b+beta+1-2*J-(len(F)-1)
        assert E>=1
        for i,w in enumerate(F):
            total[J+i]+=sign*w
            for k,f in ((J+i,1),(a*b+beta+1-J-i,-1)):
                order=a*b+beta-2*k
                if order<0:continue
                chars[order]+=f*sign*w
                if part is not None:part[order]+=f*sign*w
        return E

    def pair(u,v,s,h,J):
        part=Counter()
        A=mul(G(n,u+s),G(v,n+u+s+h))
        B=mul(G(n,v+s),G(u,n+v+s+h))
        E=piece(A,J,1,part)
        d=v-u
        F=piece(B,J+(d if s else 0),-1,part)
        assert F-E==(s+h-2*int(s>0))*d
        lower=(M-1)*u+c0-(t+1)*s+(K-s if s else M-g)*v
        assert E>=lower>n+u+s+h
        if s:assert lower==E
        assert min(part.values(),default=0)>=0,(a,b,row,u,v,s)
        stats["outer pairs" if s else "interior pairs"]+=1

    if x<0:
        if y>=0:
            for j in range(x+K+1):
                piece(mul(G(n,j),G(y,j+n+g)),C+j)
                stats["one-sided products"]+=1
    else:
        for u in range(x+1):
            for v in range(x+1,y+1):
                pair(u,v,0,H,C+u+v)
        for s in range(1,K+1):
            pair(x,y,s,g,C+x+s)
    assert total==expected
    assert chars==Counter(hw(original)),(a,b,row)
    stats["alternating and marked identities"]+=1
    stats["orders including zero coefficients"]+=1+(a*b+beta)//2

def main():
    stats=Counter()
    for t0 in range(3):
        for row,(g,t,M,beta) in enumerate(parameters(3+t0)):
            K=M-g+1
            c0=M*M+2*t*K-t+beta+1-(t+1)*K
            assert c0-(t-1+K+g)==(1,6,17,13)[row]+(5,6,12,11)[row]*t0+2*t0*t0
            assert c0+(M-1)*(4+t0-M-t)==(3,6,9,5)[row]+(3,3,6,5)[row]*t0+t0*t0
            stats["quadratic identities at 0,1,2"]+=2
    for r in range(3,10):
        for a in range(r+1,2*r+6):
            for b in range(a+1,a+7):
                for row,L,R in zip(parameters(r),split(r,b,a),split(r,a,b)):
                    check(a,b,row,clean(add(L,R,-1)),stats)
    for k,v in sorted(stats.items()):print(k,v)
if __name__=='__main__':main()

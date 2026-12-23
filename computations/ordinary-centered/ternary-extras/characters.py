"""Exact crossing expansions with positive labels and arbitrary missing rows."""
from functools import cache
from pathlib import Path
from collections import Counter
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ternary-exterior'))
from check import reference,splits,correction
from cluster import parts
assert __debug__


@cache
def choices(c,s,t,v,i,P,gain):
    # Exactly s distinct choices and t symmetric choices before contraction.
    if min(s,t,v,i)<0 or v+i+sum(P)>s*(c-1)+t*c:
        return 0
    if s+t==0:
        return int(v+i+sum(P)==0)
    count = s if s else t
    val = 0
    for l in range(1,count+1):
        sign = -1 if s and l%2==0 else 1
        for j,P0 in splits(P,l):
            cap = c-int(s>0)-j
            S,T = (s-l,t) if s else (s,t-l)
            for vi in range(min(cap,v//l)+1):
                low = int(gain and s==0 and j==0 and vi==0)
                for ii in range(low,min(cap-vi,i//l)+1):
                    val += sign*choices(c,S,T,v-l*vi,i-l*ii,P0,gain)
    assert val>=0 and val%count==0
    return val//count


@cache
def contracted(L,h,M,Q,gamma,reverse):
    # Undo the normalization of the positive letters. The y/z powers from
    # a negative contraction with a positive label are counted by j.
    out = Counter()
    # Delay discarding negative x,u powers until all reversed crossings act.
    pad = L+sum(gamma)+3
    for (v,i,P,_),b in correction(M+pad,Q+pad,gamma,(),True):
        v,i = v-pad,i-pad
        for j,P0 in splits(P,1):
            for ell in range(-L,h+1):
                s,t = L+ell,h-ell
                if ell<j and reverse==0:
                    continue
                # ell=j+du+dx+d0 is the total signed degree of the crossings.
                for du in (range(-L-j,0) if reverse>=3 else range(i+1)):
                    for dx in (range(-L-j-max(i,0),0) if reverse>=2 else range(v+1)):
                        d0 = ell-j-du-dx
                        if (d0<0)!=(reverse>=1):
                            continue
                        sign = 1 if (ell+reverse)%2==0 else -1
                        out[s,t,v-dx,i-du,P0] += b*sign
    return tuple((p,b) for p,b in out.items() if b)


def marked(n,c,L,M,Q,gamma,gain=False,reverse=0):
    return sum(b*choices(c,*key,gain)
               for key,b in contracted(L,n-L,M,Q,gamma,reverse))


def oracle(n,c,L,M,Q,gamma):
    mu = (M+1,Q+1)+tuple(p+1 for p in gamma)+(1,)*(L-3-len(gamma))
    A = n*c-sum(mu)
    assert A>=M+1>=Q+1>=gamma[0]+1
    return reference((A,)+mu,n,c)


def main():
    total = Counter()
    for n,c in ((5,5),(6,6),(7,6),(8,7)):
        seen = Counter()
        for L in range(4,n+1):
            for m in range(1,5):
                for gamma in parts(m):
                    if len(gamma)>L-3:
                        continue
                    for Q in range(gamma[0],min(4,14-m-L)+1):
                        for M in range(Q,min(12,(n*c-L-Q-m)//2)+1):
                            a = (L,M,Q,gamma)
                            base = oracle(n,c,*a)
                            gain = oracle(n+1,c,*a)-base
                            loss = oracle(n,c+1,*a)-base
                            assert base==marked(n,c,*a), (n,c,a,base)
                            assert gain==marked(n+1,c,*a,True)>=0
                            assert loss==marked(n,c+1,*a)-base
                            seen['steps'] += 1
                            seen['positive-base'] += base>0
                            seen['positive-gain'] += gain>0
                            seen['nonzero-change'] += loss!=0
                            seen['several-positive-rows'] += len(gamma)>1
                            seen['deficits-and-positive'] += n>L
                            if m<=2 and (M+Q)%5==0 and M<=9:
                                for r in range(1,4):
                                    b = marked(n,c,*a,False,r)
                                    assert b==base,(n,c,a,r,b,base)
                                    assert gain==marked(n+1,c,*a,True,r)
                                    seen['reversed-identities'] += 2
        print('n c',n,c,'steps',seen['steps'],'positive gain',seen['positive-gain'])
        total.update(seen)
        choices.cache_clear()
        contracted.cache_clear()
    for k,n in sorted(total.items()):
        print(k,n)
    assert min(total.values())>0


if __name__=='__main__':
    main()

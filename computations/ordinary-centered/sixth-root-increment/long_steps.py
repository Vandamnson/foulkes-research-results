"""Stream long staggered schedules and check decoding multiplicities.

Only upper levels are streamed here. The script spacing.py includes the
meeting and the lower levels, with full inversion of complete small chains.
"""
from math import comb


def run(k,m,s,J,ell=200):
    e=1+s//k
    Q=m//ell-k+1
    assert Q>=k
    L=2*J*e
    D=Q*ell*L//2
    # Groups are numbered bottom to top.
    amounts=[0]*(2*k)
    peak=ties=high=0
    supply=s//e
    assert supply<k
    assert comb(2*k+supply,2*k)<=comb(3*k,k)<=2**(3*k)
    for t in range(m):
        interval,pos=divmod(t,ell)
        lo=max(0,interval-Q+1)
        hi=min(k,interval+1)
        active=max(0,hi-lo)
        peak=max(peak,active)
        oldtotal=0
        choices=1
        prev=D
        for u in range(lo,hi):
            # Mirror paired interior steps for a balanced positive walk.
            x=(37*(u+1)+101*interval+min(pos,ell-pos-1))%(J+1)
            if not pos or pos==ell-1:
                x=0
            if pos>=ell//2:
                x=2*J-x
            x*=e
            A=amounts[2*u]
            B=amounts[2*u+1]
            assert A+x<=B and B+L-x<=prev
            prev=A
            amounts[2*u]=A+x
            amounts[2*u+1]=B+L-x
            # Give an old decrement of size e to at most s//e pairs.
            d=e*int(u-lo<supply)
            a=x+d
            b=L-x
            lower=max(0,L-b)
            upper=min(L,a)
            size=1+(upper-lower)//e
            assert lower<=x<=upper and (x-lower)%e==0
            choices*=size
            oldtotal+=d
        assert oldtotal<=s and choices<=2**(oldtotal//e)
        ties+=int(choices>1)
        high=max(high,choices)
    assert amounts==[D]*(2*k) and peak==k
    print('m',m,'k',k,'Q',Q,'spacing',e,'peak active',peak,
          'ambiguous steps',ties,'peak options',high)


if __name__=='__main__':
    run(32,12999,31,5)
    run(48,19427,48*19-1,37)
    run(64,25600,(1<<160)+123,(1<<40)+1)

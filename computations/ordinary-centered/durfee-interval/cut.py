"""Simultaneous cuts determined before moving the last retained row."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
assert __debug__


def check(k,d,r,mode,step,tally):
    a=2**90
    U=2**60
    n=a+step
    rows=[(3*U,9*U//10,2*U//3)[min(i,2)] if mode==0 else
          U*(2*k-i)//k for i in range(k-2)]
    rows[0]=a
    top=[]
    for i in range(d):
        side=9*U//10 if mode==0 else U*(d+i+1)//(d+1)
        top.append((side,a-k-side,a//2)[i%3])
    top.sort(reverse=True)
    seq=[a-k]+top+[0]
    tail=Counter({r+i:seq[i]-seq[i+1] for i in range(d+1)})
    tail[r+d]-=1
    tail[r+d+2**24]+=1
    tail[0]+=step
    events=rows+[min(u,n-u) for u in top]
    marks=sorted([U,2*U]+[v for v in events if U<v<2*U])
    length,cut=max((y-x,Q(x+y,2)) for x,y in zip(marks,marks[1:]))
    tau=Q(1,100*(k+d+1))
    assert min(abs(u-cut) for u in events)>=Q(U,4*(k+d+1))
    t=2+sum(u>=cut for u in rows)
    assert 3<=t<=k and rows[t-3]>=(1+4*tau)*cut
    below=tail.copy()
    below.update(rows[t-2:])
    assert sum(below.values())==n-t
    actual=[sum(f for v,f in below.items() if v>=r+j)
            for j in range(1,d+1)]
    assert all(0<=h-u<=k-t for h,u in zip(actual,top))
    retained=[h for h in actual if min(h,n-h)>=cut]
    c=r+sum(n-h<cut for h in actual)
    m=len(retained)
    assert all(min(h,n-h)>=(1+4*tau)*cut for h in retained)
    gamma={v-c-m:f for v,f in below.items() if v>c+m and f}
    xi={c-v:f for v,f in below.items() if v<c and f}
    D=sum(i*f for shape in (gamma,xi) for i,f in shape.items())
    assert D<=2*(k-t+d)*U+step*r+2**24
    assert all(max(sum(sh.values()),max(sh,default=0))<=(1-tau)*cut for sh in (gamma,xi))
    assert D-c==sum((max(0,v-c-m)+max(0,c-v))*(f-int(v==0)) for v,f in below.items())
    for l in sorted({0,m//2,m}):
        j=c+l
        R=n-sum(f*abs(v-j) for v,f in below.items())
        prev=a-sum((f-step*int(v==0))*abs(v-j) for v,f in tail.items())
        assert R==prev-(j-1)*step-sum(abs(v-j) for v in rows[t-2:])
        assert n-(l*n-sum(retained[:l])+sum(retained[l:]))==R+D-l*t
        if j%2:
            assert R<=prev
            tally["odd cuts"]+=1
    tally["inputs"]+=1
    tally["changed leading rank"]+=t<k
    tally["both dimensions above half cut"]+=min(max(gamma),sum(gamma.values()))>cut/2
    tally["area above cut"]+=D>cut
    tally["maximum retained rows"]=max(tally["maximum retained rows"],t)
    tally["maximum retained columns"]=max(tally["maximum retained columns"],m)


if __name__=="__main__":
    tally=Counter()
    for case in product((3,5,17,65,257),(0,1,4,17,127,513),
                        (0,1,2**22),(0,1),(1,2**15)):
        check(*case,tally)
    assert min(tally.values())>0
    for label,value in sorted(tally.items()):
        print(label,value)

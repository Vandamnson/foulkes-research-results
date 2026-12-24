"""Test selection and the exact distance identities on compressed partitions."""
from math import isqrt
from fractions import Fraction as Q
from collections import Counter

assert __debug__


def check(k,d,r,style,step,stats):
    # Choose integer geometric scales with a long interval of possible cuts.
    K=2**24
    a=K**(4*(k+d+3))
    E=isqrt(a)
    n=a+step
    lower=a-k
    # Heights after the first k rows. Last columns can be exceptionally short.
    heights=[]
    for j in range(d):
        z=a//K**(2+j//2)
        if style==0:
            h=lower//2
        elif style==1:
            h=lower-z if j%2==0 else z
        elif style==2:
            h=lower-1 if j%2==0 else 1
        else:
            h=a//K**(j+1)
        heights.append(h)
    heights.sort(reverse=True)
    levels=[lower,*heights,0]
    suffix=Counter({r+j:levels[j]-levels[j+1] for j in range(d+1)})
    # Two distinct deviations, plus newly padded zeros.
    suffix[r+d]-=1
    suffix[r+d+E//4]+=1
    if r:
        suffix[r]-=1
        suffix[0]+=1
    suffix[0]+=step
    assert min(suffix.values())>=0
    assert sum(suffix.values())==n-k
    prefix=[a]+[a//K**(3+2*i if style==2 else i+1) if style<3 else a for i in range(k-3)]
    assert prefix[-1]>=max(suffix)
    def height(g,h):
        return sum(freq for val,freq in g.items() if val>=h)
    candidates=prefix[:]
    for j in range(1,d+1):
        h=height(suffix,r+j)
        candidates.append(min(h,n-h))
    # Average with ratio 2 in place of e. Compare all candidate cutoffs.
    J=6*(k+d+3)
    table=[]
    for level in range(J,2*J+1):
        cut=a>>level
        table.append((Q(sum(x for x in candidates if x<cut),cut),cut))
    assert sum(u for u,_ in table)<=2*len(candidates)
    relative,cut=min(table)
    assert relative<=Q(2*len(candidates),J+1)
    t=2+sum(v>=cut for v in prefix)
    assert 3<=t<=k
    c=r
    m=0
    for j in range(1,d+1):
        h=height(suffix,r+j)
        if n-h<cut:
            assert m==0
            c+=1
        elif h>=cut:
            m+=1
    suffix.update(prefix[t-2:])
    assert sum(suffix.values())==n-t
    retained=[height(suffix,c+j) for j in range(1,m+1)]
    assert all(min(v,n-v)*2>=cut for v in retained)
    D=sum(freq*(max(c-val,0)+max(val-c-m,0)) for val,freq in suffix.items())
    assert D<=relative*cut+k*c+d*k+E+step*r
    assert D<cut//2
    assert suffix[0]>=step
    old=suffix.copy()
    old[0]-=1
    assert D-c==sum(freq*(max(c-val,0)+max(val-c-m,0)) for val,freq in old.items())
    for j in range(m+1):
        width=c+j
        rn=n-sum(freq*abs(v-width) for v,freq in suffix.items())
        xi=j*n-sum(retained[:j])+sum(retained[j:])
        assert n-xi==rn+D-t*j
        ra=a-(n-rn-step*width)
        assert rn==ra-(width-1)*step
        stats["distance identities"]+=1
    stats["partitions"]+=1
    stats["dropped row"]+=t<k
    stats["absorbed column"]+=c>r
    stats["discarded column"]+=c+m<r+d
    stats["repeated retained heights"]+=m>len(set(retained))
    stats["most retained"]=max(stats["most retained"],m)


def main():
    stats=Counter()
    for k in (3,4,6,12):
        for d in (0,1,2,7,18,50):
            for r in (0,1,20,10**6):
                for style in range(4):
                    for step in (1,50,10**8):
                        check(k,d,r,style,step,stats)
    print("all counts include repeated shapes at different steps")
    for key,val in sorted(stats.items()):
        print(key,val)
    assert min(stats.values())>0


if __name__=="__main__":
    main()

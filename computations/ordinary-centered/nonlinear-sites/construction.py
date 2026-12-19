"""Construct and reverse marked profiles with arbitrary-precision counts."""
from collections import Counter
from itertools import accumulate
from random import Random


def degree(profile):
    return sum(d*m for d,m in profile.items())


def dominance(left,right):
    assert sum(left)==sum(right)
    n=max(len(left),len(right))
    def sums(seq):
        return accumulate(sorted(seq,reverse=True)+[0]*(n-len(seq)))
    assert all(x>=y for x,y in zip(sums(left),sums(right)))


def shift(profile,z,undo=False):
    if undo:
        out={d-(d<=z):m for d,m in profile.items()}
    else:
        assert z not in profile
        out={d+(d<z):m for d,m in profile.items()}
    assert len(out)==len(profile) and sum(out.values())==sum(profile.values())
    return Counter(out)


def fill(B,t):
    levels=list(range(320*t,448*t,2))
    assert sum(levels)==64*t*(384*t-1)
    copies,rem=divmod(B,sum(levels))
    counts=Counter({e:copies for e in levels})
    for e in levels:
        if rem>=e:
            counts[e]+=1
            rem-=e
    assert rem<448*t
    for e in levels:
        num=min(rem,counts[e])
        if num:
            counts[e]-=num
            counts[e+1]+=num
            rem-=num
    assert rem==0 and degree(counts)==B
    return +counts


def build(a,i,c,n,p,gamma,sigma,mode,rng):
    M=n+p+sum(sigma)
    t=M//c
    k=i-n
    l=sum(gamma.values())
    assert 0<=p<=a<i and 0<=2*n<=a and a>=1000*c
    assert c<=M and M*10**16<=c*c and all(c<v<=i for v in sigma)
    assert all(2<=v<=c for v in gamma) and 10000*l<=c
    base,extra=divmod(M,t+2)
    donors=[base+(j<extra) for j in range(t+2)]
    dominance([i,p]+sigma,[k]+donors)
    cuts=[]
    changed=gamma.copy()
    for j in range(512*t):
        z=rng.randint((c+15)//16,c//8)
        if j%7==0:
            z=(c+15)//16
        while z in changed:
            z+=1
        assert z<=c//8
        cuts.append(z)
        donor=j%len(donors)
        donors[donor]-=sum(m for v,m in changed.items() if v<z)
        assert donors[donor]*4>c
        changed=shift(changed,z)
    A=degree(changed)-degree(gamma)
    assert min(changed,default=c)>=512*t+2
    limit=c//(t*2**22)
    free=Counter()
    for e in range(128*t,256*t):
        count=(0 if mode==0 else limit-1 if mode==1 else rng.randrange(limit))
        if count:
            free[e]=count
    B=M+l-A
    reserved=free+fill(B-degree(free),t)
    marker=Counter({e+1:m for e,m in reserved.items()})
    u=sum(marker.values())
    delta=changed+marker
    assert 60*u<c and 50*sum(delta.values())<c and k-3*(l+u)>=c
    groups=[e*m for e,m in marker.items()]
    assert max(groups)*8<c
    dominance([k]+donors,[k-l-u]+groups)
    assert k-l-u+degree(delta)==i+p+sum(sigma)+degree(gamma)
    # Decode at fixed t and cutoff sequence, without using the input.
    bigger=Counter({v:m for v,m in delta.items() if v>=512*t+2})
    small=delta-bigger
    original=bigger.copy()
    for z in reversed(cuts):
        original=shift(original,z,undo=True)
    got=degree(small)-sum(small.values())-sum(original.values())+degree(bigger)-degree(original)
    digits=Counter({v-1:m for v,m in small.items() if 128*t<=v-1<256*t})
    assert digits==free and original==gamma and got==M
    assert got-n-sum(sigma)==p
    return len(cuts),u,len(delta)


def main():
    rng=Random(427)
    runs=steps=peak=types=0
    for c in (10**18+7,10**24,10**49+1):
        a=4000*c
        for t in (1,2,7,16):
            for mode in range(3):
                for variant in range(4):
                    i=a+1 if variant<3 else a*a
                    if variant==0:
                        n,p,sigma=0,t*c,[]
                        gamma=Counter()
                    elif variant==1:
                        n,p,sigma=0,0,[c+1]*t
                        gamma=Counter({2:c//10000})
                    elif variant==2:
                        n,p,sigma=c//3,c//3,[c+1]*(t-1)
                        p+=c//3+2
                        gamma=Counter({(c+15)//16:4,c//8:3,c:1,2:9})
                    else:
                        n,p,sigma=0,c-1,[t*c] if t>1 else [c+1]
                        if t==1:
                            p-=1
                        gamma=Counter(rng.randint(2,1000) for _ in range(36))
                        for j in range(6):
                            gamma[(c+15)//16-j]+=4
                    assert (n+p+sum(sigma))//c==t
                    s,u,r=build(a,i,c,n,p,gamma,sigma,mode,rng)
                    runs+=1
                    steps+=s
                    peak=max(peak,u)
                    types=max(types,r)
    print("profiles",runs,"forward and reversed cutoffs",steps)
    print("max new sites",peak,"max distinct degrees",types)


if __name__=="__main__":
    main()

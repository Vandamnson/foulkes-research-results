"""Check Lemma 3 against ordinary plethysm by a separate monomial count."""
from collections import Counter
from functools import cache
from itertools import product, permutations, combinations


@cache
def count(n,cap):
    # Site symmetric polynomials in x,y,z, including sites of degree zero.
    ans=Counter({(0,0,0,0):1})
    for i,j,k in product(range(min(22,cap)+1),range(7),range(4)):
        if i+j+k>cap:
            continue
        for (l,u,v,w),c in list(ans.items()):
            for t in range(1,n-l+1):
                if u+t*i>22 or v+t*j>6 or w+t*k>3:
                    break
                ans[l+t,u+t*i,v+t*j,w+t*k]+=c
    return {(i,j,k):c for (s,i,j,k),c in ans.items() if s==n}


@cache
def cycle(n,cap,u,v,w):
    # Fix the cycle containing a distinguished position, then remove it.
    if min(u,v,w)<0 or u+v+w>n*cap:
        return 0
    if not n:
        return int(u+v+w==0)
    c=0
    for l in range(1,n+1):
        for i in range(min(cap,u//l)+1):
            for j in range(min(cap-i,v//l)+1):
                for k in range(min(cap-i-j,w//l)+1):
                    c+=cycle(n-l,cap,u-i*l,v-j*l,w-k*l)
    assert c%n==0
    return c//n


def actual(n,a,m,y,z):
    W=count(n,a)
    vals=[n*a-m-y-z,m,y,z]
    assert vals==sorted(vals,reverse=True)
    value=0
    for pi in permutations(range(4)):
        if vals[0]+pi[0]<0:
            continue
        w=tuple(vals[j]+pi[j]-j for j in range(1,4))
        assert w[0]<=22 and w[1]<=6 and w[2]<=3
        value+=(-1)**sum(i>j for i,j in combinations(pi,2))*W.get(w,0)
    return value


def test():
    stats=Counter()
    example=None
    for a in range(5,11):
        for b in range(a+1,a+4):
            for r in (1,2):
                n=b-2*r
                for d in range(1,4):
                    lo=2*r*2*(d//2+1)
                    hi=2*r*2*(a//2)
                    W=count(n,d)
                    for m in range(lo,min(20,r*a)+1):
                        for y in range(1,6):
                            for z in range(min(3,y)+1):
                                if y>m or 2*m+y+z>a*b:
                                    continue
                                grades=[]
                                for u in range(m+1):
                                    M=m-u
                                    if M%2 or M<max(y+z,lo) or M>hi:
                                        continue
                                    c=W.get((u,y,z),0)-W.get((u,y+1,z-1),0)
                                    assert c>=0
                                    if c:
                                        grades.append((u,c))
                                if not grades:
                                    continue
                                number=sum(c for u,c in grades)
                                target=actual(b,a,m,y,z)
                                source=actual(a,b,m,y,z)
                                assert target>=number and source>=0,(a,b,m,y,z,n,d,grades,number,source,target)
                                stats["bounds"]+=1
                                stats["several grades"]+=len(grades)>1
                                stats["m>a"]+=m>a
                                stats["rank four"]+=z>0
                                stats["equal to lower bound"]+=target==number
                                if a==9 and b==10 and r==2 and y==2 and z==1 and m==18 and d==2:
                                    example=(a,b,m,y,z,n,d,grades,number,source,target)
    for label,num in stats.items():
        print(label,num)
    assert example and example[-3:]==(6,491,510)
    checks=0
    for n,cap,weights in [(9,10,[(18,2,1)]),(10,9,[(18,2,1)]),
                          (6,2,[(0,2,1),(2,2,1)])]:
        for m,y,z in weights:
            for pi in permutations(range(4)):
                if n==6 and pi[:2]!=(0,1):
                    continue
                w=(m+pi[1]-1,y+pi[2]-2,z+pi[3]-3)
                assert cycle(n,cap,*w)==count(n,cap).get(w,0)
                checks+=1
    print("Weyl terms rechecked by the cycle containing one site:",checks)
    print("(a,b,m,y,z,n,d,grades,lower,S,T)",example)


if __name__=="__main__":
    test()

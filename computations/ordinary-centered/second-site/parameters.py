"""Finite numerical criterion of Section 2 and the two uniform assignments."""
from routes import choose, admissible


def slots(i,j,m,w,v,B):
    p=m+w-i-j
    if min(j-6,w-4,v-1,i-w-1,j-v-p-1)<0 or m<i or i<=j:
        return 0
    result=0
    lo=max(1,i+B-m)
    for t in range(2,(j-v-p-1)//2+1):
        hi=min(i-j,i+B-w,j+B-v-p-t,w-v-p-t)
        result+=max(0,hi-lo+1)
    return result


def needed(p,delta,B):
    s=min(p-B,delta)
    return (s+1)*(p-B+1)-s*(s+1)//2


def certificate(a,h,m,w,v):
    k=m+w-a-h
    assert 6<=h<=a and w>=4 and m>a and w<=a and v>=1
    if k<=0:
        return True
    for j in range(h,min(a,h+k-1)+1):
        for i in range(a+1,min(m,m+w-j)+1):
            p=m+w-i-j
            for B in range(p+1):
                if slots(i,j,m,w,v,B)<needed(p,i-j,B):
                    return False
    return True


def verify(i,j,m,w,v,slow):
    p=m+w-i-j
    assert 0<=p and v>=1 and w>=4 and j>=6
    worst_sum=i+j+p+(j-3)*v
    assert worst_sum+m <= (i-1)*(j-1)+1
    count=0
    for B in range(p+1):
        imgs=set()
        for x in range(min(p-B,i-j)+1):
            for z in range(B,p-x+1):
                t,q=choose(i,j,m,w,p,x,z,B,slow)
                assert (t,q) not in imgs
                imgs.add((t,q))
                assert admissible(i,j,m,w,v,p,B,t,q)
                l=j-t
                assert worst_sum-j+m <= (i-1)*(l-1)+1
                assert worst_sum-j+w <= (i-2)*(l-1)+2
        assert len(imgs)==needed(p,i-j,B)<=slots(i,j,m,w,v,B)
        count+=len(imgs)
    return count


def grid():
    cases=n=quadratic=0
    for k in (1,2,3,4,5,7,12,19):
        for v in (1,4,21):
            for j in sorted({v+5*k,v+(k+1)**2+1,v+5*k+3}):
                for delta in sorted({1,2,k,k+1,2*k,4*k}):
                    i=j+delta
                    for w in sorted({v+3*k,j-1,j,j+1,i-k,i-1,j+k-1}):
                        m=i+j+k-1-w
                        if w<v+3*k or w>=i or m<i:
                            continue
                        slow=(w>j and w+k>i)
                        if slow and j-v < (k+1)**2+1:
                            continue
                        n+=verify(i,j,m,w,v,slow)
                        cases+=1
                        quadratic+=slow
    print("mixed parameter tests",cases,"including quadratic",quadratic,"assignments",n)


if __name__=="__main__":
    grid()
    for s in (1,2,5,10,30):
        a=40*s
        h=a
        v=18*s
        w=30*s
        m=52*s+2
        k=m+w-a-h
        d=m+w+(a-3)*v
        i,j=a+1,v+2
        assert w-v>=3*k and h-v>=5*k and w<=h
        assert d+m==a*j+4<=i*j and d+m>i*(j-1)
        assert (d+m)//2<=a*(a//2)
        assert certificate(a,h,m,w,v)
        print("strict",a,"excess",k,"tail area",d,"extra pair",i,j)
    for row in ((15,13,19,12,4),(18,18,23,16,6)):
        result=certificate(*row)
        assert result==(row[0]==15)
        print("extra criterion",row,result)

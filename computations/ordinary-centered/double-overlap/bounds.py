"""Sufficient conditions, stated entirely over integers."""
from math import comb


def spin_j(k,h):
    # h-2 paired tangent directions and one four-point Wronskian.
    j=((h-2)*(k-1)-2*k+4)//(2*(k-1))
    return min((2*abs((2*k-4)+(2*i-h+2)*(k-1)),i) for i in [j,j+1] if 0<=i<=h-2)


def data(a,q,t,w,h):
    r=q-1
    k=a-r
    c=a-2*h
    D=r-t-h
    if not (q%2 and 0<=w<=t and h>=4 and D>=0 and c>=t+2 and k-1>=c+w):
        return
    if (a//2-1)*(q-2)<(a//2)*(w+5):
        return
    L=c*(w+2*t+1)
    # Tighten the interpolation estimate. Use a multiple of four for
    # the added invariant and a highest binary power for the remainder.
    L-=3*t
    e=k-1-c-w
    L+=c*(e%4)
    E=spin_j(k,h)[0]
    T=t*(a-3)+a*(D%4)
    return k,c,D,L,E,T


def cluster_test(a,q,t,w,h,s):
    v=data(a,q,t,w,h)
    if v is None or not (s>=1 and (h-s)%2):
        return False
    k,c,D,L,E,T=v
    p=(h-s+1)//2
    if p<3:
        return False
    N=a-2
    F=N-2*s-2
    m=(s*F-N)//(2*s)
    left=(p-1)*(N-2)-2*s
    right=p*(N-2)-2*s+2
    return (m>=0 and min(left,right)>=0 and right-left==N
            and max(s*F,L,E)+T+2<=left+right
            and comb(m+s,s)*comb(c-2,t)>=(s*m+1)*(L+1)*comb(a+t-3,t))


def check():
    assert 28**496 * 4**1600 > 5**2096 * (34*3)**100
    assert 5**120>4**120*120**5
    count=0
    for q in range(241,1502,2):
        for t in {1,(q-1)//32,max(1,(q-1)//64)}:
            for w in {1,t,max(t//2,1)}:
                amin=q-1+t+w+4
                for a in {amin,amin+1,2*amin,5*amin,25*amin}:
                    h=(q-1+w+2)//2
                    s=max(i for i in [h//3,h//3-1] if (h-i)%2)
                    assert cluster_test(a,q,t,w,h,s),(a,q,t,w,h,s)
                    count+=1
    print('sampled parameter bounds',count)
    for a,q in [(64,41),(120,81),(272,241),(500,301),(1000,801)]:
        valid=[]
        for t in range(1,min(q,a-q)):
            if any(cluster_test(a,q,t,t,h,s)
                   for h in range((q+t+1)//2,min(q-t,(a-t)//2))
                   for s in range(h//3-1,h//3+1)):
                valid.append(t)
        assert valid==list(range(1,len(valid)+1))
        print('sufficient test at a=%d q=%d passes all widths through t=%d'%(a,q,len(valid)))


if __name__=='__main__':
    check()

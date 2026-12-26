"""Check the positive-source family and the Pieri profiles."""


def partitions(bound,minimum):
    data=[1]+[0]*bound
    for i in range(minimum,bound+1):
        for j in range(i,bound+1):data[j]+=data[j-i]
    return data


def check(maximum):
    P=partitions(maximum,2)
    H=partitions(maximum,3)
    profiles=0
    for s in range(4,maximum+1):
        eps=s%2
        u=eps*(s-1)
        b=s*s+5*s+4
        k=b-s
        r=s*s+2*s+2-u//2
        g=s*s-u
        m=b+g
        o=s+2+2*s
        assert b%2==0 and k==(s+2)**2 and k%2==s%2
        assert k>=24 and k-r>=max(5,s+2)
        assert b-2-r-s==2*s+u//2 and s+2*r==m
        assert 2*k+1-m-o==3+u
        count=0
        for t in range(s//2+1):
            w=s-2*t
            if not H[w]:continue
            x=2+2*t
            y=b-s+eps+2*t
            assert s+2>=x>=2 and b>=y>=s>=s-eps
            assert x+2*(r-1)==y+s*(s-eps)==2*(r+t)
            assert s+2-x==b-y+eps==w
            count+=H[w]
            profiles+=1
        assert count==P[s] and count>=s//6
        if s in (4,5,10,25,100,maximum):
            print('s b k N',s,b,k,k-r,'g',g,'lower bound',count)
    print('admissible pairs of width parameter and number of twos',profiles)


if __name__=='__main__':
    check(500)

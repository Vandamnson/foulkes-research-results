"""Finite uniform sign certificate and independent checks of the edge correction."""
from check_ternary_total_defect import ordinary,series
from check_third_part_three import multiplicity


def low(k,j):
    half,odd=divmod(j,2)
    upper=half-odd
    remaining=k-half-2*odd
    return max(0,min(upper,remaining)+1)-int(0<=remaining-1<=upper)


def cg(k,j):
    return sum(low(k,h) for h in range(abs(j-2),j+3))


def two_row(k,j):
    return min(j,2*k-j)//2+1 if 0<=j<=2*k else 0


def bound(m,j):
    k=m//2
    if m%2==0:
        return low(k,j)+cg(k-2,j)-two_row(k,j)
    value=cg(k-1,j-1)+cg(k-1,j+1)-sum(two_row(k-1,j-i) for i in range(4))
    return value+2*int(m-j==5)


def certificate():
    count=0
    minimum=None
    for v in range(26):
        for g in range(26):
            for m_parity in range(2):
                for l_parity in range(2):
                    m=2*(v+g)+m_parity
                    l=2*v+l_parity
                    if l>0 and m-l>=5:
                        value=bound(m,l)
                        assert value>=0,(m,l,value)
                        minimum=value if minimum is None else min(value,minimum)
                        count+=1
    print(f'{count} finite sign cases passed, minimum lower bound {minimum}.')


def direct_check(maximum):
    G=series(maximum,False)
    P=series(maximum,True)
    count=0
    for m in range(4,maximum+1):
        cap=2*m+2
        src=ordinary(m-1,m,cap)
        tgt=ordinary(m,m-1,cap)
        for l in range(m+1):
            w,s=m+l,m-l
            shape=(m*(m-1)-2*m,w,s)
            if shape[0]<w:
                continue
            direct=multiplicity(tgt,shape)-multiplicity(src,shape)
            raw=G[m][l]-P[m][l]-G[m][-l-1]
            assert direct==raw+int(l==0)+s%2 and direct>=0,(m,l,direct,raw)
            if l>0 and s>=5:
                assert raw>=bound(m,l)
            count+=1
    print(f'{count} original ordinary character-gap comparisons passed.')


if __name__=='__main__':
    certificate()
    direct_check(16)

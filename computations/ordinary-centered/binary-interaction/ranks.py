"""Dimensions on the three associated graded pieces via the divisor complex."""
from math import comb
from stable import expansion, row
from corners import G, mul
from cluster import add,hw
assert __debug__


def factor(m,P,J,c):
    e = m*c-P-J
    assert e>=0
    return mul((1,)*(e+1),G(J,c-J))


def entry(L,h,J):
    # s=a, k=1, i=1. The first term tensors with U_a, the second is
    # untensored. The opposite Euler signs are kept until the subtraction.
    a = L+4
    P = 2*L-1+2*(h-1)
    w = a*(a+1)-(2*L-1)-10
    inc = add(mul((1,)*(a+1),factor(a-J,P,J,a)),factor(a-J,P,J,a+1),-1)
    return hw(inc).get(w,0)


def main():
    data = expansion()
    tested = 0
    for L in range(12,31):
        for h in (2,3,4):
            dims = [row(data,2,h-2,j) for j in range(5)]
            inc = [v-u for v,u in zip(dims,[0]+dims)]
            result = {}
            for J in range(1,5):
                copies = inc[4-J]
                val = entry(L,h,J)
                # Also compute from the pair cost. At the desired weight
                # any nonzero copy occurs at the leading degree.
                cost = h-1+comb(J+1,2)+1
                if copies:
                    assert cost>=5
                    assert val==int(cost==5)
                result[1-J] = copies*val
                tested += 1
            assert result[-3]==result[-2]==0
            assert result[-1]==int(h==2)
            assert result[0]==int(h==4)
            if L==12:
                print("L",L,"h",h,"dimensions in degrees -3,-2,-1,0",*[result[d] for d in range(-3,1)])
    print("tested graded entries",tested)


if __name__=="__main__":
    main()

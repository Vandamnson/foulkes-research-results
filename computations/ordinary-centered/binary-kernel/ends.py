"""Both exterior comparisons through odd length 257."""
import sys
sys.path.insert(0,"../two-column-splitting")
from binomial import binomials, difference, string_multiple, dominates


def test(m=257):
    first=second=0
    for L in range(3,m+1,2):
        rows=list(binomials(L))
        rows.append(rows[-1])
        prev=[1]
        for j in range(1,L//2+1):
            z=difference(rows[j],rows[j-1])
            v=string_multiple(z,L)
            assert dominates(v,prev),(L,j,"backward")
            first+=1
            if j>=8:
                assert dominates(v,rows[j+1]),(L,j,"forward")
                second+=1
            prev=z
    print("odd lengths 3 through",m,"backward",first,"forward",second)


if __name__=="__main__":
    test()

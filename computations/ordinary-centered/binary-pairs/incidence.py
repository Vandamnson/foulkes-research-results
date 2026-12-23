"""Compare two independent Euler calculations for the twice-divisible kernel."""
from terms import base, edge, lower, M
import sys
sys.path.insert(0,str(base/"binary-diagonal"))
from diagonal import divisor, product, G, line, clean, add, hw
assert __debug__


def check(m,r,P,u,k):
    s = m+r
    D = s+u+k
    count = 0
    for i in range(1,min(s,k)+1):
        direct = ()
        for l in range(i+1):
            c = D-l
            val = product(line(1,m*c-P-2*r),G(r,c-r-1),divisor(s,i,u,k,l))
            direct = add(direct,val,(-1)**(i-l))
        words = ()
        for t in range(max(i-m,0),min(i,r)+1):
            e = m*D-P-2*r-(i-t)*(D-s+i)-(m-i+t)*t
            total = ()
            for R,n in enumerate(G(i-t,m-i+t)):
                # line() uses the Euler sign when the first twist is negative.
                total = add(total,line(1,e-2*R),n)
            terms = product(total,G(r-t,D-r-1),line(t,-t-1))
            words = add(words,terms)
        assert clean(words)==clean(direct),(m,r,P,u,k,i)
        count += 1
    return count


def main():
    n = 0
    for m in (7,9,12):
        for r in range(2,5):
            for u,k in ((0,2),(0,4),(1,3),(2,4)):
                n += check(m,r,2*m,u,k)
        n += check(m,2,3*m,0,m+2)
    print("Euler characters matched, including negative line twists",n)
    # L=18, q=6, v=1, p=66, d=3, m=L+1, s=a=21, b=23.
    a,b,m,r = 21,23,19,2
    p,d = 66,3
    assert check(m,r,p+2*d,0,2)==2
    charge = edge(a,b,m,r,2)
    bound = lower(a,b,m,r)
    print("a b m B even cost first term second term paired bound")
    for B in (46,47,48,54):
        x = B-d
        first = M(a,b,m,r,2).get(x,0)
        second = M(a,b,m+2,r-1,2).get(x-2,0)
        assert charge[x]==int(B==47)
        assert first+second-charge[x]==bound[x]>=0
        print(a,b,m,B,charge[x],first,second,bound[x])


if __name__=="__main__":
    main()

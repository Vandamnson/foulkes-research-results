"""Compare the contour series, including the cubic, with exact interlacing."""
from fractions import Fraction as Q
from math import factorial,prod
from pathlib import Path
import sys
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'balanced-flags'))
from check import pts,dim,info,branch
assert __debug__


def contour(parts,k):
    r=len(parts)
    xi=Q(sum(parts),r)
    l=[x-xi+Q(r-1-2*i,2) for i,x in enumerate(parts)]
    coeff=[Q(1)]+[Q()]*k
    for u in l:
        for j in range(1,k+1):
            coeff[j]+=u*coeff[j-1]
    return [val/prod(range(r,r+j)) for j,val in enumerate(coeff)],l


def main():
    k=6
    totals=[0,0,0]
    rectangles=0
    for r in range(2,9):
        den,_=contour((0,)*r,k)
        for N in range(16):
            for x in pts(N,N,r):
                xi,_,_,v=info(x)
                moments=[Q()]*(k+1)
                for y in branch(x):
                    deviation=N-sum(y)-xi
                    t=Q(dim(y),dim(x))
                    for i in range(k+1):
                        moments[i]+=t
                        t*=deviation
                num,l=contour(x,k)
                for j in range(k+1):
                    assert sum(den[j-i]*moments[i]/factorial(i) for i in range(j+1))==num[j]
                assert moments[2]==v*Q(r-1,r)
                c3=2*sum(u**3 for u in l)/(r*(r+1)*(r+2))
                assert moments[3]==c3
                totals[1+int(c3>0)-int(c3<0)]+=1
                if set(x)<={0,x[0]} and x[0]>0:
                    s=x[0]
                    h=x.count(s)
                    assert c3==Q(h*(r-h)*(r-2*h)*s*(r+s)*(r+2*s), r**3*(r+1)*(r+2))
                    rectangles+=1
    print('Contour series through degree six:',sum(totals),'rows,',rectangles,'rectangles')
    print('Negative, zero and positive third moments:',totals)


if __name__=='__main__':
    main()


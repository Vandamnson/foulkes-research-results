"""Test Appendix B at the limit of legal padding.

A matrix in the quotient by the pure power has integer entries. Its
nullity modulo 1000003 is an upper bound on its rational nullity. The
natural injection gives the lower bound K at every legal preceding row.
"""
from collections import Counter
from itertools import product
from math import isqrt
from functools import cache
from counts_check import parts
from spaces import mult
P=1000003
assert all(P%i for i in range(2,isqrt(P)+1))

@cache
def atoms(a,r):
    return tuple(v for v in product(range(a+1),repeat=r) if 1<=sum(v)<=a)

def rows(a,n,weight,low=0):
    if not n:
        if not any(weight):yield ()
        return
    v=atoms(a,len(weight))
    if sum(weight)>n*a or sum(weight)<n or low>=len(v):return
    if v[low][0]*n>weight[0]:return
    if n==1:
        if v[low]<=weight:yield (weight,)
        return
    for i in range(low,len(v)):
        b=v[i]
        if n*b[0]>weight[0]:break
        if any(h>z for h,z in zip(b,weight)):continue
        for rest in rows(a,n-1,tuple(z-h for z,h in zip(weight,b)),i):
            yield (b,)+rest

def matrix_column(k):
    # Raise from each letter into the homogenizing coordinate, and use
    # the simple roots on the remaining letters.  Drop the pure power.
    col=Counter()
    for b,c in Counter(k).items():
        others=list(k)
        others.remove(b)
        for i,e in enumerate(b):
            if not e:continue
            for j in ([-1,i-1] if i else [-1]):
                if j==-1 and sum(b)==1:continue
                l=list(b)
                l[i]-=1
                if j>=0:l[j]+=1
                target=tuple(sorted(others+[tuple(l)]))
                col[(i,j,target)]+=e*c
    return dict(col)

def check(a,n,m,nu):
    K=mult(n,a,m,nu)-mult(n-1,a,m,nu)
    cols=0
    pivot={}
    for key in rows(a,n,(m,)+nu):
        cols+=1
        col=matrix_column(key)
        while col:
            i=min(col)
            if i not in pivot:
                inv=pow(col[i],-1,P)
                pivot[i]={z:t*inv%P for z,t in col.items()}
                break
            v=col[i]
            for z,t in pivot[i].items():
                w=(col.get(z,0)-v*t)%P
                if w:col[z]=w
                elif z in col:del col[z]
    assert cols-len(pivot)==K,(a,n,m,nu,cols,len(pivot),K)
    return cols,K

def main():
    st=Counter()
    example=None
    for a,n,limit in [(2,3,2),(2,4,2),(3,4,2),(3,5,2),(4,5,2),(4,6,1),(5,6,1)]:
        area=(n-1)*a
        for m in range(1,area//2+1):
            for p in range(1,min(limit*m,area-2*m)+1):
                for nu in parts(p,limit,m):
                    if a>=4 and 2*(m+p)<area:continue
                    cols,K=check(a,n,m,nu)
                    st['legal predecessor tests']+=1
                    st['total columns']+=cols
                    st['positive increments']+=int(K>0)
                    st['equal first and second preceding rows']+=int(2*m+p==area)
                    st['outside the earlier norm estimate']+=int(2*(m+p)>=area)
                    st['strictly outside with positive increment']+=int(2*(m+p)>area and K>0)
                    if 2*m+p==area and K and (example is None or cols>example[-2]):
                        example=(a,n,m,nu,cols,K)
    for key,value in sorted(st.items()):print(key,value)
    print('Example a,n,m,nu,columns,K',example)

if __name__=='__main__':main()


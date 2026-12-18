"""Exact horizontal strips and balanced branching with several leading rows."""
from functools import cache
from itertools import product,combinations_with_replacement
from pathlib import Path
import sys
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'balanced-flags'))
from check import pts,branch,ordered,dim

assert __debug__


@cache
def chain(A,B,degrees):
    if not degrees:
        return int(A==B)
    s=0
    for C in product(*(range(max(y,w),x+1) for x,y,w in zip(A,A[1:]+(0,),B))):
        if sum(C)==sum(A)-degrees[0]:
            s+=chain(C,B,degrees[1:])
    return s


def prefixes():
    count=ties=0
    for t in range(2,5):
        for top in combinations_with_replacement(range(6),t):
            A=top[::-1]
            for bot in combinations_with_replacement(range(6),t):
                B=bot[::-1]
                if any(a<b for a,b in zip(A,B)):
                    continue
                size=sum(A)-sum(B)
                if size<1:
                    continue
                for seq in pts(size,size//t,t+2):
                    assert chain(A,B,seq)>0
                    assert chain(A,B,seq)==chain(A,B,seq[::-1])
                    count+=1
                    ties+=any(a==b for a,b in zip(A,A[1:]))
    print('Short strip sequences:',count,'skew shapes with content,',ties,'with tied top parts')


@cache
def split(A,X,d):
    if not X:
        return ordered(A,d)
    count=0
    for Y in branch(X):
        c=d-sum(X)+sum(Y)
        if c<0:
            continue
        for p in product(*(range(min(c,x-y)+1) for x,y in zip(A,A[1:]+X[:1]))):
            if sum(p)==c:
                count+=split(tuple(x-u for x,u in zip(A,p)),Y,d)
    return count


def checks():
    labels = endpoint = 0
    for n in range(4,9):
        for d in range(1,21//n+1):
            for L in pts(n*d,n*d,n):
                ref=ordered(L,d)
                for t in range(2,min(5,n-1)+1):
                    A,X=L[:t],L[t:]
                    assert split(A,X,d)==ref
                    assert dim(X)<=dim(L)
                    assert ref<=dim(L[1:])
                    labels+=1
                    for a in (0,1):
                        Y=L[a:]
                        num=den=1
                        for i in range(a,t):
                            for j in range(i+1,n):
                                num*=L[i]-L[j]+j-i
                                den*=j-i
                        assert dim(Y)*den==num*dim(X)
                        endpoint+=1
    print('Balanced splits:',labels,'label and cut choices,',endpoint,'dimension factorizations')


if __name__=='__main__':
    prefixes()
    checks()


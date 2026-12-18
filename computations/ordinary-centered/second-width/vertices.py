"""Fraction-free determinant with row pivoting, shared by the checks."""


def det(A):
    B=[list(row) for row in A]
    if not B:
        return 1
    d=sign=1
    for i in range(len(B)-1):
        k=next((k for k in range(i,len(B)) if B[k][i]),None)
        if k is None:
            return 0
        if k!=i:
            B[i],B[k]=B[k],B[i]
            sign=-sign
        t=B[i][i]
        for k in range(i+1,len(B)):
            for j in range(i+1,len(B)):
                num=B[k][j]*t-B[k][i]*B[i][j]
                assert num%d==0
                B[k][j]=num//d
        d=t
    return sign*B[-1][-1]



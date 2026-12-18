"""Locate every equality in the strict-region finite sample. These small degrees
are not assumed to exceed any asymptotic threshold."""
from coefficients import comparison,parts


def main():
    total=explained=0
    for a,b,m in [(6,7,5),(7,10,5),(8,9,6),(9,13,6),(12,14,6),(15,21,6)]:
        tails=[t for j in range(2,m+1) for t in parts(j) if t[0]>=2]
        for nu,v,*_ in comparison(a,b,tails):
            zeros=[B for B in range(3*a//2+1,(a*b-sum(nu))//2+1) if v[m+B]==v[m+B-1]]
            if not zeros:continue
            total+=len(zeros)
            bound=None
            if nu[0]==2 and sum(nu)==len(nu)+1:
                k=len(nu)
                bound=a+k*(k-1)//2
                explained+=sum(B<bound for B in zeros)
            print(a,b,nu,"zero at B",zeros,"hook minimum",bound)
    print("total",total,"below hook minimum",explained)
    assert (total,explained)==(24,21)


if __name__=='__main__':
    assert __debug__
    main()


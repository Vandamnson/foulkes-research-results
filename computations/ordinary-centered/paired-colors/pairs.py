"""Exact higher-level pair tests against the full binary exterior character."""
from pathlib import Path
from math import comb
import sys
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'edge-correction'))
from correction import G,add,predict,character,raw,colored
assert __debug__


def signs():
    total=0
    for r in range(14):
        for l in range(1,10):
            for q in range(1,14):
                x=G(r+1,l-1,q,80)
                y=G(r,l,q,80)
                out=[0]*81
                add(out,x,1)
                add(out,y,0,-1)
                add(out,y,2)
                assert min(out)>=0
                total+=len(out)
    # The same assertion at l=0 is false.
    row=G(3,-1,1,6)
    old=G(2,0,1,6)
    out=[0]*7
    add(out,row,1)
    add(out,old,0,-1)
    add(out,old,2)
    assert min(out)<0
    print('Paired bracket at positive l:',total,'coefficients')
    print('At l=0, r=2, q=1 the first coefficients are',out,flush=True)


def test(q,l,rho,R):
    p=sum(rho)
    w=rho[0]
    W=max(w,2*w-3)
    assert R>=W and (l>0 or R>=w+W-2)
    a=R+p+l
    size=a*(a+q-1)+l-p
    index=comb(R,2)+sum(comb(v,2) for v in rho)
    K=R+l-1
    first,second=predict(a,q,rho,l,K)
    T=character(a+q,a-1,rho,(1,)*(l+q))
    S=character(a,a+q-1,rho,(1,)*l)
    raw.cache_clear()
    colored.cache_clear()
    checks=new=changed=0
    for j in range(K+1):
        B=j+index
        k=size-2*B
        if k<0 or B<w:
            continue
        gap=T[k]-S[k]
        assert gap>=first[j] and (gap>0)==(j>=l+1),(a,q,l,rho,j,gap)
        checks+=1
        if j<=2*(R-W)+l+1:
            assert gap==first[j]+second[j]
        else:
            new+=1
            changed+=gap!=first[j]+second[j]
        if j==K:
            print(a,q,rho,l,j,first[j],second[j],gap-first[j]-second[j],gap,flush=True)
    return checks,new,changed


if __name__=='__main__':
    signs()
    print('a q rho l J leading first-correction higher gap')
    sums=[0,0,0]
    cases=[(1,1,(3,3),3),(1,1,(4,),5),(1,1,(5,),7),
           (1,1,(6,),9),(2,1,(5,),8),(1,2,(4,),5),
           (1,0,(5,),10),(1,0,(6,),13),(1,1,(4,2),5),
           (1,1,(4,4),5),(1,1,(5,2),7),(1,1,(6,1),9)]
    for case in cases:
        vals=test(*case)
        sums=[v+w for v,w in zip(vals,sums)]
    print('Legal weights, beyond earlier cutoff, nonzero higher correction:',sums)


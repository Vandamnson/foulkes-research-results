"""Terminal coefficient sums by explicit polarization on paired slots.
The regular labels in a product are unsymmetrized. Summing by pattern
gives the coefficients of the normalized permutation averages.
"""
from fractions import Fraction
from collections import defaultdict
from marks import bracket, product, patterns


def check(k,kind):
    n=k-(3 if kind in (1,2) else 2)
    count=(1,3,1)[kind-1]
    L=[str(i) for i in range(n)]
    def Q(i,j,p):
        return product(bracket(p,i),bracket(p,j))
    f=[product(bracket(L[i],L[i+1]),bracket(L[i],L[i+1]))
       for i in range(count,n,2)]
    scale=Fraction(-1,2)**((n-count)//2)
    f.extend([bracket('x','y')]*[2,0,1][kind-1])
    f.extend(Q('x','x' if kind==3 else 'y',L[i]) for i in range(count))
    P=product(*f)
    assert sum(P[0].values())==2*k
    result=defaultdict(int)
    lost=0
    for u,d,F,c in patterns(P):
        if kind<=2:
            assert len(d)==k-2 and u!='_'
            if u in L:
                assert d['x']==d['y']==2 and not F
                name='regular'
            else:
                assert u in ('x','y') and len(F)==1
                j=next(iter(F))
                name='exchange' if j in L else 'triple'
                assert d[j]==(2 if j in L else 3)
        else:
            if len(d)<k-1:
                assert sorted(d.values()).count(2)>=2 or (3 in d.values() and len(d)>=10)
                lost+=1
                continue
            assert len(d)==k-1
            name={'x':'cubic','y':'single','_':'vacant'}.get(u,'regular')
            assert list(d.values()).count(2)==1
        result[name]+=scale*c
    if kind==1:
        assert result=={'regular':-2,'exchange':2,'triple':-2}
    elif kind==2:
        assert result=={'regular':6,'exchange':6,'triple':-2}
    else:
        assert result=={'regular':1,'cubic':1,'single':2,'vacant':2}
    print('order',k,'test',kind,'coefficients',dict(sorted(result.items())),
          'terms killed by earlier profiles',lost,flush=True)


if __name__=='__main__':
    for k in (12,14):
        for kind in (1,2):
            check(k,kind)
    check(13,3)

"""Trace and simultaneous gradient tests on full labeled weight spaces."""
from markers import *
from reverse import weight


def test(a,h):
    letters=powers(h,1)
    n=a*(a+1)
    target=tuple((n+h-1-i)//h for i in range(h))
    high=powers(h,a+1)
    dim=sum(weight(V)==target for V in product(high,repeat=a))
    p=10009
    assert all(p%j for j in range(2,101))
    pivots={}
    columns=0
    for V in product(powers(h,a),repeat=a):
        u=sub(target,weight(V))
        if min(u)<0:
            continue
        columns+=1
        trace=Counter()
        values={}
        for e in letters:
            Z={((e,),(u,),V):1}
            err=plus((1,recover(Z,0,a)),(-1,Z))
            for (M,U,W),c in err.items():
                values[e,M,U,W]=c
                if M[0]==e:
                    trace[U[0],W]+=c
        expected=Counter()
        for i,v in enumerate(V):
            for (r,s),w in projectors(u,v)[a].items():
                expected[r,replace(V,i,s)]-=(a+h-1)*w
        assert sparse(trace)==sparse(expected)
        vec={k:c.numerator*pow(c.denominator,-1,p)%p for k,c in values.items()}
        vec=sparse(vec)
        while vec:
            j=min(vec)
            if j not in pivots:
                pivots[j]={k:c*pow(vec[j],-1,p)%p for k,c in vec.items()}
                break
            t=vec[j]
            for k,c in pivots[j].items():
                val=(vec.get(k,0)-t*c)%p
                if val:
                    vec[k]=val
                else:
                    vec.pop(k,None)
    null=columns-len(pivots)
    print("a h",a,h,"weight",target,"columns",columns,"modular nullity",null,
          "marked image dimension",dim)
    assert dim<=null


if __name__=="__main__":
    for a,h in [(2,2),(2,3),(3,2),(3,3),(4,2)]:
        test(a,h)

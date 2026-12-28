"""Legal ordinary increments, including a moving left endpoint for the first row."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
# This file and the previous check share a short name.
from importlib.util import spec_from_file_location,module_from_spec
spec=spec_from_file_location("prior",root/"successive-orders"/"increments.py")
prior=module_from_spec(spec)
spec.loader.exec_module(prior)
assert __debug__

def test(a,b,tails):
    rows=positive=near=far=right=new=allrows=ordinary=0
    for (nu,values),(nu0,old) in zip(prior.differences(a,b,tails),prior.differences(a,b-1,tails)):
        assert nu==nu0
        v=[x-y for x,y in zip(values,old)]
        p=sum(nu)
        data=tails[nu]
        left=b+min((e for e,_ in data),default=0)
        mid=(a*(b-1)-p)//2
        assert len(v)==mid+1
        for B in range(nu[0],mid+1):
            expected=bool(data) and B>=left and (nu!=(2,) or B!=b)
            assert v[B]>=0 and (v[B]>0)==expected,(a,b,B,nu,v[B])
            rows+=1
            positive+=v[B]>0
            near+=2*B+p>=a*(b-1)-a
            far+=B-b>=a*a
            right+=int(B==mid and v[B]>0)
            if B==left and data:
                assert v[B]==sum(t for (e,_),t in data.items() if b+e==left)
        for B in range(nu[0],len(values)):
            start=left-b+a+1
            expected=bool(data) and B>=start and (nu,b,B)!=((2,),a+1,a+1)
            assert values[B]>=0 and (values[B]>0)==expected,(a,b,B,nu,values[B])
            if B==start and data:
                assert values[B]==sum(t for (e,_),t in data.items() if a+1+e==start)
            allrows+=1
            ordinary+=values[B]>0
            if B>mid:
                assert (values[B]>0)==bool(data)
                new+=1
    return [rows,positive,near,far,right,new,allrows,ordinary]

if __name__=="__main__":
    shapes={nu:v for p in range(2,7) for nu,v in prior.shape_data(p).items()}
    total=[0]*8
    print("(a,b,tail bound) legal positive near-center beyond-a-squared positive-at-old-center newly-legal ordinary positive-ordinary")
    for a,b,n in [(10,11,6),(11,12,6),(11,22,5),(11,33,5),(12,72,5),
                  (14,140,4),(15,210,4),(16,320,4),(20,220,4),(23,46,5)]:
        report=test(a,b,{nu:v for nu,v in shapes.items() if sum(nu)<=n})
        total=[v+w for v,w in zip(total,report)]
        print((a,b,n),*report)
    print("totals",*total)

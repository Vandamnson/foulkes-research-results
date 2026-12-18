"""Verification of the full comparison, its source decomposition and its lower bound."""
from weights import K, project, weight
from cluster import G, add, mul, hw
from full import includes, clean


def compare(a,d,r,beta,h,full):
    b=a+d
    L=a-h
    assert r%2==0 and r>=2 and max(beta,default=0)<=r-1
    assert a>=r*(h+1)+sum(beta)+2*(r==2)
    src=K(a,b,r,(r,)*h+beta)
    rhs=lhs=()
    for s in range(L,a+1):
        x=mul(project(s,b,r,beta,s-L),G(b,a-s))
        y=mul(project(s,a,r,beta,s-L),G(a,b-s))
        assert includes(y,x),(s,a,d,r,beta,h)
        rhs=add(rhs,x)
        lhs=add(lhs,y)
    assert clean(rhs)==clean(src)
    assert includes(lhs,src)
    result='a=%d b=%d r=%d h=%d beta=%s dimensions %d <= %d'%(a,b,r,h,beta,sum(src),sum(lhs))
    if full:
        target=K(b,a,r,(r,)*(h+d)+beta)
        assert includes(target,lhs)
        result+=' <= %d'%sum(target)
    print(result,flush=True)
    weight.cache_clear()


if __name__=='__main__':
    for a,d,r,beta,h,full in [
            (8,1,2,(),2,True),
            (9,2,2,(1,),2,True),
            (10,2,2,(),3,True),
            (12,2,2,(),4,True),
            (12,2,4,(),2,True),
            (13,1,4,(1,),2,True),
            (14,2,4,(1,1),2,False),
            (14,1,4,(2,),2,True),
            (15,3,4,(3,),2,False),
            (18,2,6,(),2,False),
            (16,1,4,(),3,True),
            (16,2,4,(),3,False),
            (17,4,4,(1,),3,False),
            (20,2,4,(),4,False)]:
        compare(a,d,r,beta,h,full)


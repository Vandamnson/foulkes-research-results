from primitive import *
@cache
def gap(a,b,B,nu,k):
    A=a*b-B-sum(nu)
    if a<=1 or b<0 or B<nu[0] or A<B:
        # Higher differences at a nondominant output may have a
        # dominant predecessor if its y-exponent was removed. Use
        # the recurrence itself in that event.
        if a<=1 or b<0 or B<nu[0] or k==0:return 0
    if k:return gap(a,b,B,nu,k-1)-gap(a,b-1,B-k+1,nu,k-1)
    return P(a,b,(A,B)+nu,True)-P(a,b,(A,B)+nu,False)
def mixed(a,b,B,nu):
    return gap(a,b,B,nu,1)-gap(a-1,b,B,nu,1)
def run(a,b,h,R):
    K=set()
    for A,B,*tail in partitions(a*b,h):
        nu=tuple(tail)
        if h>3 and nu[-1]==0:continue
        g1,g2,g3=[gap(a,b,B,nu,k) for k in (1,2,3)]
        s=sum(gap(a,i,B-b+i,nu,2) for i in range(a+1,b+1))
        s+=sum(gap(d,d+1,B-b+d+1,nu,2) for d in range(1,a))
        assert s==g1,(a,b,A,B,nu,g1,s)
        y=B-2*b
        z=sum(gap(a,i,y+2*i,nu,3) for i in range(a+1,b+1))
        z+=sum(gap(d,d+1,y+2*d+2,nu,3)+mixed(d,d+1,y+2*d+1,nu) for d in range(1,a))
        assert z==g2,(a,b,A,B,nu,g2,z)
        R['checked']+=1
        for lab,res in [('G1',g1),('G2',g2),('G3',g3),('M',mixed(a,b,B,nu))]:
            if res<0:
                if lab not in K:print('negative',a,b,A,B,nu,lab,res,flush=True)
                K.add(lab)
                R['negative '+lab]+=1
if __name__=='__main__':
    R=Counter()
    for h in (3,4):
        for a in range(2,8 if h==3 else 6):
            for b in range(a+1,a+(6 if h==3 else 3)):
                run(a,b,h,R)
        for X in (P,F,gap,pleth):X.cache_clear()
    print(R)

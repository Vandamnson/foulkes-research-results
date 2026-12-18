"""Test the actual lift in the bracket algebra over the rationals.

An atom (i,j,k) denotes [x^i y^j z^k].  Here the extra positive scalar
factors have already been multiplied in.  The raising operator preserves
their ideal.  No symmetric function calculation is used in the lift.
"""
from dimensions import *
P=(1,0,0)
Y=(0,1,0)
Z=(0,0,1)

def add(a,b,c=1):
    for k,x in b.items():
        val=a.get(k,0)+c*x
        if val:a[k]=val
        elif k in a:del a[k]
    return a

def times(a,factors):
    return {tuple(sorted(k+factors)):x for k,x in a.items()}

def act(a,op,L,slice=True):
    b=Counter()
    for key,val in a.items():
        for (i,j,k),c in Counter(key).items():
            if op=='X0':f,d=(i-1,j,k),i if i>=2 else 0
            elif op=='X1':f,d=(0,j,k),int(i==1)
            elif op=='X':f,d=(i-1,j,k),i
            elif op=='U':f,d=(i,j-1,k),j
            elif op=='u':f,d=(i,j,k-1),k
            elif op=='V':f,d=(i+1,j-1,k),j
            elif op=='v':f,d=(i+1,j,k-1),k
            elif op=='Y':f,d=(i,j+1,k-1),k
            elif op=='E':f,d=(i+1,j,k),F(i*(L+1-i),i+1)
            else:raise ValueError(op)
            if not d or f==(0,0,0) or (slice and f in (Y,Z)):continue
            rest=list(key)
            rest.remove((i,j,k))
            rest.append(f)
            b[tuple(sorted(rest))]+=val*c*d
    return {x:t for x,t in b.items() if t}

def monomials(count,w,L,last=(0,0,0)):
    if not count:
        if not any(w):yield ()
        return
    x,y,z,r=w
    if r>count or x<count-r or x>(L+1)*(count-r) or y+z<2*r:return
    for i in range(int(r==0),min(x,L+1)+1):
        for j in range(y+1):
            for k in range(z+1):
                a=(i,j,k)
                if a<last or (not i and j+k<2):continue
                for s in monomials(count-1,(x-i,y-j,z-k,r-int(not i)),L,a):
                    yield (a,)+s

def kernel(count,shape,t,r,L):
    z=shape[1] if len(shape)>1 else 0
    pivots={}
    for atom in monomials(count,(count+t,shape[0],z,r),L):
        a={atom:F(1)}
        b={(op,s):v for op in ('U','u','X0','Y') for s,v in act(a,op,L).items()}
        while b:
            k=min(b)
            if k not in pivots:
                pivots[k]=(b,a)
                break
            prev,vec=pivots[k]
            c=-b[k]/prev[k]
            add(b,prev,c)
            add(a,vec,c)
        else:
            yield a

def right_inverse(y,alpha,L):
    # D E^h D^(h-1)y = E^h D^h y + h(alpha+h-1) E^(h-1)D^(h-1)y
    res={}
    v=y
    c=F(1)
    h=0
    while v:
        h+=1
        assert alpha>0
        c=c/(h*(alpha+h-1))
        a=v
        for _ in range(h):a=act(a,'E',L)
        add(res,a,c if h%2 else -c)
        v=act(v,'X0',L)
    assert act(res,'X0',L)==y
    return res

def lift(a,w,L):
    # Expand the rank-one shear by commuting Taylor derivatives.
    res={}
    v=a
    for j in range(w+1):
        u=v
        for k in range(w+1-j):
            c=F((-1)**(j+k),factorial(j)*factorial(k))
            add(res,times(u,(Y,)*j+(Z,)*k+(P,)*(w-j-k)),c)
            u=act(u,'v',L,False)
        assert not u
        v=act(v,'V',L,False)
    assert not v
    assert {s:x for s,x in res.items() if Y not in s and Z not in s}==times(a,(P,)*w)
    for op in ('X','U','u','V','v','Y'):assert not act(res,op,L,False),op
    return res

def main():
    st=Counter()
    for count,H in ((3,2),(3,3),(4,2),(4,3)):
        L=count+H-2
        for shape in [(2,),(3,),(2,1),(2,2),(3,1),(3,2),(4,),(4,1),(4,2)]:
            w=shape[0]
            a=L+w+1
            for t in range(min(3,H*L//2-count+1)):
                if 2*(a+1+t+sum(shape))>=a*a:continue
                full=0
                for r in range(3):
                    v=list(kernel(count,shape,t,r,L))
                    assert len(v)==max(0,term(shape,r,count-r,t+r,L)),(count,shape,t,r)
                    st['leading spaces']+=1
                    full+=len(v)
                    for initial in v:
                        piece=times(initial,(P,)*H)
                        y=piece.copy()
                        corrections=0
                        for q in range(r+1,count+1):
                            defect=act(piece,'X1',L)
                            if not defect:break
                            corrections+=1
                            alpha=(count+H-q)*L-2*(t+q-1)
                            piece=right_inverse({s:-z for s,z in defect.items()},alpha,L)
                            add(y,piece)
                        for op in ('U','u','X','Y'):assert not act(y,op,L)
                        assert {s:z for s,z in y.items() if sum(i==0 for i,j,k in s)==r}==times(initial,(P,)*H)
                        assert all(s.count(P)+sum(i>1 and not j+k for i,j,k in s)>=H for s in y)
                        g=lift(y,w,L)
                        assert all(len(s)==a+1 and sum(i for i,j,k in s)==a+1+t and
                                   max(sum(f) for f in s)<=a for s in g)
                        st['rational lifts']+=1
                        st['rational two-row lifts']+=int(len(shape)>1)
                        st['correction steps']+=corrections
                        st['maximum successive corrections']=max(st['maximum successive corrections'],corrections)
                        st['largest expanded polynomial']=max(st['largest expanded polynomial'],len(g))
                assert full<=mult(a+1,a,a+1+t,shape)-mult(a,a,a+1+t,shape)
    for key,value in sorted(st.items()):print(key,value)
if __name__=='__main__':main()


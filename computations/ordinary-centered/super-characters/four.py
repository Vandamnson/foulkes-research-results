"""All-parameter certificate for Four.md. No numerical search is needed."""
from adjacent import z,u,v,one,G,mul,add,clean,hw,direct,ordinary,coeff,partial

# Each term represents four times the desired expression.
# kind 0,1,2,3 selects the Gaussian. flag 1 uses H(j)=[j][j+1]/[2].
def terms(p,d,case):
    r=p+d
    if case==1 or case==-1:
        if case==1: # p even
            return [(4,1,1,p-4),(-4,1,0,3),(-4,1,0,7),
                    (4,0,0,2*p-3),(4,0,0,2*p-7),(4,3,0,p)]
        return [(4,1,1,p-4),(-4,1,0,1),(4,0,0,2*p-1),
                (4,3,0,p-2),(4,3,0,p-6)]
    if case==2:
        return [(4,0,0,p-5,p+3),(4,0,1,3),
                (4,1,0,2,2*p+3),(4,2,0,2*p-2)]
    if case==3:
        return [(4,0,0,p-7,p+3),(4,0,1,p-1),(4,1,0,3,2*p+5),
                (4,2,0,3,2*p-3),(4,2,1,3)]
    assert case==4
    return [(2,0,0,2,p-4,p+2*d+1),(4,0,1,d-3),(2,0,1,d,3),(2,0,1,d+3),
            (1,1,0,d-2),(1,1,0,d-1,2*r-2),(2,1,0,d,2*r-1),
            (1,1,1,p,d-4),(1,1,1,d-3,p+r),
            (1,2,0,d-2),(3,2,0,p-4,r-3),(1,2,0,p-2,r-1),(3,2,1,p-3,d-4)]

class Index:
    """An affine expression for the index of a bracket, stored as z to that power."""
    def __init__(self,monomial):self.e=monomial
    def __add__(self,n):return Index(self.e*power(n))
    __radd__=__add__
    def __sub__(self,n):return Index(self.e*power(n)**-1)
    def __rmul__(self,n):return Index(self.e**n)

def power(n):return n.e if isinstance(n,Index) else z**n

def J(n):
    m=power(n)
    return m-m**-1

def product(fs):
    x=one
    for f in fs:x=x*f
    return x

def times(n,x):
    return type(one)({k:n*y for k,y in x.items()})

def verify(case):
    p=Index(v)
    d=Index(u) if case==4 else abs(case)
    r=p+d
    def numerator(a,b):
        return J(b-1)*J(b-2)*J(a+1)*(
            J(1)*J(b-3)*J(a+2)*J(a+3)
            +J(a+b-3)*J(4)*(J(3)*J(a-1)-J(2)*J(a+2)))
    lhs=times(4,J(1)*(numerator(p+1,r+1)-numerator(r+1,p+1)))
    rhs=one-one
    for scale,kind,flag,*x in terms(p,d,case):
        assert kind!=3 or abs(case)==1
        y=list(((p,r),(p,p-1),(r,r-1),(p,2*p))[kind])
        y.extend(x)
        if flag:y.append(x[0]+1)
        assert len(y)<=5
        part=product(map(J,y))*J(1)**(5+flag-len(y))*J(3)*J(4)
        if not flag:part=part*J(2)
        rhs=rhs+times(scale,part)
    assert lhs==rhs,(case,len(lhs-rhs),list((lhs-rhs).items())[:4])
    print("symbolic identity",case,"nonzero Laurent terms",len(lhs),flush=True)



def prediction(p,d):
    r=p+d
    case=(1 if p%2==0 else -1) if d==1 else min(4,d)
    blocks=[(),(),(),()]
    for scale,kind,flag,*x in terms(p,d,case):
        k=x.pop(0)
        assert k>=0 and min(x,default=0)>=0
        term=G(2,k-1) if flag else (1,)*k
        for n in x:term=mul(term,(1,)*n)
        # Use a pre-scaled term since add's reverse-order branch is specialized to signs.
        blocks[kind]=add(blocks[kind],tuple(scale*y for y in term))
    ans=()
    for h,(i,j) in zip(blocks,((p-1,r-1),(p-2,r),(p,r-2),(p-1,p+1))):
        assert min(hw(h).values(),default=0)>=0
        ans=add(ans,mul(h,G(i,j)))
    assert all(x%4==0 for x in ans)
    return clean(tuple(x//4 for x in ans))

def V(l,c):
    triple=add(mul(G(c-1,2),(1,)*(c-1)),mul((1,1),G(c-1,3)),-1)
    return add(mul(G(c,l-3),triple),mul(G(c,l-4),G(c-1,4)))

def finite():
    count=inv=cycles=0
    residual=[]
    for a in range(5,22):
        for d in range(1,21):
            b=a+d
            p=a-1
            val=clean(add(V(b,a),V(a,b),-1))
            if (d<=3 and p<7):
                assert min(hw(val).values(),default=0)>=0
                residual.append((a,d,sum(val)))
            else:
                assert val==prediction(p,d),(a,b)
                count+=1
            assert not val or len(val)-1<=a*b-12
            if a<=12 and d<=10:
                assert val==clean(add(direct(b,a,(4,)),direct(a,b,(4,)),-1))
                inv+=1
            if a<=9 and d<=5:
                assert val==clean(add(ordinary(b,a,(4,)),ordinary(a,b,(4,)),-1))
                cycles+=1
        coeff.cache_clear()
        partial.cache_clear()
    print("finite residuals (a,gap,dimension)",residual)
    print("binary comparisons of positive decompositions",count)
    print("involution comparisons",inv)
    print("ordinary cycle comparisons",cycles)

if __name__=='__main__':
    assert __debug__
    for case in (4,3,2,1,-1):verify(case)
    finite()


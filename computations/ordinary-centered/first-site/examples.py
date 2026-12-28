"""Check the section and hook formulas against direct Gaussian products."""
import sys
sys.path.insert(0,"../end-twos")
from algebra import comparison,relation,prod,total,hw,E,G,bracket as b,genuine
from profiles import tasks,model

def A(r,D,u):
    return prod(E(r+D,u),G(r,D-u-1))

def zu(r,D,u):
    return prod(E(r+D-1,u-1),G(r-1,D-u-1))

def mix(fn,r,D,js):
    return total((fn(r,D,u),(-1)**i) for i,u in enumerate(js))

def pair(h):
    return (1,)+(0,)*(h-1)+(1,)

def hook(r,D,js,k):
    N=r+D
    f=mix(A,r,D,js)
    g=mix(A,r-1,D,js)
    z=mix(zu,r,D,js)
    ans=genuine(total([(prod(b(k),b(N+k-2),g),1),(prod(b(r+2*k-2),f),-1)]))
    assert total([(prod(b(N-1),g),1),(prod(b(r),f),-1)])==z
    def p(n):return (1,0)*(n-1)+(1,)
    assert total([(prod(p(k),z),1),(prod(b(r-2),p(k-1),f),1),
                  (prod(pair(N-2),G(2,k-2),g),1)])==ans
    add=[(z,1)]
    for l in range(1,k):
        s=r+2*l-1
        add.extend([(prod(b(D+s),g),1),(prod(pair(s),f),-1)])
    assert total(add)==ans
    return ans

def roots(v,w,X,Y):
    r=v+3
    M=v+w+2
    t=w-2
    D=X+Y
    J=[]
    K=[]
    for i in range(1,min(M,Y)+1):
        T=total([(E(D,X+i),1),(E(D,X-i),-1)])
        W=total((prod(V,G(M-i,D+h),E(h,i) if h>=0 else b(1 if h==-1 else i+1)),
                 sign*(-1)**(i if h<0 else 0)) for h,V,sign in relation(v,w,0))
        if i<=t:
            genuine(W)
            assert not W or (len(W)-1-v)%2==0
            J.append((genuine(prod(W,T)),1))
        else:K.append((prod(W,T),1))
    assert total(K)==hook(r,D,(Y-t-1,X-t-1),t+3)
    assert total(J+K)==genuine(comparison(v,w,0,X,Y))

def profiles_test():
    count=0
    for S in range(4,14):
        for a,t in tasks(S):
            L=29+((a.x+29)%2==0) if a.mode!=1 else (30 if t=='C2' else 29)
            r,D,js=a.terms(L)
            v=model(a,t,L)
            f=mix(A,r,D,js)
            g=mix(A,r-1,D,js)
            z=mix(zu,r,D,js)
            def val(w,i):return w[i] if 0<=i<len(w) else 0
            def C(i):return val(f,i)-val(f,i-1)+val(g,i-D)
            if t in ("F","Z"):
                p=z if t=="Z" else f
                assert len(v)==(len(p)+1)//2
                assert v==[val(p,j)-val(p,j-1) for j in range(len(v))]
            else:
                assert len(v)==(len(f)+1-r)//2+1
                assert v==[C(j)-C(j-int(t[1])) for j in range(len(v))]
            count+=1
    return count

if __name__=="__main__":
    tests=0
    for v in (1,2,5):
        for w in (2,3,4,6,7):
            for X in (1,2,3,5,7):
                for d in (1,3,5):
                    roots(v,w,X,X+d)
                    tests+=1
    print("site calculations",tests)
    print("coefficient profile tests",profiles_test())
    for k in (3,4):
        x=hw(hook(5,3,(0,),k))
        print("exception",k,[x.get(i,0) for i in range(0,max(x)+1,2)])

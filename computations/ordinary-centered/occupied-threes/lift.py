"""Check all finite Gaussian product comparisons and invariant seeds."""
from cutoff import G,hw

def half(n,p):
    t=n*p//2
    v=[1]+[0]*t
    for i in range(1,n+1):
        for j in range(i,t+1):v[j]+=v[j-i]
        for j in range(t,p+i-1,-1):v[j]-=v[j-p-i]
    return n*p,v

def coefficient(pair,v,e):
    N,a=pair
    z=abs(v-e)
    assert (N-z)%2==0
    h=v+e+2
    return (a[(N-z)//2] if z<=N else 0)-(a[(N-h)//2] if h<=N else 0)

def main():
    for i in range(5,9):
        seeds=[min(hw(G(i,j))) for j in range(5,9)]
        print('seeds',i,seeds)
        assert max(seeds)<=2
    count=tests=0
    for J in range(9,40):
        q=(J+1)//2
        e=3*q-4 if J%2 else 3*(J+1)
        E=e if J%2 else e+12*(q-2)
        for alpha in range(1,J+4):
            if (J-alpha)%2:continue
            r=(J*J+2-alpha)//2
            t=r-J
            k=r-q-(1 if J%2 else 3)
            A,B=half(J+2,k),half(J,t)
            v0=(J*t+alpha-1)%2
            assert (A[0]+e-v0)%2==0
            for v in range(v0,B[0]+alpha,2):
                y=coefficient(B,v,alpha-1)
                # For v >= E all the Clebsch-Gordan intervals contain the first.
                for h in range(e,(E if v<E else e)+1,2):
                    assert coefficient(A,v,h)>=y,(J,alpha,t,k,v,e,h)
                    tests+=1
            count+=1
        print("through J",J,"parameters",count,"multiplicities",tests,flush=True)

if __name__=='__main__':main()

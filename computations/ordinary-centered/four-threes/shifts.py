"""Irreducible multiplicities after shifting highest vectors by a minor."""
import sys
sys.path.insert(0,"../occupied-threes")
from lift import half,coefficient,hw,G

def shifted(v,e,w,top,weights):
    lo=max(top%2,abs(v-e)-w)
    hi=min(top,v+e-w)
    if lo>hi:return 0
    assert (top-lo)%2==(top-hi)%2==0
    return weights[(top-lo)//2]-(weights[(top-hi)//2-1] if hi<top else 0)

def main():
    for j in range(2,6):
        d=min(hw(G(3,j)))
        print("minor seed",j,d)
        assert d<=3
    for i in range(5,9):
        assert max(min(hw(G(i,j))) for j in range(5,9))<=2
    count=tests=0
    for J in range(8,40):
        R=J+1
        q=(R+1)//2
        e=3*q-4 if R%2 else 3*(R+1)
        E=e if R%2 else e+12*(q-2)
        w=min(hw(G(3,J+2)))
        for a in range(1,J+5,2):
            r=(J*R-1-a)//2
            t=r+1-J
            k=r-q-(1 if R%2 else 3)
            top,weights=half(R+2,k-2)
            pair=half(R,t)
            v0=(R*t+a-1)%2
            assert (top+e+w-v0)%2==0
            for v in range(v0,pair[0]+a,2):
                required=coefficient(pair,v,a-1)
                for h in range(e,(E if v<E else e)+1,2):
                    assert shifted(v,h,w,top,weights)>=required,(J,a,v,h,w)
                    tests+=1
            count+=1
        print("through J",J,"parameters",count,"multiplicities",tests,flush=True)

if __name__=="__main__":main()

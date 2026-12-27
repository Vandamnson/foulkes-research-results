"""Check marker collisions for the reduced shift, with all unbounded
residual bidegrees handled by an inverse test on each marker."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'beyond-quarter'))
from operators import expand
assert __debug__


def possible(mask,s,t):
    if min(s,t)<5: return False
    i,j=(mask>>1),1-(mask&1)
    a,b=s-5+i,t-5+j
    if not ((a,b)==(2,1) or b>=2 and a<=b+1): return False
    return not (i==j==1 and (a,b) in [(2,1),(1,2)])


def test(d):
    sites={}
    def add(mask,s,t,label):
        key=(mask,s,t)
        assert key not in sites,(key,label,sites.get(key))
        assert not possible(*key),(key,label)
        sites[key]=label
    def single(s,t,label):
        for mask in (1,2): add(mask,s,t,label)
    for i in range(1,3*d+1):
        t=100+4*i
        if i<=2*d:
            add(3,3,t,'discard')
            single(3,t-1,'discard')
            single(3,t,'first output')
        else: add(0,4,t,'fourth')
    for s,t in ((4,4),(4,5)):
        add(3,s,t+1,'discard V')
        single(s,t,'V output or extra core tag')
    for s,t in ((3,5),(5,5)):
        add(0,s+1,t,'discard U')
        single(s,t,'U output')
    single(3,3,'row 1')
    single(3,4,'row 2')
    single(0,0,'ground')
    for a in range(d):
        single(d+5-a,5,'residue')
    for j in [3]+[13+i for i in range(2,d)]:
        single(d+j-1,j,'frame')
    if d==2:
        assert sites[1,6,5]=='residue'
        single(5,4,'M4')
        # M5 also belongs to the residue test and is free there.
    else:
        for j in range(20*d+1,21*d+1):
            single(d+j-1,j,'core adjustment')
    for j in range(100*d+1,130*d+1): single(d+j,j,'L')
    # Core replacement on the V inputs is in the upper right block.
    # It needs no independence condition on its entries.
    return len(sites)


if __name__=='__main__':
    for d in (2,3,4,5,20,60,250):
        print("core",d,"marker keys",test(d))
    # The V and U contractions split into pairs, including the extra
    # derivative multiplicities on the first coordinate.
    for u,v in ((1,1),(2,1),(1,2),(2,2),(3,1)):
        size=4+2*u+2*v
        A=[[0]*size for _ in range(size)]
        for i in range(4):
            A[i][i]=1
            for j in range(4,4+2*v): A[i][j]=i+j
        for off,n,(a,b) in ((4,v,(5,6)),(4+2*v,u,(4,6))):
            for j in range(n):
                t=off+2*j
                # Both vectors have nonzero first coordinate as needed
                # when the extra slots use the first V output.
                A[t][t]=a if not j else 1
                A[t][t+1]=b if not j else 1
                A[t+1][t]=2*A[t][t]
                A[t+1][t+1]=3*A[t][t+1]
        assert expand(A)==5*6*4*6
        print("odd determinant at u,v",u,v,"value",5*6*4*6)

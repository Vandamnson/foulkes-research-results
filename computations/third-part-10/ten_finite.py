"""Third part ten. Direct verification in the finite triangle by two independent formulas."""
from math import comb
from check_occupied_ternary import slicez

def slices(nmax,m):
    bits=comb(comb(m+2,2)+nmax-1,nmax).bit_length()
    mask=(1<<bits)-1
    data=[[0]*11 for _ in range(nmax+1)]
    data[0][0]=1
    for z in range(min(m,10)+1):
        for y in range(m-z+1):
            for t in range(1,nmax+1):
                for k in range(z,11):
                    data[t][k]+=data[t-1][k-z]<<(bits*y)
    for n in range(3,nmax+1):
        def get(z,j):
            return 0 if j<0 else (data[n][z]>>(bits*j))&mask
        def cross(j):
            return get(10,j)-get(9,j)-get(9,j+1)+get(8,j+1)
        yield (n,m), {n*m-10-2*j:v for j in range(-1,n*m-8) if (v:=cross(j))}

def test(top=60):
    if not __debug__:
        raise RuntimeError('Assertions required')
    assert top>=56
    actual=dict(pair for m in range(3,top-2) for pair in slices(top-m,m))
    pairs=[0]*4
    labels=[0]*4
    for N in range(7,top+1):
        for a in range(3,(N+1)//2):
            b=N-a
            if a*b<30:
                continue
            for pair in ((a,b),(b,a)):
                assert actual[pair]==slicez(*pair,10),pair
            def gap(h):
                return actual[b,a].get(h,0)-actual[a,b].get(h,0)
            idx=(0 if a<13 and N<36 else
                 1 if a>=13 and N%2==0 and N<54 else
                 2 if a>=13 and N%2==1 and N<57 else 3)
            for j in range(10,(a*b-10)//2+1):
                h=a*b-10-2*j
                assert gap(h)>=gap(h+2),(a,b,j)
                labels[idx]+=1
            pairs[idx]+=1
    print('All admissible pairs with a>=3, a<b and a+b<=',top)
    print('Counts ordered as small a, even gap, odd gap, additional overlap')
    print('Pairs',pairs,'total',sum(pairs))
    print('Labels',labels,'total',sum(labels))
    print('Required finite triangle',sum(pairs[:3]),'pairs and',sum(labels[:3]),'labels')
if __name__=='__main__':test()

"""Integer certificate from the hook series. No plethysm calculation is used."""
from math import comb
assert __debug__


def divide(p, i=1):
    for j in range(i, len(p)):
        p[j] += p[j-i]


def certify(a, b, h, tau, end):
    e = sum(tau)
    assert a < b and 1 <= e and h >= 5*e and h <= a-2
    assert tau == tuple(sorted(tau,reverse=True)) and min(tau)>0
    L, Y, c = a-h-2, b-a, h-4*e
    M, n = sorted([L+e,L+Y])
    lengths = [v-j+sum(t>j for t in tau[i+1:])
               for i,v in enumerate(tau) for j in range(v)]
    lengths.remove(1)
    lengths.extend(range(1,M+1))
    lengths.extend(i for i in range(1,n+2) if i!=n-M+1)
    assert len(lengths)==2*(L+e)+Y-1 and 1 in lengths
    F = [1]+[0]*end
    for r in lengths:
        divide(F,r)
    assert all(u<=v for u,v in zip(F,F[1:]))
    # Divide successively by 1-(a+b)*q^c and 1-7e^2*q^c/(1-q).
    full = F.copy()
    for i in range(c,end+1):
        full[i] += (a+b)*full[i-c]
    total = 0
    for i in range(c,end+1):
        total += full[i-c]
        full[i] += 7*e*e*total
    err = [4*(e+1)*(u-v) for u,v in zip(full,F)]
    for _ in range(4):
        divide(err)
    assert not any(err[:c])
    return M,F,err


def example(a,b,h,tau,limit):
    M,F,E = certify(a,b,h,tau,limit)
    e = sum(tau)
    start = 1+comb(h+2-e,2)+sum(comb(r,2) for r in tau)
    last = (a*b-h-e)//2
    first = start+a-h-1
    X = next((i for i,(f,v) in enumerate(zip(F,E)) if f<=v),limit+1)-1
    assert X >= h-4*e-1
    old = start+a-e-max(tau[0],2*tau[0]-3)
    upto = start+M+X
    print("a b h tau",a,b,h,tau)
    print("First strict",first,"previous formula through",old,
          "continuous certificate through",min(last,upto),"last legal",last)
    print("M X",M,X,"last lower bound",F[X]-E[X])
    return X


if __name__=="__main__":
    for h,tau in [(50,(2,1)),(80,(2,1)),(98,(2,1)),(98,(1,1))]:
        example(100,101,h,tau,400)
    example(200,201,110,(2,1),700)
    example(500,501,250,(2,2),1200)
    example(1000,1001,800,(3,2,1),2500)
    example(2048,2049,1400,(3,2,2),5000)
    example(2048,2057,1800,(4,3,1),5000)
    example(4096,4097,3000,(4,3,1,1),10000)

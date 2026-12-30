"""Boundary, random and small combinatorial checks of Proof.md."""
from itertools import combinations
from random import Random

assert __debug__


def ceildiv(a,b):
    return -(-a//b)


def width(odd_adj,H,B,m,extra):
    s=H+1
    U=m+2
    W=m+1
    C=B+U
    assert C>=5 and 1<=H and B>=2*H
    if odd_adj:
        q=48000*C+extra
        q+=1-(q-s)%2
        J=1280*C
        h=s
    else:
        q=1200*C+extra
        J=C
        h=H
    a=q-s
    f0=12*h+6*U+155+ceildiv(a+2,32)
    f1=33*h+21*U
    f=f0+f1
    D0=max(f+1,4*J+14*U+B)
    Dstar=max(D0+8*U+f1,f+s+B+J+U)
    T=q-Dstar
    assert f<a and 9*Dstar<=q
    assert q-f>T>f+h
    assert 4*(J+U)+B+2*5*U<=D0
    assert B+2*m+3<=J+U
    assert J+U<a and U>W
    assert 2*T>q+Dstar+2*h+2
    assert h+Dstar<T
    assert T<=a-f-B-J-U
    assert T*T>Dstar*(T+6*a)
    assert 2*(a-2)>=q
    for p in (2,3,a//2,a-3,a-2):
        assert H+ceildiv(q,p)<q-p
    if odd_adj:
        n=4*C
        D=10*n
        K=4*D
        assert a%2==1 and a>37*J and J==32*D
        assert a+1-B>max(2*J+B+2,3*K+1)
        assert J>20*(B+D)+2*B and J-n-B>24*D
        assert J>B+2*K and a>=2*B+4*K
        cap=4*J+2*B+8*m+2
        assert cap<=5130*C and cap<=J*D
        t=a-B-J
        assert 10*t>=9*q and t*t>cap*(t+6*a)
        assert q-cap>s+2*D+ceildiv(q,J)
        assert s+2*D<3*D
        assert 9*Dstar<=max(9*5175*C,9*1360*C+ceildiv(9*q,32))
    else:
        assert 32*Dstar<=32*89*C+q
    return q-9*Dstar


def matching(U,split):
    """Construct actual matchings on profiles without repeated entries.

    Repeats require no further choices once multiplicities >=2 have been
    prescribed: the newly appended size must be a singleton. Include both
    allowed residues. Here d is the omission offset, D0 is divisible by four.
    """
    step=4 if split else 2
    allowed=[tuple(i*step+r for i in range(2*U-1))
             for r in (0,step//2)]
    universe=sorted(allowed[0]+allowed[1])
    dest={}
    def augment(x,seen):
        tag,old=x
        for d in allowed[tag]:
            if d in old:continue
            new=tuple(sorted(old+(d,)))
            if new in seen:continue
            seen.add(new)
            if new not in dest or augment(dest[new],seen):
                dest[new]=x
                return True
        return False
    total=0
    for count in range(U):
        for old in combinations(universe,count):
            for tag in (0,1):
                assert augment((tag,old),set())
                total+=1
    assert len(set(dest.values()))==len(dest)==total
    for out,(tag,old) in dest.items():
        d,=set(out)-set(old)
        assert d in allowed[tag] and d<8*U
    return total


if __name__=="__main__":
    rng=Random(30122026)
    for odd in (False,True):
        slack=[]
        for H in range(1,24):
            for B in (2*H,2*H+1,10*H,10**5):
                for m in (1,2,11,H,10**5):
                    for extra in (0,1,31,32,333,10**7):
                        slack.append(width(odd,H,B,m,extra))
        for _ in range(50000):
            H=rng.randint(1,10**6)
            B=2*H+rng.choice((0,1,rng.randint(0,10**7)))
            m=rng.choice((1,2,rng.randint(1,10**7)))
            extra=rng.choice((0,1,rng.randint(0,10**10)))
            slack.append(width(odd,H,B,m,extra))
        print("Odd adjacent" if odd else "Fixed tail",len(slack),"settings, minimum q-9D*",min(slack))
    print("Matched primary profiles",sum(matching(U,k) for U in (3,4,5) for k in (False,True)))

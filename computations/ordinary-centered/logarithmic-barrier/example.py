"""Compute exact adjacent increments for nu=(2) by bounded rectangles."""
from itertools import permutations


def times_1_minus(z,j):
    for i in range(len(z)-1,j-1,-1):
        z[i] -= z[i-j]


def divide_1_minus(z,j):
    for i in range(j,len(z)):
        z[i] += z[i-j]


def rectangle(height,width,limit):
    # Gaussian binomial. Compute only the prefix which can contribute.
    z = [1]+[0]*limit
    for j in range(1,height+1):
        times_1_minus(z,width+j)
        divide_1_minus(z,j)
    assert min(z)>=0
    return z


def tables(n,c,positive,limit):
    # A site with no transverse letter uses scalar power >=positive.
    z0,z1,z2 = ([0]*(limit+1) for _ in range(3))
    for ordinary,choices,j in ((n,(),z0),(n-1,(c,),z1),
                               (n-1,(c-1,),z2),(n-2,(c,c+1),z2)):
        offset = ordinary*positive
        a = rectangle(ordinary,c-positive,limit-offset)
        for d,h in enumerate(choices,1):
            times_1_minus(a,h)
            divide_1_minus(a,d)
        for i,value in enumerate(a,offset):
            j[i] += value
    return z0,z1,z2


def plethysm(t,B):
    ans = 0
    for sig in permutations(range(3)):
        sign = (-1)**sum(sig[i]>sig[j] for i in range(3) for j in range(i+1,3))
        ans += sign*t[sig[2]][B-1+sig[1]]
    return ans


def unrestricted(N,limit):
    # Sym^2(V_N) is the site representation on unordered pairs.
    z = [1]+[0]*limit
    for j in range(1,N-1):
        divide_1_minus(z,j)
    divide_1_minus(z,2)
    return z


def probe(a):
    top = (a*a-2)//2
    U = unrestricted(a-1,top)
    J = tables(a+1,a,1,top+1)
    for B in range(a+1,top+1):
        K = B-a-1
        if plethysm(J,B)<U[K]:
            break
    else:
        return
    T = tables(a+1,a,0,B+1)
    diag = tables(a,a,0,B+1)
    S = tables(a,a+1,0,B+1)
    x,y,z = (plethysm(t,B) for t in (diag,S,T))
    assert z-x==plethysm(J,B)
    assert 0<=x<=y<=z and z-x<U[K]
    if a<=8:
        from pathlib import Path
        from runpy import run_path
        p = run_path(str(Path(__file__).resolve().parents[1]/"linear-output"/"characters.py"))["pleth"]
        assert [x,y,z]==[p(l,m,(l*m-B-2,B,2),0) for l,m in ((a,a),(a,a+1),(a+1,a))]
    print(a,B,K,x,y,z,y-x,z-x,U[K],flush=True)


if __name__=="__main__":
    assert __debug__
    print('a B K diagonal source target source_increment target_increment unrestricted')
    for a in (5,6,7,8,9,10,12,16,20,32,48,64,96):
        probe(a)

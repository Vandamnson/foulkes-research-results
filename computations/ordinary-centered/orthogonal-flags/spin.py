"""Two adjacent rotation tests on each irreducible three-dimensional rotation type.
Use the quotient by x^2+y^2+z^2. Only y exponents zero and one are stored.
"""
from collections import Counter
from rotation import kernel, subtract
assert __debug__


def rotate(f,i):
    out = Counter()
    for mon,c in f.items():
        for a,b,s in ((i,i+1,1),(i+1,i,-1)):
            if not mon[b]:
                continue
            coeff = s*c*mon[b]
            n = list(mon)
            n[a] += 1
            n[b] -= 1
            if n[1]==2:
                out[n[0]+2,0,n[2]] -= coeff
                out[n[0],0,n[2]+2] -= coeff
            else:
                out[tuple(n)] += coeff
    return {m:v for m,v in out.items() if v}


def cut(f,i,d):
    if d%2==0:
        f = rotate(f,i)
    for a in range(1 if d%2 else 2,d+1,2):
        f = subtract(rotate(rotate(f,i),i),f,1,-a*a)
    return f


def trial():
    count = 0
    active = 0
    for J in range(21):
        for e in range(7):
            for d in range(12):
                # Twist by determinant when the parity of J requires it.
                twist = (J+d)%2
                y = (e+twist)%2
                basis = [{(i,y,J-i-y):1} for i in range(twist,J-y+1,2)]
                a = kernel(basis,lambda f:cut(f,0,e))
                b = kernel(a,lambda f:cut(f,1,d))
                for f in basis:
                    (i,j,k), = f.keys()
                    assert (not cut(f,0,e)) == (i+j<=e)
                    assert (not cut(f,1,d)) == (j+k<=d)
                assert len(b) == sum(i+y<=e and J-i<=d for i in range(twist,J-y+1,2))
                loss = sum(J>=d+2+i and (J-d-i)%2==0 for i in range(e+1))
                assert len(a)-len(b) == loss
                count += 1
                active += bool(loss)
    print(count,"two-rotation tests,",active,"with positive rank")
    print("spins 0 to 20, first bound 0 to 6, second bound 0 to 11")


if __name__=="__main__":
    trial()

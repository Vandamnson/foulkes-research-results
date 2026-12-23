"""Compare the reflected sum and recurrence with their defining polynomials."""
from collections import Counter
from threshold import G, mul
assert __debug__


def add(d,n,a,s=1):
    for i,v in enumerate(a):
        d[i+n] += s*v


def polynomial(t,e,w,h,R,j):
    d = Counter()
    for i in range(w+1):
        add(d,e*i,mul(G(i,R),G(t+R+i,h+j)))
    add(d,e*(w+j)-j-h,mul(G(w+j,R),G(t+R+w+j+1,h)),-1)
    return d


def reflected(e,w,h,R,j):
    d = Counter()
    for l in range(w+1):
        first = G(w-l,h+j)
        second = G(w+j,h-l)
        if second:
            assert len(first)-len(second)==(w-h)*(j+l)
        shift = (w-h+1-e)*(j+l)
        for i,c in enumerate(second):
            assert first[i+shift]>=c
        factor = G(w+h+j-l,R)
        add(d,(e+R+h+j)*l,mul(factor,first))
        add(d,(e+R+h+j)*l+shift,mul(factor,second),-1)
    D = e*w+w*(R+h+j)+(h+j)*R
    return Counter({D-i:c for i,c in d.items()})


def compact(d):
    return {i:c for i,c in d.items() if c}


def main():
    pairs = recursions = 0
    for w in range(9):
        for h in range(w+1):
            for R in range(5):
                for j in range(1,7):
                    for e in range(1,w-h+2):
                        d = polynomial(0,e,w,h,R,j)
                        assert compact(d)==compact(reflected(e,w,h,R,j))
                        assert min(d.values())>=0
                        pairs += 1
                        for t in range(1,5):
                            v = polynomial(t,e,w,h,R,j)
                            extra = polynomial(t,e+1,w,h-1,R,j)
                            d.update({i+t+R:c for i,c in extra.items()})
                            assert compact(d)==compact(v)
                            assert min(v.values())>=0
                            recursions += 1
    print("reversals with each shifted pair checked",pairs)
    print("recurrences with direct sign check",recursions)


if __name__=="__main__":
    main()

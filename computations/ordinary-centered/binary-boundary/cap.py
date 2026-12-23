"""Compare the signed tail of the Koszul complex with the cap formula."""
import sys
from collections import Counter
from functools import cache
from pathlib import Path
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-incidence"))
from equations import G, add, clean, hw, line, product, wedge
sys.path.insert(0,str(base/"binary-jets"))
from threshold import subset

assert __debug__


def params(q):
    m = 2*q+1
    return m, (m-2)*q


@cache
def tail(q,c,t):
    # Relative site count t. Use the two-site jet module of lift.py.
    m,p = params(q)
    size = (m+t)*c-p
    V = line(1,m*c-p)
    W = ()
    for d in range(q-1):
        W = add(W,line(1,(m+1)*c-p-2*d))
    # Evaluate (11) over all earlier site counts, including both signs.
    char = ()
    for j in range(2,t+1):
        char = add(char,product(V,wedge(c,j),G(c,t-j)),(-1)**j)
        if j<t:
            char = add(char,product(W,wedge(c,j),G(c,t-1-j)),(-1)**j)
    if t>=2:
        image = product(W,line(1,c))
        # Subtract the symmetric two-jet quotient to get im d_2.
        for d in range(q-1):
            for e in range(d,q-1):
                image = add(image,line(1,(m+2)*c-p-2*(d+e)),-1)
        char = add(char,product(image,G(c,t-2)),-1)
    out = {(size-k)//2:v for k,v in hw(clean(char)).items()}
    assert min(out.values(),default=0)>=0
    return Counter(out)


def change(q,c,cap,t):
    answer = Counter(subset(t,c,2,cap+1))
    for d in range(q-1,cap+1):
        for B,v in subset(t-1,c,1,cap+1).items():
            answer[B+d] += v
    for d in range(q-1):
        for e in range(d,q-1):
            for B,v in subset(t-2,c,1,cap+1).items():
                answer[B+d+e] += v
    return answer


def main():
    count = low = positive = 0
    for q in range(3,7):
        m,p = params(q)
        for cap in range(2*q-2,m+1):
            for t in range(7):
                small = tail(q,cap,t)
                prev = tail(q,cap,t-1) if t else Counter()
                for B in range((m*cap-p)//2+1):
                    assert small[B]>=prev[B]
                    low += 1
                for c in range(cap+1,cap+6):
                    big = tail(q,c,t)
                    gain = change(q,c,cap,t)
                    for B in range((m*cap-p)//2+1):
                        assert big[B]==small[B]+gain[B], (q,cap,t,c,B)
                        count += 1
                        positive += int(gain[B]>0)
    print("fixed-degree syzygy increments",low)
    print("signed tails versus marked cap increments",count)
    print("positive marked increments",positive)


if __name__ == "__main__":
    main()

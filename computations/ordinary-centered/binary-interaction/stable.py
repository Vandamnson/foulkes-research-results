"""Stable mixed characters by two ordinary and two transposed letters."""
from itertools import product
from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"binary-tableaux"))
from increments import degree
from corners import hook
assert __debug__

CAP = (5,3,6,5)


def times(table,exponent,mode):
    # Multiply by 1+z, 1/(1-z) or 1/(1+z) in the truncated ring.
    out = defaultdict(int)
    for w,c in table.items():
        v = w
        while all(x<=b for x,b in zip(v,CAP)):
            out[v] += c
            if mode=="once" and v!=w:
                break
            if mode=="mixed":
                c = -c
            v = tuple(x+y for x,y in zip(v,exponent))
    return {key:c for key,c in out.items() if c}


def expansion():
    table = {(0,0,0,0):1}
    for a,b,i,j in product(range(CAP[0]+1),range(CAP[1]+1),range(2),range(2)):
        if a+b+i+j>=2:
            table = times(table,(a,b,i,j),"once" if i+j==1 else "repeat")
    for s in range(2):
        for t in range(2):
            e = [0]*4
            e[s] = e[2+t] = 1
            table = times(table,tuple(e),"mixed")
    return table


def row(data,a,b,j):
    # Both two-letter Weyl differences.
    return sum((-1)**(i+k)*data.get((a+i,b-i,j+k,j-k),0)
               for i in range(2) for k in range(2))


def main():
    data = expansion()
    values = {}
    alphas = [(3,3),(4,3),(2,0),(2,1),(2,2)]
    for alpha in alphas:
        values[alpha] = [row(data,*alpha,j) for j in range(6)]
        print("alpha",alpha,"offsets 0 through 5",values[alpha])
        for L in (12,13,14):
            rho = tuple(t+2 for t in alpha)+(2,)*(L-3)
            for j,x in enumerate(values[alpha]):
                assert L+j>=sum(alpha)+2*j
                assert degree(L+j,rho)==x
    print("full-dimensional Jacobi-Trudi checks",len(alphas)*3*6)
    print("u B source target separate contributions overcount")
    for u in (3,4):
        for B in (5,6):
            line = values[B-2,3]
            s,t = line[u],line[u+1]
            out = []
            for h in (2,3,4):
                seq = values[2,h-2]
                term = 0
                for j in range(u):
                    inc = seq[j]-(seq[j-1] if j else 0)
                    H = u+1-j
                    assert H>=2
                    # The hook product is independent of L in the requested degrees.
                    counts = [hook(H,L+u+1,2).get(B-h+1,0) for L in (12,13,14)]
                    assert len(set(counts))==1
                    coeffs = [int(i==H+1) for i in range(6)]
                    for index in [H,1,*range(1,H-1)]:
                        for e in range(index,6):
                            coeffs[e] += coeffs[e-index]
                    assert counts[0]==coeffs[B-h+1]
                    term += inc*counts[0]
                out.append(term)
            assert sum(out)>t-s>=0
            print(u,B,s,t,out,sum(out)-(t-s))


if __name__=="__main__":
    main()

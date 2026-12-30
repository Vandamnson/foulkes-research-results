"""Check the fourfold-triangle lemma by exhaustive pairing at b=6.
The tests are all products with a common root and four copies of
the triangle at 0,1,2. Check a few products without that condition too.
"""
from itertools import combinations, combinations_with_replacement
from math import factorial, prod
from functools import cache


def mult(P, edges):
    Q = {}
    for i,j in edges:
        for x,y in [(2*i, 2*j+1),(2*j, 2*i+1)]:
            for e,w in P.items():
                t = list(e)
                t[x]+=1
                t[y]+=1
                q=tuple(t)
                Q[q]=Q.get(q,0)+(w if x==2*i else -w)
    return {e:w for e,w in Q.items() if w}


def bracket_sum(b):
    P = {}
    for i in range(b):
        for u in range(b):
            for l in range(b):
                if len({i,u,l})<3:
                    continue
                Q = {(0,)*(2*b):1}
                for edge in [(u,i),(u,i),(l,u)]+[(k,i) for k in range(b) if k not in (i,u,l)]:
                    Q = mult(Q,[edge])
                for e,w in Q.items():
                    P[e]=P.get(e,0)+w
    return {e:w*prod(factorial(k) for k in e) for e,w in P.items() if w}


def main():
    b=6
    P=bracket_sum(b)
    edges=list(combinations(range(1,b),2))
    @cache
    def product(seq):
        if not seq:
            return {(0,)*(2*b):1}
        i,j=seq[-1]
        return mult(product(seq[:-1]),[(i,j),(j,0),(0,i)])
    def pairing(seq):
        return sum(q*P.get(e,0) for e,q in product(seq).items())
    tests=list(combinations_with_replacement(edges,2))
    assert all(pairing(((1,2),)*4+t)==0 for t in tests)
    print('b =',b,'monomials in K =',len(P),'fourfold tests =',len(tests))
    seq=((1,2),(1,2),(1,3),(2,4),(3,5),(4,5))
    v=pairing(seq)
    print('control',seq,'pairing =',v)
    assert v != 0


if __name__ == '__main__':
    main()

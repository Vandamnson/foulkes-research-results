"""Check cancellation at every exterior order before truncating negative degrees."""
from bounds import Counter, G, comb, ranks, pieces, add
from itertools import product
from functools import cache
assert __debug__


@cache
def order(c,J,K):
    # Leading weights after removing the common long denominator.
    out = Counter()
    if 0<=J<=c-K+1:
        add(out,G(J,c-K+1-J),K*J+comb(J,2))
    return out


def main():
    checked = extremes = 0
    for S,T,middle,next_mid in product(range(4),repeat=4):
        all_ranks = list(ranks(S,T,middle,next_mid,False))
        candidates = list(ranks(S,T,middle,next_mid,True))
        assert set(candidates)<=set(all_ranks)
        for functional in [(1,2,-1,3,4),(-2,1,4,-3,2),(0,0,1,1,-3),(-3,-4,-2,-2,3)]:
            def values(rows):
                x = [sum(a*b for a,b in zip(row,functional)) for row in rows]
                return min(x),max(x)
            assert values(candidates)==values(all_ranks)
            extremes += 1
        for A,B,f,g,h in all_ranks:
            for c in (5,8):
                for J in range(c+3):
                    before = Counter()
                    add(before,order(c,J,2),0,S)
                    add(before,order(c,J-1,2),1,S-A)
                    add(before,order(c,J-1,2),2,-(T-B))
                    add(before,order(c,J-2,2),3,-T)
                    after = Counter()
                    for n,K,l,w,t in pieces(S,T,A,B,f,g,h):
                        # l=t on the source and l=t+1 on the target.
                        assert 0<=t<=2 and 0<=l-t<=1
                        add(after,order(c,J-l,K),w,(-1)**(l-t)*n)
                    assert {i:v for i,v in before.items() if v}=={
                        i:v for i,v in after.items() if v}
                    checked += 1
    print("degreewise signed characters before and after the second map",checked)
    print("rank objective extrema checked against full enumeration",extremes)


if __name__=="__main__":
    main()

"""Check all B in selected intervals by a transposed plethysm calculation."""
from ordinary import test,actual,base,sys
from collections import Counter
sys.path.insert(0,str(base/"binary-diagonal"))
from endpoints import ordinary as multiplicities
assert __debug__


def main():
    C = Counter()
    print("a b L nu last_B S T")
    for a,b,nu in ((21,22,(3,2,2,2,2)),(22,23,(3,2,2,2,2,2)),
                   (21,23,(3,2,2,2,2,2,2,1)),(20,21,(3,3,2,2,2,2,2,2))):
        L = len(nu)+2
        S,T = multiplicities(a,b,nu),multiplicities(b,a,nu)
        for B in S:
            if test(a,nu,B):
                assert 0<=S[B]<=T[B]
                C["ordinary comparisons"] += 1
                C["above height squared"] += int(B>L*L)
                C["beyond two-site shortcut"] += int(B+sum(nu[:2])>=3*(a+1))
                C["strict with positive source"] += int(0<S[B]<T[B])
        top = max(B for B in S if test(a,nu,B))
        h = min(top,3*(a+1)-sum(nu[:2])-1)
        for n,c,val in ((a,b,S[h]),(b,a,T[h])):
            assert val==actual(n,c,(h,)+nu)[-1]
            C["capped values cross-checked"] += 1
        print(a,b,L,''.join(map(str,nu)),top,S[top],T[top],flush=True)
    assert C["beyond two-site shortcut"] and C["above height squared"]
    for key in sorted(C):
        print(key,C[key])


if __name__=="__main__":
    main()

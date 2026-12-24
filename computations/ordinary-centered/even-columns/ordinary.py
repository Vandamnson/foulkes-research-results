"""Test the ordinary comparison on actual partitions with tall columns."""
from collections import Counter
from sectors import parts
from full import ordinary
from comparison import direct,trace
assert __debug__


def main():
    seen=Counter()
    best=None
    for a,b in ((4,5),(4,6),(5,6),(5,7),(6,7)):
        for p in range(a,2*a+3):
            for nu in parts(p):
                if len(nu) not in (3,4) or nu[1]<2:
                    continue
                if len(nu)==4 and (nu[0]>5 or a>5 or nu[-1]>2):
                    continue
                if len(nu)==3 and nu[0]>7:
                    continue
                for B in sorted({nu[0],(a*b-p)//2}):
                    lam=(a*b-B-p,B)+nu
                    if lam[0]<B or B<nu[0]:
                        continue
                    S,T=[direct(n,c,lam) for n,c in ((a,b),(b,a))]
                    for n,c,value in ((a,b,S),(b,a,T)):
                        values=ordinary(n,c,nu)
                        assert values[B]-values[B-1]==value
                        seen["independent multiplicities"]+=1
                    assert T>=S>=0
                    seen["inputs"]+=1
                    seen["strict"]+=T>S
                    seen["positive source"]+=S>0
                    seen["four rows in tail"]+=len(nu)==4
                    seen["at least twice the degree"]+=p>=2*a
                    seen["at least twice the degree and strict"]+=(p>=2*a and T>S)
                    if p>=2*a and S>0 and T>S:
                        case=(T-S,a,b,lam,S,T)
                        best=max(best,case) if best else case
        trace.cache_clear()
    for label,n in sorted(seen.items()):
        print(label,n)
    print("largest strict gap above cutoff with positive source, a, b, diagram, S, T",best)
    assert best


if __name__=="__main__":
    main()

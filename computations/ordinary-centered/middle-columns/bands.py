"""Check the moving counts through n at two empty intervals, using integer cutoffs."""
from collections import Counter
from itertools import combinations_with_replacement
assert __debug__


def main():
    T=Counter()
    # Three consecutive illustrative bands. Unlike the exponents in Theorem 3
    # these are small finite surrogates for the ordering argument alone.
    bands=((1,3),(3,6),(6,10))
    for a in (24,31,42):
        vals=sorted({0,1,2,3,4,6,7,10,11,a//2,a-11,a-10,a-7,a-6,a-4,a-3,a-2,a-1,a})
        for heights in combinations_with_replacement(vals,4):
            sd={min(h,a-h) for h in heights}
            empty=[(J,K) for J,K in bands if not any(J<w<=K for w in sd)]
            if len(empty)<2:
                continue
            for gap in (1,2,3,4,6,7,10,11):
                free=[(J,K) for J,K in empty if not J<gap<=K]
                assert free
                T["pairs of empty bands and step sizes"]+=1
                T["one interval lost to the step"]+=len(free)<len(empty)
                n=a+gap
                for J,K in free:
                    classes=[]
                    for h in heights:
                        if h<=J:
                            classes.append(0)
                        elif n-h<=2*J:
                            classes.append(2)
                            T["loss larger than J"]+=n-h>J
                        else:
                            classes.append(1)
                            assert min(h,n-h)>K
                            T["formerly nearly full"]+=a-h<=J
                        T["column classifications"]+=1
                    assert sorted(classes)==classes
    for k,v in T.items():
        print(k,v)
        assert v>0
    # Columns are counted by distinct lengths even with repetitions.
    found=Counter()
    for a in range(4,12):
        for u in combinations_with_replacement(range(7),a-2):
            row=(9,8)+u[::-1]
            D=len(set(row)-{0})
            ht={sum(x>=j for x in row) for j in range(1,row[0]+1)}
            assert len(ht)==D
            allsizes=(set(row[2:])|{min(h,a-h) for h in ht})-{0}
            assert len(allsizes)<=2*D-2
            found["distinct size tests"]+=1
            found["attains count bound"]+=len(allsizes)==2*D-2
    for a in range(10,28):
        for u in combinations_with_replacement((0,1,3,5,7,9,11),5):
            row=(20,17)+u[::-1]+(0,)*(a-7)
            D=len(set(row)-{0})
            heights={sum(x>=j for x in row) for j in range(1,row[0]+1)}
            assert heights=={max(i for i,w in enumerate(row,1) if w==v)
                             for v in set(row)-{0}}
            for L in (3,4,5,6,7):
                if sum(u)>=(L-2)*L:
                    continue
                sizes=(set(u)|{min(h,a-h) for h in heights})-set(range(L))
                assert len(sizes)<=D-2
                found["corner bound with area"]+=1
                found["sharp corner bound"]+=len(sizes)==D-2 and D>2
    for k,v in found.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()

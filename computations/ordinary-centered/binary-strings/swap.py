"""Check swap projection on ordered strings and actual finite scalar examples."""
from itertools import combinations_with_replacement
from math import prod, comb
from pathlib import Path
import sys
from chains import slice_points, rank
from strings import predicted, top_strings
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"binary-correction"))
from finite import sample
assert __debug__


def matrix(caps, d, target, symmetric):
    K = sum(caps)//2
    domain = slice_points(caps,d)
    positions = slice_points(caps,K+target)
    def values(y):
        return [prod(comb(i,j) for i,j in zip(y,a)) for a in domain]
    rows = []
    for y in positions:
        if sum(min(j,n-j) for j,n in zip(y,caps)) > d+5:
            continue
        row = values(y)
        if symmetric:
            assert target == 0
            rev = tuple(n-j for j,n in zip(y,caps))
            row = [a+b for a,b in zip(row, values(rev))]
        rows.append(row)
    return rank(rows)


def verify_ranks():
    boxes = strict = 0
    for size in range(3,6):
        for caps in combinations_with_replacement((2,4,6),size):
            K = sum(caps)//2
            for d in (0,2,4):
                if K-d < 2:
                    continue
                # Spin K-i has multiplicity equal to the ith difference
                # from the end, in the complete tensor product.
                seq = [len(slice_points(caps,i)) for i in range(d+1)]
                mult = [seq[0]]+[a-b for a,b in zip(seq[1:],seq)]
                zero = matrix(caps,d,0,True)
                one = matrix(caps,d,1,False)
                two = matrix(caps,d,2,False)
                less = 0
                # For e=2 the second channel takes all spins except K-d.
                # Use the image from weight -(K-d+1) to reach weight two.
                if d:
                    less = matrix(caps,d-1,2,False)
                assert zero == predicted(0,mult)
                assert one == two == predicted(1,mult)
                assert zero+less == predicted(2,mult)
                boxes += 1
                strict += K > d+5
    print(boxes, "spin cutoffs at three auxiliary degrees,",
          strict,"with strict truncation at weight zero")


def numerical():
    for L in (2,4,6,8,10):
        v = L+8
        h = v-2
        b = 2*(h+v)-L-1
        assert b % 2 and h >= L+5 and v < 2*L+11
        S,T,A,B = sample(h,b)
        assert 0 < S == A <= T and B-T == predicted(0,top_strings((),(v,),L))
        print(f"L={L} h={h} b={b} S=A={A} T={T} loss={B-T}")


if __name__ == "__main__":
    verify_ranks()
    numerical()

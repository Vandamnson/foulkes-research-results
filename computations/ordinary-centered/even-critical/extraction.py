"""Test the original extraction in divided monomial bases, independent of GT."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"alternating-critical"))
from wedge import P, binary, column, inputs

assert __debug__


def check(d,wt):
    pivots = {}
    count = 0
    for c in inputs(len(wt),d,d+1,wt):
        count += 1
        v = column(c)
        while v:
            k = max(v)
            if k not in pivots:
                inverse = pow(v[k],-1,P)
                pivots[k] = {key:value*inverse%P for key,value in v.items()}
                break
            factor = v[k]
            for i,num in pivots[k].items():
                value = (v.get(i,0)-factor*num)%P
                if value:
                    v[i] = value
                else:
                    v.pop(i,None)
    # Only the binary rectangle is present for these dimensions.
    assert d == 2 or len(wt)<d
    assert count-len(pivots)==binary(wt), (d,wt,count,len(pivots))
    return count,count-len(pivots)


def test(d,weights):
    rows = [check(d,w) for w in weights]
    print("degree",d,"weights",len(rows),"columns",sum(a for a,b in rows),
          "aggregate nullity",sum(b for a,b in rows))


if __name__ == "__main__":
    print("prime",P)
    for d in (2,4):
        n = d*(d+1)
        test(d,((n-i-j,i,j) for i in range(n//2+1)
                 for j in range(1+min(i,n-2*i))))
    test(6,[(21,21),(21,20,1),(20,20,2),(21,19,2)])

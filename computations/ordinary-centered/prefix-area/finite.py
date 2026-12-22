"""Compare the first-order formula and its first correction to direct extraction."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"linear-area"))
from support import shape_data, prediction
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"generator-count"))
from crossing import weyl_table

assert __debug__


def run():
    data = {v: table for p in range(2, 11) for v,table in shape_data(p).items()
            if table and len(v) <= 5}
    print("a b profiles below p-at-least-a boundary minus-one unchanged")
    for a,b in ((7,8), (8,11), (9,10), (10,12), (11,12), (12,13), (13,18),
                (14,15), (16,20), (18,19), (22,23), (27,31)):
        nu_list = [v for v in data if len(v)+2 <= a and v[0] <= a]
        pmax = max(map(sum,nu_list))
        below = above = boundary = minus = zero = 0
        for (nu,t),(mu,s) in zip(weyl_table(b,a,nu_list), weyl_table(a,b,nu_list)):
            assert mu == nu
            p,w = sum(nu),nu[0]
            end = 2*a-p-w+3
            for B in range(w,1+min(end,(a*b-p)//2)):
                if w == 2 and B == end:
                    continue
                i = B+pmax
                actual = t[i]-t[i-1]-s[i]+s[i-1]
                expect = prediction(a,b,data[nu],B,2*a+5)
                corr = int(B==end and all(v%2==0 for v in nu[1:]))
                assert actual == expect-corr >= 0,(a,b,nu,B,actual,expect,corr)
                if B < end:
                    below += 1
                    above += p >= a
                else:
                    boundary += 1
                    minus += corr
                    zero += 1-corr
        print(a,b,len(nu_list),below,above,boundary,minus,zero,flush=True)


if __name__=="__main__":
    run()

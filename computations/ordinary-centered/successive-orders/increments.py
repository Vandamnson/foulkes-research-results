"""Successive orders in ordinary multiplicities via packed monomial Weyl extraction."""
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "linear-area"))
from support import weyl_table, shape_data, partitions

assert __debug__

def differences(a,b,tails):
    m = max(map(sum,tails))
    for (nu,x),(key,y) in zip(weyl_table(b,a,tails),weyl_table(a,b,tails)):
        assert key == nu
        w = [v-u for u,v in zip(y,x)]
        z = [w[m+k]-w[m+k-1] for k in range((a*b-sum(nu))//2+1)]
        yield nu,z

def steps(a,b,tails):
    for (nu,x),(key,y) in zip(differences(a,b,tails), differences(a,b-1,tails)):
        assert nu == key
        yield nu,[v-u for u,v in zip(y,x)]

def lead(b,B,data):
    return sum(v*partitions(1,hooks,B-b-e)[B-b-e]
               for (e,hooks),v in data.items() if b+e <= B)

def run():
    vals = {nu:data for p in range(2,9) for nu,data in shape_data(p).items()}
    rows = positive = first = extra = inside = edge = 0
    for a,b,m in [(6,8,5),(7,13,5),(8,10,6),(9,14,6),(9,18,6),(9,20,6),
                  (12,17,6),(14,15,8),(16,23,7),(20,29,7),(25,31,7),
                  (31,60,6),(32,66,6),(38,39,5)]:
        tails = [nu for nu in vals if sum(nu) <= m]
        count = nz = 0
        for nu,x in steps(a,b,tails):
            data = vals[nu]
            firstB = b+min(e for e,_ in data) if data else None
            end = b+min(b,2*a)+1-2*sum(nu)
            for B in range(nu[0],len(x)):
                v = x[B]
                exc = nu == (2,) and B == b
                want = bool(data) and B>=firstB and not exc
                assert v>=0 and (v>0)==want, (a,b,nu,B,v,firstB,exc)
                if B == firstB:
                    first += 1
                    assert v == sum(k for (e,_),k in data.items() if B==b+e)
                if B < end:
                    assert v == lead(b,B,data), (a,b,B,nu)
                    inside += 1
                elif B == end:
                    correction = int(len(nu)==1)*(1+int(b==2*a))
                    assert v == lead(b,B,data)-correction, (a,b,B,nu,v,lead(b,B,data))
                    edge += 1
                extra += exc
                count += 1
                nz += v>0
        print((a,b,m),"ordinary increments",count,"positive",nz)
        rows += count
        positive += nz
    print("total",rows,"positive",positive,"strict support onsets",first,
          "single-pair exceptions",extra)
    print("exact formula",inside,"at first correction",edge)
    assert first and extra and edge
    # A small order outside the uniform strictness claim.
    z = dict(steps(6,7,[(5,)]))[(5,)]
    print("Small endpoint (a,b,tail,B)=(6,7,(5),5)",z[5])
    assert z[5] == 0

if __name__ == "__main__":
    run()

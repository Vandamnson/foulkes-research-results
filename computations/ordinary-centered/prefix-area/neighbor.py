"""The coefficient one step past the first correction."""
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"linear-area"))
from support import shape_data, prediction
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"generator-count"))
from crossing import weyl_table

assert __debug__


def even(mu):
    return int(all(i%2 == 0 for i in mu))


def pieri(mu,k):
    # Even diagrams from which mu is obtained by adding a horizontal k-strip.
    if not mu:
        return int(k == 0)
    choices = [range(low+(low%2), v+1, 2) for low,v in zip(mu[1:]+(0,), mu)]
    return sum(sum(m)+k == sum(mu) for m in product(*choices))


def run():
    data = {v: table for p in range(4,11) for v,table in shape_data(p).items()
            if table and len(v) <= 4 and v[0] >= 4}
    print("a b tests extra-term max-correction")
    total = 0
    for a,b in ((6,7),(7,8),(8,9),(9,10),(10,13),(11,12),(12,13),(13,14),
                (15,16),(17,18)):
        sample = [nu for nu in data if 2*nu[0]+sum(nu) <= 2*a+4]
        shift = max(map(sum,sample))
        cases = extra = largest = 0
        for (nu,t),(mu,s) in zip(weyl_table(b,a,sample), weyl_table(a,b,sample)):
            assert mu == nu
            w,tail = nu[0],nu[1:]
            B = 2*a-sum(nu)-w+4
            assert w <= B <= (a*b-sum(nu))//2
            i = B+shift
            actual = t[i]-t[i-1]-s[i]+s[i-1]
            base = prediction(a,b,data[nu],B,2*a+5)
            debit = even(tail)+pieri(nu,w-1)+pieri(tail,2)+pieri(tail,3)
            credit = int(B==w and tail[:1]==(w,) and even(tail[1:]))
            assert actual == base-debit+credit >= 0,(a,b,nu,B,actual,base,debit,credit)
            cases += 1
            extra += credit
            largest = max(largest,debit-credit)
            total += 1
        print(a,b,cases,extra,largest,flush=True)
    print("total",total)


if __name__=="__main__":
    run()

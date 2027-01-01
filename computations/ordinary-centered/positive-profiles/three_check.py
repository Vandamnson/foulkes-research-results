"""Compare the kernel classification with the slot operators on full weight spaces."""
from pathlib import Path
import sys
from profiles import profiles
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "critical-factor"))
from chains import chains, root, swap, impose, add, P


def labels(b):
    for l in range(b + 1):
        for q in range(l, (3*b-l)//2+1):
            yield (3*b-q-l, q, l)


def test(b):
    tested = width = exceptional = multiple = patterns = 0
    for d in range(1, b//2+1):
        for r in profiles(b+d, 3, b):
            if r[-1] < d:
                continue
            patterns += 1

            def transfer(v):
                for i, k in enumerate(r, 1):
                    for _ in range(k):
                        v = root(4, i, v)
                        if not v:
                            return {}
                return v

            for lam in labels(b):
                A, q, l = lam
                src = [{chain + (lam+(0,),): 1} for chain in chains(lam, (b,)*3)]
                assert len(src) == 1 + min(A-q, q-l, A-b, b-l)
                ker = impose(src, transfer)
                tested += 1
                multiple += len(src) > 1
                if A < b+d:
                    assert len(ker) == len(src)
                    width += 1
                    continue
                extra = b == 2*d and q > b and q % 2 == 1 and l % 2 == 0
                assert len(ker) == int(extra), (r, lam, len(src), len(ker))
                if extra:
                    exceptional += 1
                    for i in (1, 2):
                        assert not add(swap(i, b, ker[0]), ker[0])
    print(b, patterns, tested, multiple, width, exceptional, flush=True)


if __name__ == "__main__":
    assert __debug__
    print("prime", P)
    print("degree profiles labels repeated low-width extra-sign")
    for b in range(2, 10):
        test(b)

"""Reproduce exactly the older finite-rank rows used above b=8."""
from pathlib import Path
from importlib.util import module_from_spec, spec_from_file_location
import sys

sys.dont_write_bytecode = True
file = Path(__file__).resolve().parents[1] / "planar-kernel" / "certificate.py"
spec = spec_from_file_location("planar", file)
P = module_from_spec(spec)
spec.loader.exec_module(P)
assert all(P.P%d for d in range(2,1002))

for b in range(10,30,2):
    S = P.System(b)
    target = len(S.basis)-2
    S.differences()
    splits = len(S.piv)
    for extra in P.PATTERNS:
        size = 3+len(extra)
        # These rows have four copies of the same edge, followed by
        # the extra edges and b-size-1 leaf factors.
        for q, row in P.triangle_rows(S,size,extra):
            assert sum(q)==b-size-1
            S.insert(row)
            if len(S.piv)==target:
                break
        if len(S.piv)==target:
            break
    print('b =',b,'columns =',target+2,'split rank =',splits,'combined rank =',len(S.piv))
    assert len(S.piv)==target

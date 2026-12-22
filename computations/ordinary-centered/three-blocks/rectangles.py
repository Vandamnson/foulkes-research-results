"""Small rectangle multiplicities for the unmarked factor, by alternants."""
from pathlib import Path
import sys

assert __debug__
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three-receivers"))
from alternants import coeff

for h, values in [(4, {4: 1, 8: 3, 10: 5}),
                  (5, {6: 1, 10: 6, 12: 33, 14: 370})]:
    step = min(values)
    assert {q % step for q in values if q != step} == set(range(0, step, 2))
    for q, expected in values.items():
        result = coeff((q,) * h, h)
        print(f"height {h} width {q} multiplicity {result}", flush=True)
        assert result == expected
    first = min(q for q in values if q != step)
    for q in range(first, 500, 2):
        assert any(m <= q and values[m] >= 3 and (q-m) % step == 0
                   for m in values)

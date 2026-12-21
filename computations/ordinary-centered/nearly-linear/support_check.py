"""Compare the predicted first index with two direct monomial Weyl calculations."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "linear-area"))
from support import weyl_table, shape_data

assert __debug__
data = {nu: v for p in range(3, 11) for nu, v in shape_data(p).items()
        if v and len(nu) <= 5}
print("a b profiles legal equal below-min delayed early wrong-at-B0 later-zeros")
for a, b in [(7, 8), (9, 10), (11, 12), (11, 14), (12, 13), (14, 17),
             (16, 17), (20, 23), (26, 27), (34, 35)]:
    sample = sorted(nu for nu in data if a//4 < sum(nu) < a and len(nu) <= a-2)
    m = max(map(sum, sample))
    tests = zeros = below = delayed = early = wrong = later = 0
    examples = []
    for (nu, target), (mu, source) in zip(weyl_table(b, a, sample),
                                          weyl_table(a, b, sample)):
        assert nu == mu
        v = data[nu]
        q0 = min(j for j, h in v)
        first = a+1+q0
        expected = sum(count for (j, h), count in v.items() if j == q0)
        last = (a*b-sum(nu))//2
        assert first <= last
        below += first < nu[0]
        seen = last+1
        for B in range(nu[0], last+1):
            i = m+B
            s = source[i]-source[i-1]
            t = target[i]-target[i-1]
            assert t >= s >= 0
            z = t-s
            if z:
                seen = min(seen, B)
            tests += 1
            zeros += z == 0
            later += B > first and z == 0
            if B == first:
                wrong += z != expected
                if z != expected:
                    examples.append((nu, first, expected, z))
        delayed += seen > max(first, nu[0])
        early += seen < first
    print(a, b, len(sample), tests, zeros, below, delayed, early, wrong, later)
    if examples:
        print("exceptions (tail, B0, predicted, observed)", examples)
    if a >= 26:
        assert not (wrong or delayed or early or later)

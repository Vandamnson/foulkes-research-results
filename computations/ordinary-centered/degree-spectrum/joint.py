"""Two-row joint requirements with designated coordinate centers."""
from itertools import product
from math import lcm
from covers import direct


def feasible(intervals, k):
    return all(intervals) and sum(min(s) for s in intervals) <= k <= sum(max(s) for s in intervals)


def attainable(intervals, k, copies):
    # Independent actual weight choices at all ordinary entries.
    # Repetitions of any designated center use its one fixed coordinate.
    values = {0}
    for _ in range(copies):
        for choices in intervals:
            values = {a + b for a in values for b in choices if a + b <= k * copies}
    return k * copies in values


def slots(boxes, counts, centers):
    out = []
    for d, n in enumerate(counts, 1):
        vals = {u[0] for u in direct(boxes, d)}
        out.extend([vals] * n)
    return out + [{1}] * centers[0] + [{0}] * centers[1]


tests = accept = scaled = 0
for boxes in ([(None, 0), (0, None)], [(None, 1)], [(2, 1), (1, 2)], [(None, None)]):
    for n1, n2, n3, c1, c2 in product(range(3), repeat=5):
        degree = n1 + 2 * n2 + 3 * n3 + c1 + c2
        if not degree or degree % 2:
            continue
        k = degree // 2
        v = slots(boxes, (n1, n2, n3), (c1, c2))
        result = feasible(v, k)
        # In two rows greedy filling between each interval's endpoints
        # needs at most one fractional choice with denominator 1, 2 or 3.
        assert result == attainable(v, k, lcm(1, 2, 3))
        tests += 1
        accept += result
        scaled += result and not attainable(v, k, 1)
print("joint tests", tests, "feasible", accept, "needing scaling for weight assignment", scaled)

v = slots([(None, 0), (0, None)], (0, 1), (0, 0))
assert feasible(v, 1) and not attainable(v, 1, 1) and attainable(v, 1, 2)
# At order two [1 2]^2 has coefficient one at x_1^2 y_2^2.
print("one quadratic input per determinant requires a larger order")
# One label of degree two and two occurrences of one center at order two.
# Restrict the ordinary quadratic to the x direction.
v = slots([(None, 0)], (0, 1), (2, 0))
u = slots([(None, 0)], (0, 1), (0, 2))
assert not feasible(v, 2) and feasible(u, 2)
print("linked x and y centers yield different feasibility")

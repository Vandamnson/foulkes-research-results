"""Reconstruct missing marks and exhaust the strict donation schedule."""
from collections import Counter


def run(g, common):
    # Use tight common phase donor count. Different D just shifts both
    # residual degrees after this phase.
    D = g+common
    receiver = Counter()
    marks = {"Y": {1}}
    initial = {"Y": D+1}
    for j in range(1, g+1):
        initial[j] = D+1
        marks[j] = set(range(g+2-j, g+1))
    initial["Yp"] = D+1
    marks["Yp"] = {1}
    cur = dict(initial)
    edges = 0
    for c in range(common):
        deg = D
        for i in range(1, g+1):
            assert deg > receiver[i]
            deg -= 1
            receiver[i] += 1
            edges += 1

    for i in range(g, 0, -1):
        seq = [1]
        if i > 1:
            seq.extend(["Yp", "Y"])
        seq.extend(range(2, g-i+2))
        assert len(seq) == len(set(seq))
        assert set(seq) == {j for j, A in marks.items() if i not in A}
        for j in seq:
            assert cur[j] > receiver[i]
            cur[j] -= 1
            receiver[i] += 1
            edges += 1
        receiver_weight = g if i == 1 else g-i+3
        assert receiver[i] == D-g+receiver_weight
    for j in cur:
        assert cur[j] == initial[j]-g+len(marks[j])
    return edges


for c in (0, 1, 7):
    edges = sum(run(g, c) for g in range(3, 201))
    print("common donors before T1", c, "strict edges", edges, "3 <= g <= 200")

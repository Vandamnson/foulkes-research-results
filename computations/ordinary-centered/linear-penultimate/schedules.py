"""Reconstruct missing marks and exhaust both donation schedules."""
from collections import Counter


def run(g, plus):
    # Use tight common phase donor count. Different D just shifts both
    # residual degrees after this phase.
    D = g+1
    common = D-g+1-2*plus
    receiver = Counter()
    marks = {"Y": {1}}
    initial = {"Y": D+plus}
    for j in range(1, g+plus):
        initial[j] = D+plus
        marks[j] = set(range(g+1-j+plus, g+1))
    if plus:
        initial["X"] = D+1
        marks["X"] = set()
        initial["Yp"] = D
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
        seq = ["X", 1] if plus else []
        if i > 1:
            seq.extend(["Yp", "Y"] if plus else ["Y"])
        seq.extend(range(1+plus, g-i+1+plus))
        assert len(seq) == len(set(seq))
        assert set(seq) == {j for j, A in marks.items() if i not in A}
        for j in seq:
            assert cur[j] > receiver[i]
            cur[j] -= 1
            receiver[i] += 1
            edges += 1
        receiver_weight = g if i == 1 else g-i+2+plus
        assert receiver[i] == D-g+receiver_weight
    for j in cur:
        assert cur[j] == initial[j]-g+len(marks[j])
    return edges


for plus in (0, 1):
    edges = sum(run(g, plus) for g in range(3, 201))
    print("rank g+"+str(plus), "strict edges", edges, "3 <= g <= 200")

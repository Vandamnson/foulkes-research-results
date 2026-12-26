"""Local superbrackets, computed independently by sparse matrix composition.

One commuting core letter and one later even deficit letter, two odd
Y letters u,v and three odd Z letters 1,2,3 in that order.
"""
from itertools import combinations, product


def act(op, mon):
    p, w, letters = mon
    mode, y, z, parity = op
    c = 1
    row = list(letters)
    for index in y:
        if index not in row:
            return 0, None
        loc = row.index(index)
        c *= (-1)**loc
        del row[loc]
    if z >= 0:
        if z in row:
            return 0, None
        c *= (-1)**sum(x < z for x in row)
        row = sorted(row+[z])
    if mode in ("B",):
        c *= p
        p -= 1
    if mode in ("A", "AW"):
        p += 1
    if mode in ("DW", "AW", "CW"):
        c *= w
        w -= 1
    return (c, (p, w, tuple(row))) if c else (0, None)


ops = {"DW": ("DW", [], 2, 1), "AW": ("AW", [], -1, 0),
       "DV": ("DV", [1], 0, 0)}
for z in (2, 3, 4):
    ops["A"+str(z)] = ("A", [z], -1, 1)
for y in (0, 1):
    ops["B"+str(y)] = ("B", [y], -1, 1)
    ops["CW"+str(y)] = ("CW", [y], -1, 1)
    for z in (2, 3, 4):
        ops["C"+str(z)+str(y)] = ("C", [y, z], -1, 0)


def bracket(a, b, mon):
    out = {}
    sign = -(-1)**(ops[a][-1]*ops[b][-1])
    for i, j, s in [(a, b, 1), (b, a, sign)]:
        c, m = act(ops[j], mon)
        if not c:
            continue
        d, m = act(ops[i], m)
        if d:
            out[m] = out.get(m, 0)+c*d*s
    return {m: c for m, c in out.items() if c}


if __name__ == "__main__":
    relations = {("DW", "A2"): (1, "AW")}
    for y in ("0", "1"):
        relations["DW", "C2"+y] = (1, "CW"+y)
        relations["AW", "B"+y] = (-1, "CW"+y)
        for z in ("2", "3", "4"):
            relations["A"+z, "B"+y] = (-1, "C"+z+y)
    for kind in ("B", "CW", "C2", "C3", "C4"):
        relations["DV", kind+"0"] = (-1, kind+"1")
    n = 0
    seen = set()
    for size in range(6):
        for letters in combinations(range(5), size):
            for w in range(5):
                p = 5+sum(1 if x < 2 else -1 for x in letters)-w
                if p < 0:
                    continue
                mon = p, w, letters
                for a, b in product(ops, repeat=2):
                    val = bracket(a, b, mon)
                    ref = {}
                    if (a, b) in relations or (b, a) in relations:
                        key = (a, b) if (a, b) in relations else (b, a)
                        sign, op = relations[key]
                        if key != (a, b):
                            sign *= -(-1)**(ops[a][-1]*ops[b][-1])
                        c, m = act(ops[op], mon)
                        if c:
                            ref = {m: sign*c}
                            seen.add(key)
                    assert val == ref, (a, b, mon, val, ref)
                    n += 1
    assert seen == set(relations)
    print("operators", len(ops), "nonzero bracket pairs", len(seen))
    print("ordered identities on site generators", n)

    # Reserved exterior factors in (G2) and (G3), at one core column.
    # Matching mixed contractions give a repeated empty in the joint product.
    pre = ["AW", "B1", "CW0", "CW1", "DV", "DW"] + [
        "C"+str(z)+str(y) for z in (2, 3, 4) for y in (0, 1)]
    checks, repeated = 0, 0
    for s in range(4, 61):
        empty = (s+1, 0, ())
        fixed = [empty]+[(s-1, 0, a) for a in combinations((2, 3, 4), 2)]
        mixed = [(s+1, 0, (0, z)) for z in (2, 3, 4)]
        factors = fixed+mixed
        assert all((1+len(m[2])) % 2 == 1 for m in factors)
        for op in pre:
            for j, term in enumerate(factors):
                coeff, val = act(ops[op], term)
                checks += 1
                if coeff:
                    assert term in mixed and op == "C"+str(term[2][1])+"0"
                    assert val == empty and val in factors[:j]+factors[j+1:]
                    repeated += 1
    assert repeated == 57*3
    print("reserved-factor tests", checks, "repeated empty cancellations", repeated)

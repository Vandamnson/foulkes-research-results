"""Check the group moves of Slack.md, including occupied destinations."""
from collections import Counter, defaultdict
from itertools import product
from random import Random


def try_moves(original, picked, parity, H, radii, one):
    # Indices refer to a chosen representative of the original joint orbit.
    groups = defaultdict(list)
    occupancy = Counter()
    departs = defaultdict(list)
    for i, (z, p) in enumerate(original):
        occupancy[z] += 1
        if i in picked:
            assert p > 0 and p % 2 == parity
            groups[z].append(i)
        else:
            departs[z].append(i)
    entries = defaultdict(list)
    for z, indices in groups.items():
        if one:
            assert len(groups) == 1 and radii[0] >= 2*abs(z-H)+2
            t = 0
        else:
            t = next(t for t, r in enumerate(radii) if r >= 8*(1+abs(z-H)))
        entries[t].append((z, indices, True))
    records, pending = {}, []
    new = list(original)
    touched = set()
    chained = collisions = 0
    cost = forced = 0
    for t, r in enumerate(radii):
        pending += entries[t]
        count = len(pending)
        assert count <= r//2
        if not count:
            continue
        # Occupied destinations may have both selected and unselected labels.
        slots = sorted(range(H+r, H+2*r), key=lambda u: (occupancy[u], u))[:count]
        N = sum(occupancy[z] for z in range(H+r, H+2*r))
        assert r*sum(occupancy[u] for u in slots) <= N*count
        waiting = []
        for (z, indices, selected), dest in zip(pending, slots):
            assert dest > z and dest not in records
            records[dest] = z, selected
            if departs[dest]:
                chained += 1
                waiting.append((dest, departs[dest], False))
            collisions += int(dest in groups)
            for i in indices:
                assert i not in touched and original[i][0] == z
                touched.add(i)
                p = original[i][1]
                new[i] = dest, (p//2 if selected else p)
                cost += dest-z
                if selected:
                    forced += (p+1)//2
                    if not one:
                        assert dest-z <= 65*(abs(z-H)+1)
                else:
                    assert dest-z < 8*(z-H)
        pending = waiting
    assert not pending and picked <= touched
    assert forced == sum(p for z, p in original)-sum(p for z, p in new)
    # Decode without inspecting picked, old occupancy, or old pair counts.
    def decode(item):
        z, p = item
        if z not in records:
            return z, p
        old, selected = records[z]
        return old, (2*p+parity if selected else p)
    assert list(map(decode, new)) == original
    assert sorted(map(decode, sorted(new))) == sorted(original)
    assert cost == sum(z-decode((z, p))[0] for z, p in new)
    # A final pair determines both the original pair and the transfer.
    assert len({(new[i], original[i], new[i][0]-original[i][0])
                for i in range(len(new))}) == len(set(new))
    return chained, collisions, len(records)


def main():
    rng = Random(38019)
    H = 73
    counts = Counter()
    # Dense bands force repeated displacement instead of choosing empty values.
    radii = [1, 4, 16, 64, 256, 1024]
    base = [(H+z, (z+2) % 9) for z in range(1, 512)]
    dense = base + [(H+z, t) for z in range(16, 32) if z != 16 for t in range(5)]
    for parity in (0, 1):
        candidates = [H+v for v in (-5, -1, 0, 1, 4, 16, 22, 29)]
        original = dense + [(z, p) for z in candidates
                           for p in (2+parity, 4+parity, 7-parity)]
        for choices in product((0, 1), repeat=len(candidates)):
            chosen = {z for z, flag in zip(candidates, choices) if flag}
            picked = {i for i, (z, p) in enumerate(original)
                      if z in chosen and p and p % 2 == parity}
            c, o, n = try_moves(original, picked, parity, H, radii, False)
            counts.update(multi=1, displaced=c, selected_again=o, moved=n)
    for _ in range(100):
        parity = rng.randrange(2)
        z = H+rng.randrange(-6, 7)
        r = max(rng.randint(5, 15), 2*abs(z-H)+2)
        old = base + [(z, 2+parity)]*11 + [(z, 6+parity)]*5
        picked = set(range(len(base), len(base)+rng.randint(1, 15)))
        c, o, n = try_moves(old, picked, parity, H, [r*2**j for j in range(9)], True)
        counts.update(single=1, displaced=c, moved=n)
    assert counts["selected_again"] and counts["displaced"]
    print("all subsets, two parities =", counts["multi"])
    print("partly split large groups =", counts["single"])
    print("group moves =", counts["moved"], "displacements =", counts["displaced"])
    print("occupied destinations containing selected labels =", counts["selected_again"])


if __name__ == "__main__":
    main()

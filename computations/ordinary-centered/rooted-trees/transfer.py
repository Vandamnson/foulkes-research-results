"""Active choices in all three tests of Section 2, with labeled anchors."""


def test(n, mode):
    # Each active ternary bracket is (its own occupied root, x, y).
    # Root names may coincide. At the desired receiver all assignments
    # are compared after sorting the list of unoccupied endpoints.
    p = 2 if mode == "redirect" else 3
    leaves = list(range(n))
    u,f,z = n,n+1,n+2
    pairs = []
    left = leaves[p:]
    for i in leaves[:p]:
        if len(left) % 2:
            j = left.pop()
            pairs.extend([(u,j),(j,i)])
        else:
            pairs.append((u,i))
    for i,j in zip(left[::2],left[1::2]):
        pairs.extend([(i,j),(i,j)])
    assert len(pairs)==n
    doubles = (n-p)//2
    if mode != "plain":
        pairs.append((f,u if mode=="redirect" else z))
    assert len(pairs)==21
    assert sum(u in e for e in pairs)==3
    total, desired, signed = 0,0,0
    for r in sorted({x for e in pairs for x in e}|{-1,-2}):
        # -1 denotes a receiver outside. -2 can leave f available
        # by hitting the same private block.
        start = {f} if r not in (f,-2) else set()
        table = {(frozenset(start),()): (1,1)}
        for x,y in pairs:
            next_table = {}
            for (taken,out), (count,s) in table.items():
                for mark,end,sg in [(x,y,-1),(y,x,1)]:
                    if r in (x,y) and r!=mark:
                        continue
                    if mark!=r and mark in taken:
                        continue
                    key = (taken|{mark}, tuple(sorted(out+(end,))))
                    a,b = next_table.get(key,(0,0))
                    next_table[key] = a+count,b+sg*s
            table = next_table
        for (taken,out),(count,s) in table.items():
            total += count
            free = [x for x in out if x!=f]
            assert len(free) >= 20
            if r!=u:
                assert free.count(u)>=2
            elif len(set(free))==len(free):
                assert free==leaves
                assert (f in out)==(mode!="plain")
                assert (z in taken)==(mode=="extra")
                assert set(leaves)-taken==set(leaves[:p])
                desired += count
                signed += s
    assert abs(signed)==desired==2**doubles
    print(mode, "assignments",total,"wanted",desired,"signed",signed)


if __name__=="__main__":
    for config in [(21,"plain"),(20,"extra"),(20,"redirect")]:
        test(*config)

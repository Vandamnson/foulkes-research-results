"""Cross-check donor selection and transitions on individual positions."""
from collections import deque
from functools import lru_cache
from itertools import combinations
from transitions import check, transitions


@lru_cache(None)
def choose(r, s, supply):
    # Scan a sorted list. Skip a label if it fails the current threshold.
    chosen = []
    rest = []
    for d in supply + (r,)*(r+1+s):
        if len(chosen) <= r+s and d >= max(1, len(chosen)-s):
            chosen.append(d)
        else:
            rest.append(d)
    assert len(chosen)==r+1+s
    assert all(d>=r-j for j,d in enumerate(reversed(chosen)))
    return s,tuple(chosen),next((d for d in rest if d<r),0)


@lru_cache(None)
def selections(donors):
    # Use labeled hit sets, then collapse repetitions of equal degrees.
    n=len(donors)
    options=set()
    for size in range(n+1):
        for hits in combinations(range(n),size):
            raw=tuple(d-(i in hits) for i,d in enumerate(donors))
            survivors=tuple(sorted(d for d in raw if d))
            eligible=frozenset(d for i,d in enumerate(donors) if i not in hits)
            options.add((size,survivors,eligible))
    return options


def advance(r,state):
    s,donors,extra=state
    h=r+1
    result=set()
    for marks,live,eligible in selections(donors):
        # "other" includes u, main receivers and ignored positions.
        for kind in ("other","external","donor","extra"):
            loss=len(donors)-len(live)
            n=s-loss+int(kind=="external")
            if n<0 or (kind=="extra" and not extra):
                continue
            degrees=eligible if kind=="donor" else [extra if kind=="extra" else 0]
            for receive in degrees:
                remainder=list(live)
                if kind=="donor":
                    remainder.remove(receive)
                keep=bool(extra and kind!="extra")
                for rise in range(1+keep):
                    if kind!="other" and marks+receive<h+rise:
                        continue
                    pool=remainder+([extra+rise] if keep else [])
                    result.add(choose(r,n,tuple(sorted(d for d in pool if d<r))))
    return result


def counts(r, state):
    s,donors,extra=state
    return s,tuple(donors.count(d) for d in range(1,r+1)),extra


for r,bound in enumerate((1,2,4,7),2):
    start=(0,(r,)*(r+1),0)
    queue=deque([start])
    known={start}
    edges=0
    while queue:
        now=queue.popleft()
        nxt=advance(r,now)
        assert {counts(r,t) for t in nxt}==set(transitions(r,*counts(r,now)))
        edges+=len(nxt)
        for t in nxt-known:
            assert t[0]<=bound
            known.add(t)
            queue.append(t)
    assert {counts(r,t) for t in known}==check(r,bound)
    print(f"rank {r}: both implementations agree on {len(known)} states and {edges} directed transitions")

cases=0
for r in range(2,17):
    for t in range(121):
        for q in range(t+1):
            for s in range(q+1):
                upper=r*(r+1)+(r-2)*(t-q)-q
                lower=r+1+s+r*(r-1)//2
                if lower<=upper:
                    assert r*s <= (r-2)*t+(r-1)*(r+2)//2
                    cases+=1
print(f"staircase estimate: {cases} compatible count tuples")

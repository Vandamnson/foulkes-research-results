"""Small hooks, grade shifts, and reversing the degree redistribution."""
from collections import Counter
from math import comb
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"sum-bound"))
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"redistribution"))
from characters import partitions
from redistribution import new_degrees, dominates


def hook_test():
    count = 0
    for size in range(1,22):
        for lam in partitions(size,size):
            hooks = [top-j+sum(lam[k]>j for k in range(i+1,len(lam)))
                     for i,top in enumerate(lam) for j in range(top)]
            assert min(hooks) == 1 and len(hooks)==size
            for length in range(1,size+1):
                assert sum(u<=length for u in hooks)>=length
                count += 1
    print("Small hook bounds",count)


def growth():
    rng = Random(103249)
    trials = 0
    gains = []
    for v in (256,511,768):
        for multiple in (1,2,3):
            m = v*multiple
            for inv_eps in (1,2):
                step = v//inv_eps
                chosen = v*v//(64*m*inv_eps)
                if not chosen:
                    continue
                capacities = [rng.randrange(1,1+m//v) for _ in range(v-1)]
                weights = [1,*capacities]+[v//2,2*v//5]
                a = [1]+[0]*m
                for j in weights:
                    for t in range(j,m+1):
                        a[t] += a[t-j]
                assert comb(v//2,chosen)>=4**chosen*comb(v//16,chosen)
                for u in range(m-step+1):
                    assert a[u+step] >= 4**chosen*a[u]
                    trials += 1
                gains.append(chosen)
    print("Exact coefficient inequalities, range of marked subset sizes",trials,min(gains),max(gains))


def redistribute():
    rng = Random(440)
    counts = Counter()
    for mode in ("strip","large"):
        for K in (24,28,32,36,40):
            J = 2000*K
            for _ in range(40):
                d = 2*J*K+rng.randrange(J)
                a = 10*d
                small = sorted([(rng.randrange(7*d,9*d),rng.randrange(17)) for i in range(K-1)],
                               reverse=True)
                small[1] = small[0]
                other = [(6,4),(6,4),(1,3),(1,3),(99,J),(99,J),(8,2*J)]
                initial = other+small
                released = (12,d) if mode=="large" else (12,rng.randrange(0,9))
                before = Counter([released]+initial)
                changed = Counter(rng.randrange(len(other)) for _ in range(released[1] if mode=="strip" else 0))
                hit_log = []
                delta = 0
                for idx,r in changed.items():
                    x,k = other[idx]
                    hit_log.append((idx,x,k,r))
                    delta += 2*a+idx-x
                    other[idx] = (2*a+idx,k+r)
                remove = d+delta if mode=="strip" else 0
                assert sum(x for x,k in small)>=remove
                new = new_degrees(rng,J,K,d+sum(k for x,k in small),{k for x,k in other})
                dominates([d]+[k for i,k in small],new)
                out = Counter(other)
                out[released[0],new[0]] += 1
                history = []
                for (i,k),z in zip(small,new[1:]):
                    r = min(remove,i)
                    remove -= r
                    if r:
                        history.append(i)
                    out[i-r,z] += 1
                assert remove == 0
                # Use just the records from Section 8.
                restored = out.copy()
                restore = []
                for j,z in enumerate(new):
                    choices = [(i,k) for i,k in restored.elements() if k==z]
                    assert len(choices) == 1
                    pair = choices[0]
                    del restored[pair]
                    if j:
                        old = history[j-1] if j<=len(history) else pair[0]
                        restore.append((old,small[j-1][1]))
                    else:
                        restore.append((pair[0],released[1]))
                for idx,x,k,r in hit_log:
                    assert restored[2*a+idx,k+r] == 1
                    del restored[2*a+idx,k+r]
                    restore.append((x,k))
                restored.update(restore)
                assert restored == +before
                assert sum(i for i,k in restored.elements())-sum(i for i,k in out.elements()) == (d if mode=="strip" else 0)
                assert sum(k for i,k in out.elements())-sum(k for i,k in restored.elements()) == (d if mode=="strip" else 0)
                counts[mode] += 1
                counts["hit"] += bool(hit_log)
                counts["empty released"] += released[1]==0
    print("Recovered large-site and strip records",counts["large"],counts["strip"])
    print("Strip records with hits, degree-zero releases",counts["hit"],counts["empty released"])
    # The rejected transfer attempted to shorten five positive degrees to four.
    inp = [65017,9,9,2,6]
    old = [14384,16927,16520,17212]
    assert sum(inp)==sum(old) and sum(sorted(inp)[1:])<sum(old)
    print("Negative control, prefix deficit in discarded transfer",sum(old)-sum(sorted(inp)[1:]))



if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    hook_test()
    growth()
    redistribute()

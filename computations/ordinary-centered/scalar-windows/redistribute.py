"""Section 4. Undo scalar changes before reversing the vector transfer."""
from collections import Counter
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"redistribution"))
from redistribution import new_degrees, dominates


def check():
    rng = Random(746)
    stats = Counter()
    for K in (21,30,44):
        I, threshold, reset = 60000,24,10
        for _ in range(200):
            d = 2*K*I+rng.randrange(I)
            old = [(rng.randrange(200,500),rng.randrange(threshold+1)) for _ in range(90)]
            old += [(2,0),(2,0),(450,I),(450,I),(1,2*I),(0,3*I)]
            old += [(rng.randrange(470,520),rng.randrange(threshold+1,I)) for _ in range(4)]
            old += [(rng.randrange(450,550),d)]
            old.sort(reverse=True)
            selected = [next(i for i,(x,k) in enumerate(old) if k==d)]
            selected += [i for i,(x,k) in enumerate(old) if k<=threshold][:K-1]
            assert all(i in selected or k>threshold for i,(x,k) in enumerate(old[:reset]))
            small = [old[i][1] for i in selected[1:]]
            avoid = {k for i,(x,k) in enumerate(old) if i not in selected}
            new = new_degrees(rng,I,K,d+sum(small),avoid)
            dominates([d]+small,new)
            out = old[:]
            for i,k in zip(selected,new):
                out[i] = (out[i][0],k)
            exclude = {x for x,k in out[reset:] if k>threshold}
            free = [i for i in range(21) if i not in exclude]
            rng.shuffle(free)
            record = []
            for i in range(reset):
                x,k = out[i]
                assert k>threshold
                out[i] = (free[i],k)
                record.append((out[i],x))
                stats["reset donor"] += int(k==new[0])
                stats["reset unchanged vector"] += int(i not in selected)
            assert sum(x for x,k in old)-sum(x for x,k in out)>4000
            assert sum(k for x,k in out)==sum(k for x,k in old)
            # The output comes without an ordering. New vector degrees are distinct.
            back = Counter(out)
            for pair,x in record:
                assert back[pair]==1
                del back[pair]
                back[x,pair[1]] += 1
            for k,z in zip(new,[d]+small):
                matches = [(x,y) for x,y in back.elements() if y==k]
                assert len(matches)==1
                pair = matches[0]
                del back[pair]
                back[pair[0],z] += 1
            assert back==Counter(old)
            stats["restored"] += 1
    for key in sorted(stats):
        print(key,stats[key])


if __name__=="__main__":
    check()

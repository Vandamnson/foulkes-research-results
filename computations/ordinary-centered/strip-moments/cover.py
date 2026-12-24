"""Integer-scaled translated intervals with pencil-and-paper spacing margins."""
from collections import Counter
from random import Random
assert __debug__


def main():
    cnt=Counter()
    rng=Random(55291)
    U=80000
    a=20*U
    e=8 # tau times U
    for z in range(900):
        gap=rng.randrange(3*U)
        n=a+gap
        windows=[(j,j+e) for j in (rng.randrange(e,3*U-e) for _ in range(10))]
        heights=[]
        rows=[]
        for l,u in windows:
            for h in range(l,u+1):
                if rng.randrange(2):
                    heights.append(h)
                else:
                    heights.append(a-h)
                rows.append(h)
        heights.extend(range(a-e+1,a+1))
        heights.extend((1,a//2))
        blocked=[(j-30*e,u+30*e) for l,h in windows for j,u in ((l,h),(l+gap,h+gap))]
        blocked.append((gap-32*e,gap+32*e))
        assert sum(u-l for l,u in blocked)==1284*e<U
        H=U+rng.randrange(2*U//3)
        original=H
        for j,u in sorted(blocked):
            if j<=H<=u:
                H=u+1
        assert U<=H<=2*U
        assert all(abs(H-v)>30*e for v in rows)
        assert all(abs(H-min(v,n-v))>30*e for v in heights)
        cnt["window choices"]+=1
        cnt["moved by an exclusion"]+=H!=original
        cnt["new-degree sizes"]+=len(heights)+len(rows)
        cnt["shifted near-full columns"]+=sum(a-v<H<n-v for v in heights)
        # Show why just avoiding the original windows can fail.
        for v in heights:
            h=n-v
            if not U<=h<=2*U:
                continue
            if min(abs(h-x) for l,u in windows for x in (l,u))<=31*e:
                continue
            assert h==min(v,n-v)
            cnt["unshifted exclusions insufficient"]+=1
            cnt["tiny original deficit"]+=a-v<e
    for k,v in cnt.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()

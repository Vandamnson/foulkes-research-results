"""Two exact checks on the six permutations in the stabilizer."""
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial


group=tuple(permutations(range(3)))
assert group[0]==(0,1,2)
for n in range(3):
    fixed=Counter()
    for keys in combinations(range(3),n):
        fixed[sum(all(g[i]==i for i in keys) for g in group)]+=1
    assert set(fixed)=={factorial(3-n)}
    print("specified distinct helpers",n,"surviving permutations",list(fixed)[0])

# Polarize the signed orbit-polynomial identity in n distinct factors.
# Index 0 denotes the identity action in each factor.
for n in range(1,7):
    result=Counter()
    total=0
    for k in range(1,n+1):
        for sub in combinations(range(n),k):
            for assigned in permutations(range(n),k):
                word=[0]*n
                for i,g in zip(sub,assigned):
                    word[i]=g
                result[tuple(word)]+=(-1)**(k+1)*factorial(n-k)
                total+=1
    assert {w:v for w,v in result.items() if v}=={(0,)*n:factorial(n)}
    print("group size",n,"terms",total,"coefficient",result[(0,)*n])

# Product of permutations on the selected groups preserves injections.
left_actions=0
for g in group:
    action=[group.index(tuple(g[h[i]] for i in range(3))) for h in group]
    assert sorted(action)==list(range(6))
    for k in range(1,7):
        all_injective=set(permutations(range(6),k))
        assert {tuple(action[i] for i in w) for w in all_injective}==all_injective
        left_actions+=1
print("invariance checks",left_actions)

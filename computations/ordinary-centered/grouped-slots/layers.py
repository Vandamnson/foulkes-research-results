"""Exhaustively compare the graph restriction with the predicted color assignments."""
from itertools import combinations, product
from math import factorial, prod
from collections import Counter


def partitions(n, maximum):
    if not n:
        yield ()
    for d in range(min(n,maximum),0,-1):
        for p in partitions(n-d,d):
            yield (d,)+p


def layers(shape):
    offset=0
    rows=[[] for _ in range(max(shape))]
    for i,r in enumerate(shape):
        for j in range(r):
            rows[j].append(offset+j)
        offset+=r
    return rows


def edges(shape):
    colors=[i for i,r in enumerate(shape) for _ in range(r)]
    rows=layers(shape)
    within=[e for row in rows for e in combinations(row,2)]
    across=[(x,y) for u,v in zip(rows,rows[1:]) for x,y in product(u,v)
            if colors[x]!=colors[y]]
    return within,across


def words(counts,n,prefix):
    if not n:
        yield tuple(prefix)
        return
    for i in range(len(counts)):
        if counts[i]:
            prefix.append(i)
            counts[i]-=1
            yield from words(counts,n-1,prefix)
            counts[i]+=1
            prefix.pop()


def run():
    cases=checked=kept=noacross=nowithin=0
    for n in range(2,10):
        for shape in partitions(n,n):
            within,across=edges(shape)
            if len(shape)==n:
                # In this case all colors are distinct.
                continue
            colors=[i for i,r in enumerate(shape) for _ in range(r)]
            good=0
            for word in words(list(shape),n,[]):
                checked+=1
                x=all(word[i]!=word[j] for i,j in within)
                y=all(word[i]!=word[j] for i,j in across)
                noacross+=x and not y
                nowithin+=y and not x
                if x and y:
                    assert len(set(zip(colors,word)))==len(shape)
                    assert all(shape[i]==shape[j] for i,j in zip(colors,word))
                    good+=1
            assert good==prod(factorial(t) for t in Counter(shape).values())
            cases+=1
            kept+=good
    print("Profiles, color words, survivors",cases,checked,kept)
    print("Spurious survivors omitting adjacent edges or layer cliques",noacross,nowithin)
    assert min(noacross,nowithin)>0


if __name__=="__main__":
    run()

"""Check the complementary chains and the top letter encoding in Section 3."""
from itertools import combinations_with_replacement, product
from random import Random


def shapes(height, width):
    return [tuple(reversed(v)) for v in combinations_with_replacement(range(height+1),width)]


def chains(a,b,r):
    if not r:
        if a==b:
            yield (a,)
        return
    options=[range(max(i,j-r+1),min(i+1,j)+1) for i,j in zip(a,b)]
    for v in product(*options):
        if all(i>=j for i,j in zip(v,v[1:])):
            for rest in chains(v,b,r-1):
                yield (a,)+rest


def check():
    counts=tests=extra=0
    for r in range(1,5):
        for sig in shapes(2,3):
            for th in shapes(2+r,3):
                start=list(chains(sig,th,r))
                if not start:
                    continue
                for tail in [(0,0),(r-1,r//2)]:
                    nu=tuple(i+r for i in sig)+tail
                    end=set(chains(th+(0,0),nu,r))
                    image=set()
                    for chain in start:
                        out=tuple(tuple(i+j for j in chain[r-i])+
                                  tuple(min(i,k) for k in tail) for i in range(r+1))
                        assert out in end
                        image.add(out)
                    assert len(image)==len(start)
                    counts+=len(start)
                    tests+=1
                    extra+=len(image)<len(end)
    print("Skew comparisons, chains mapped, strict gains:",tests,counts,extra)
    assert list(chains((1,0),(1,1),1))
    assert not list(chains((1,1),(2,0),1))
    print("Failure when theta exceeds the available width:",1)


def encoding():
    rng=Random(125)
    trials=0
    for r in range(1,6):
        D=23*r
        A=D**(r-1)
        for _ in range(2000):
            k,i=rng.randrange(32),rng.randrange(1000)
            u=tuple(rng.randrange(1000) for j in range(r-1))
            code=k*D+i%D
            e=sum((x%D)*D**j for j,x in enumerate(u))
            key=(1+i//D,A*code+e)+tuple(x//D for x in u)
            b,c=divmod(key[1],A)
            recover=(D*(key[0]-1)+b%D,b//D,
                     tuple(x*D+(c//D**j)%D for j,x in enumerate(key[2:])))
            assert recover==(i,k,u)
            trials+=1
    print("Recovered residue labels:",trials)


if __name__=="__main__":
    check()
    encoding()

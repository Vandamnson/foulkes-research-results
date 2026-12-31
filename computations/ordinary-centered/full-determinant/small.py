"""Check the first-row theorem in original labels at all three gaps for a<=5."""
from collections import Counter
from characters import multiples, partitions


def main():
    total = Counter()
    for a in range(1,6):
        targets = multiples({():1},a+3,a,a)
        for g in range(1,4):
            b = a+g
            source = multiples({():1},a,b,a)[-1]
            stats = Counter()
            for lam in partitions(a*b,a,a+3):
                s,t = source.get(lam,0),targets[b].get(lam,0)
                assert s<=t,(a,b,lam,s,t)
                stats['eligible'] += 1
                stats['positive source'] += int(s>0)
                stats['strict'] += int(s<t)
            total.update(stats)
            print('a',a,'gap',g,dict(sorted(stats.items())))
    assert total['eligible']==76 and total['positive source']==21
    print('total',dict(sorted(total.items())))


if __name__=='__main__':
    main()

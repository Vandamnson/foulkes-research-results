"""Enumerate Laplace choices for the active factors in the singleton proof.

Track supports and all possible first-row assignments in the remaining old
brackets. This deliberately ignores signs, testing the termwise exclusion.
"""
from collections import Counter
from itertools import combinations,product
from functools import lru_cache


def marks(word,w):
    # Work in output rank. The sign at the desired receiver is checked
    # with the indicated order, by explicitly keeping the chosen index.
    def rec(j,used,old,s):
        if j==len(word):
            yield used,old,s
            return
        e=word[j]
        choices=(w,) if w in e else e
        for t in choices:
            if t==w or t not in used:
                k=e.index(t)
                yield from rec(j+1,used if t==w else used|{t},
                               old+(e[:k]+e[k+1:],),s*(-1)**k)
    yield from rec(0,frozenset(),(),1)


@lru_cache(None)
def has_choice(word):
    if not word:
        return True
    # Hall test by subset enumeration on these short words.
    for m in range(1,len(word)+1):
        for terms in combinations(word,m):
            if len(set().union(*terms))<m:
                return False
    return True


def test(r,extra):
    # 0=u, 1=i, 2=j, 3=c, 4=l. The remaining labels form an even list.
    q=r+1+extra
    v=tuple(range(5,5+q))
    A=[tuple(v[(j+s)%q] for s in range(r-1)) for j in range(4)]
    head=tuple(x+a for x,a in zip(((0,1),(0,2),(0,3),(3,4)),A))
    if q==r+1:
        rest=(v,)*q
    else:
        rest=tuple(tuple(v[(i+s)%q] for s in range(r+1)) for i in range(q))
    word=head+rest
    k=len(word)
    assert k==len(v)+4 and k%2==0
    counts=Counter()
    expected=tuple(x[1:] for x in head)
    for w in range(-1,k+1): # -1 is a receiver outside the group
        for chosen,old,sign in marks(word,w):
            support=set().union(*old)
            assert len(support)<=k
            if len(support)<k:
                counts['small']+=1
            elif w!=0:
                counts['no SDR']+=1
                assert not has_choice(tuple(sorted(old)))
            else:
                assert chosen==set(v)|{3}
                assert old[:4]==expected
                # x is the first entry of each bracket of the active part.
                assert [e[0] for e in head]==[0,0,0,3]
                assert sign in (-1,1)
                counts['wanted']+=1
    assert counts['wanted'] and counts['small'] and counts['no SDR']
    print('r',r,'k',k,'choices',sum(counts.values()),
          'support drop',counts['small'],'no representatives',counts['no SDR'],
          'wanted',counts['wanted'])


def abstract_cases():
    # Directly test the four factors for every way the labels A_i can
    # meet the receiver. Assume i,j,l stay as old singleton columns.
    n=0
    for hit in product((0,1),repeat=4):
        for picks in product(*[('receiver',) if b else ('u','outside')
                                   for b in hit[:3]],
                             ('receiver',) if hit[3] else ('c','outside')):
            # Include also the possibility of marking c in factor 3.
            for alt in (False,True):
                x=list(picks)
                if alt:
                    if hit[2] or x[2]!='outside':
                        continue
                    x[2]='c'
                if x.count('c')>1 or x.count('u')>1:
                    continue
                rows=[{'u','i'},{'u','j'},{'u','c'},{'c','l'}]
                for row,e in zip(rows,x):
                    row.discard(e)
                n+=1
                # The five labels can use only these four brackets for y.
                assert set().union(*rows)=={'i','j','l','c','u'}
                assert len(rows)<len(set().union(*rows))
    print('local configurations with required five y labels',n)


if __name__=='__main__':
    abstract_cases()
    for args in ((2,1),(3,0),(3,2),(4,1),(5,0)):
        test(*args)

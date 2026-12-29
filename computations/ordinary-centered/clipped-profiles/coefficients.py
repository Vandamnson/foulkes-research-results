"""Polarized determinant tests with a special column and marked columns."""
from itertools import combinations, permutations, product


def sign(row):
    inversions = sum(row[i]>row[j] for i,j in combinations(range(len(row)),2))
    return (-1)**inversions


def localized_product(r,t,extra,exceptions):
    # t brackets have the special column in direction 0. The last extra
    # brackets do not. There are k-1 distinct marks, one in each bracket
    # except for the first. A mark may appear a second time in its neighbor.
    k = t+extra
    rows = [[0 if b<t else None]+[None]*(r-1) for b in range(k)]
    occurrences = [[] for _ in range(k)]
    for b in range(1,k):
        occurrences[b].append((b,1 if b<t else 0))
        if b<t and r>=3:
            occurrences[b].append(((b+1)%t,2))
    for b in range(k):
        for i in range(r):
            if rows[b][i] is None:
                rows[b][i]=i
    # Marked symmetric inputs have one forced 0 letter off the exceptions.
    # At an exception use the basis letters matching those positions.
    alternatives = []
    for b,positions in enumerate(occurrences):
        if not positions:
            continue
        letters = [i for _,i in positions]
        if b not in exceptions:
            letters[0]=0
        alternatives.append([(positions,order) for order in permutations(letters)])
    total = 0
    terms = 0
    for lifts in product(*alternatives):
        for pos,letters in lifts:
            for (b,i),value in zip(pos,letters):
                rows[b][i]=value
        terms+=1
        if all(len(set(row))==r for row in rows):
            value = 1
            for row in rows:
                value*=sign(row)
            total+=value
    return total,terms


def check():
    zero_tests = sharp = terms = 0
    for r,t,extra in product(range(2,6),range(2,8),range(3)):
        k=t+extra
        for q in range(t-1):
            for bad in combinations(range(1,k),q):
                value,num=localized_product(r,t,extra,bad)
                terms+=num
                assert value==0
                zero_tests+=1
        # One more exception can evade the repeated-letter obstruction.
        value,num=localized_product(r,t,extra,range(1,t))
        assert value>0
        sharp+=1
        terms+=num
    print('vanishing tests',zero_tests)
    print('nonzero tests with t-1 exceptions',sharp)
    print('individual polarized terms',terms)


if __name__=='__main__':
    check()

"""Exact checks for the repeated-maximum and other profile bounds."""
from collections import Counter
from functools import cache
from coefficients import partitions, ordinary
from restriction import rank


@cache
def factor(j,m,odd):
    # Binary symmetric/exterior power, computed without Gaussian division.
    table = [Counter() for i in range(m+1)]
    table[0][0] = 1
    for k in range(j+2):
        for i in (range(m,0,-1) if odd else range(1,m+1)):
            for w,v in table[i-1].items():
                table[i][w+k] += v
    return table[-1]


def J(profile,b,c):
    rows = Counter(profile)
    rows[0] = b-len(profile)
    D = Counter({0:1})
    for j,m in rows.items():
        A = Counter()
        for i,v in D.items():
            for k,z in factor(j,m,b%2).items():
                if i+k<=c:
                    A[i+k] += v*z
        D = A
    assert D[c]>=D[c-1]
    return D[c]-D[c-1]


def checks():
    stats = Counter()
    print('b c | source target | family 1 best 2 family 3')
    for b in range(5,17):
        for c in range(2,b+1):
            tail = (b,)*(b-3) + ((b-c,) if c<b else ())
            S = ordinary(b-1,b,tail)
            T = ordinary(b,b-1,tail)
            A = B = 0
            second = Counter({h:0 for h in range(2,c+1)})
            for w in partitions(c,b,c):
                e = J(w,b,c)
                u = len(w)
                if min(w)>=2 and 3+2*u<=b:
                    A += e
                for h in range(2,min(w)+1):
                    if u+2+max(2,(2*u+h-2)//(h-1))<=b:
                        second[h] += e
                if w.count(w[0])>=3:
                    B += e
                if c==b and u==b and b%2==0:
                    assert e==1
            C = max(second.values())
            assert min(S,T)>=0 and T>=max(S,A,B,C)
            stats['checked'] += 1
            stats['family 3 strictly larger'] += B>max(A,C)
            stats['positive S met by maximum'] += 0<S<=max(A,B,C)
            stats['positive S missed by maximum'] += max(A,B,C)<S
            if c==b or max(A,B,C)<S:
                print(b,c,'|',S,T,'|',A,C,B)
    print(dict(sorted(stats.items())))


def repeat():
    print('n t weight | repeated-maximum rank columns')
    for n,t,weight in [(6,1,(5,)),(7,2,(7,)),(5,1,(3,2)),(6,2,(3,3)),(7,1,(2,2))]:
        a,b = rank(n,t,n,1,weight,True)
        print(n,t,weight,'|',a,b)
        assert a==b>0


if __name__ == '__main__':
    assert __debug__
    repeat()
    checks()

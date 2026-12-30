"""Finite checks of (13) and of the exterior signs in the appendix."""
from itertools import combinations


def weak(total,n):
    if n==1:
        yield (total,)
    else:
        for t in range(total+1):
            for c in weak(total-t,n-1):
                yield (t,)+c


def rank_mod(matrix,p):
    A=[list(row) for row in matrix]
    n=len(A)
    for i in range(n):
        u=next((u for u in range(i,n) if A[u][i]),None)
        if u is None:
            return False
        A[i],A[u]=A[u],A[i]
        inv=pow(A[i][i],-1,p)
        for k in range(i+1,n):
            c=A[k][i]*inv%p
            for h in range(i,n):
                A[k][h]=(A[k][h]-c*A[i][h])%p
    return True


def interpolation():
    tests=matrices=maxsize=0
    p=1000000007
    for j in range(3,7):
        b=j+1
        for ell in range(5):
            comps=list(weak(ell,j-1))
            for r in (4,6,8,12,20):
                gram=[[pow(b,r*sum(x*y for x,y in zip(a,v)),p)
                       for v in comps] for a in comps]
                assert rank_mod(gram,p)
                matrices+=1
                maxsize=max(maxsize,len(gram))
                for a in comps:
                    non=[b**x for x in a]
                    for i in range(j):
                        c=non[:i]+[-sum(non)]+non[i:]
                        assert sum(c)==0
                        t=[x**r for x in c]
                        assert b**max(a)<abs(c[i])<b**(1+max(a))
                        for h in range(j):
                            k,l=[u for u in range(j) if u!=h][:2]
                            vanishes=any(t[v]*b**(r*ell)==t[h]*b**(r*d)
                                         for v in (k,l) for d in range(2*ell+1))
                            assert vanishes==(h!=i)
                            tests+=1
    print("Anchor tests, full-rank Gram matrices, maximum order",tests,matrices,maxsize)

def inverse_sign(word):
    return (-1)**sum(x > y for i, x in enumerate(word) for y in word[i+1:])


def disjoint_words(data, r, w):
    if w == 0:
        yield ()
        return
    for word in combinations(data, r):
        free = tuple(x for x in data if x not in word)
        for rest in disjoint_words(free, r, w-1):
            yield (word,)+rest


def complement_signs():
    tests = 0
    for q in range(5, 11):
        alphabet = tuple(range(q))
        for w in (1, 2, 3):
            for d in range(3):
                common = None
                for I in combinations(alphabet, d):
                    free = tuple(x for x in alphabet if x not in I)
                    for C in disjoint_words(free, 4, w):
                        omit = {x: i for i, word in enumerate(C) for x in word}
                        slots = []
                        # Move the leading means in Q_w into their letter blocks.
                        sign = (-1)**(w*sum(I))
                        for x in alphabet:
                            absent = None if x in I else omit.get(x, w)
                            if absent is not None:
                                sign *= (-1)**absent
                            slots.extend(i for i in range(w+1) if i != absent)
                        sign *= inverse_sign(slots)
                        expected = inverse_sign(sum(C, ())+I)
                        for word in C:
                            complement = tuple(x for x in alphabet if x not in word)
                            expected *= inverse_sign(complement+word)
                        ratio = sign*expected
                        if common is None:
                            common = ratio
                        assert common == ratio
                        tests += 1
    return tests


if __name__ == "__main__":
    interpolation()
    print("Complement signs", complement_signs())

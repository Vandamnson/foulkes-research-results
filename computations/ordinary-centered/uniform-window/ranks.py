"""Odd chart translations, alternating directions and list sizes."""
from collections import Counter
from math import comb
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank, deriv


def frame(f,q,k):
    return [[(i,)*q for i in range(f)],
            [tuple(sorted((i,)*(q-2)+((i+1)%f,)*2)) for i in range(f)]] + [
                [(i,)*q] for i in range(k-2)]


def check(f,q,k):
    forms = frame(f,q,k)
    assert rank([Counter(form) for form in forms])==k
    for derivative in (False,True):
        def act(form,i):
            if derivative:
                return deriv(form,i)
            return Counter(tuple(sorted(w+(i,))) for w in form)
        cols = []
        for i in range(k):
            for d in range(f):
                cols.append({(min(i,j),max(i,j),w):n*(1 if j>i else -1)
                             for j,form in enumerate(forms) if i!=j
                             for w,n in act(form,d).items()})
        assert rank(cols)==k*f
        assert rank([{(j,w):n for j,form in enumerate(forms)
                      for w,n in act(form,d).items()} for d in range(f)])==f
    central = [{(min(i,j),max(i,j),w):1 if j>i else -1
                for j,form in enumerate(forms) if i!=j for w in form} for i in range(k)]
    assert rank(central)==k


def lists(f,s,k):
    Q = f**4
    # Each later index repeats the same choices. Budget single, mixed pair
    # and last UZ images by an overcount, allowing both single families.
    reserved = 2*k*f+2*f+k*f
    for g in (f-2,f-5):
        for p0,p2 in ((0,0),(0,50),(100,0)):
            T = Q-k*f+g+p0-p2
            assert reserved<T<comb(f+s-1,f-1)
    assert Q>k*f
    assert Q<=comb(f+s-3,f-1) # even the ZZ type with two rows
    for m in (0,1):
        T = Q-k*f+m
        assert reserved<T<comb(f+s-1,f-1)


if __name__ == "__main__":
    n = 0
    for f in (6,7,10,15,22,31):
        for k in (2,3,5):
            for q in (f-2,f+1):
                check(f,q,k)
                n += 1
    print("frames with full derivative, multiplication and central ranks",n)
    for f in range(16,161):
        for s in range(f-4,f+6):
            for k in range(2,13):
                lists(f,s,k)
    print("exterior list budgets checked",145*10*11)

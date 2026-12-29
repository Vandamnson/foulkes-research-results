"""Finite tests for the last equality on zero slots and interlacing."""
from itertools import combinations,product

def verify_sets():
    n=0
    for D in range(1,12):
        for z in range(1,8):
            Z=set(range(D+1+z))
            assert len(Z)==D+1+z
            for i,j in combinations(sorted(Z),2):
                common=set(sorted(Z-{i,j})[:D])
                assert len(common)==D
                for v in (i,j):
                    donors=common|{v}
                    assert len(Z-donors)==z
                    assert len(donors)==D+1
                    assert D+2>len(donors)
                n+=1
    return n

def check_interlace(lam,l,b):
    # Restrict a length-a highest weight by l slots.
    a=len(lam)
    left=lam[:a-l]
    right=lam[l:]
    if not all(x>=b>=y for x,y in zip(left,right)):
        return False
    assert all(x==b for x in lam[l:a-l])
    assert a-lam.count(b)<=2*l
    return True

def parts(k,n,top):
    if n==0:
        if not k:
            yield ()
        return
    for d in range(min(top,k),(k+n-1)//n-1,-1):
        for rest in parts(k-d,n-1,d):
            yield (d,)+rest

n=0
for a in range(3,9):
    b=a+1
    for lam in parts(a*b,a,a*b):
        for l in range(1,(a+1)//2):
            n+=check_interlace(lam,l,b)
print('Pairs of last slots checked',verify_sets())
print('Restrictions to a constant type passing interlacing',n)
print('The bound of twice the omitted slot count passed.')

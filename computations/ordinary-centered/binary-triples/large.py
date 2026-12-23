"""Compare bounds in larger multiplicity spaces against capped extraction."""
from bounds import base, sys, increments, lower
sys.path.insert(0,str(base/"binary-incidence"))
from two_sites import actual
assert __debug__


def main():
    n = 0
    L,q,h = 17,7,4
    print("L a b v B S T difference minimum independent")
    for v in (1,2,3):
        nu = (q,)*v+(q-3,)*(L-2-v)
        inc = increments(L,L+5,v,h,nu)
        for a,b in ((20,21),(20,22),(21,22)):
            for B in (9,22,23):
                assert 2*B<=L*(L-2*q)
                low,independent,_ = lower(a,b,L,v,h-v,B,inc,True)
                S,T = (actual(n0,c,(B,)+nu)[-1] for n0,c in ((a,b),(b,a)))
                assert 0<=low<=T-S and low<=independent
                print(L,a,b,v,B,S,T,T-S,low,independent,flush=True)
                n += 1
    print("ordinary comparisons",n)


if __name__=="__main__":
    main()

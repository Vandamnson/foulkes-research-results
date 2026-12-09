"""Check the two telescoping formulas, the endpoint and adjacent signs."""
from check_three_height_one import G, plus, neg, mul, bracket, genuine

def test(limit=65):
    steps = adj = endpoints = 0
    for M in range(3, limit+1, 2):
        s = M//2
        diff = lambda r,k: plus(G(M,r+k), neg(G(M,r)))
        for r in range(s):
            H = diff(r,1)
            assert mul(bracket(s+1),H) == mul(bracket(s-r),G(M+1,r+1))
            if r:
                assert genuine(mul(bracket(2),H))
                adj += 1
            else:
                for b in range(1,s+2):
                    assert genuine(mul(bracket(2*b),H)) == (4*b >= M+1)
                    endpoints += 1
        for u in range(1,s+1):
            d = M-2*u
            for z in range(1,u+1):
                L = u-z
                R = L+min(2*z,d)
                total = {}
                for r in range(L,R-1,2):
                    total = plus(total,diff(r,2))
                if d<2*z:
                    total = plus(total,diff(R-1,1))
                assert total == diff(L,2*z)
                steps += 1
    print('Odd M through',limit)
    print('Telescoping identities',steps)
    print('Adjacent signs at r >= 1',adj)
    print('Endpoint bracket tests',endpoints)

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    test()

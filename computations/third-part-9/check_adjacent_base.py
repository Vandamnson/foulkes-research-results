"""Finite initial odd ranks and small exterior indices for the H induction."""
from operator import add
from math import comb

def run():
    rows = [[1]]
    pairs = labels = zeros = 0
    for M in range(1,350):
        if M<=174:
            rows.append([1])
        for r in range(min(174,M-1),0,-1):
            a,b = rows[r],rows[r-1]
            j = M-r
            rows[r] = a[:j]+list(map(add,a[j:],b))+b[len(a)-j:]
        if M%2==0:
            continue
        for r in range(2,M//2+1):
            a,b = rows[r],rows[r-1]
            D = r*(M-r)//2
            w = (M+1)//2-r
            assert len(a)==2*D+1 and sum(a)==comb(M,r)
            assert len(b)==2*(D-w)+1 and sum(b)==comb(M,r-1)
            p = [0,0]+a[:D+1]
            q = [0]*(w+2)+b[:D-w+1]
            for u in range(2,D+3):
                gap=p[u]-p[u-2]-q[u]+q[u-2]
                assert gap>=0,(M,r,D+3-u)
                zeros += int(gap==0)
            pairs += 1
            labels += D+1
    assert pairs==174*173//2
    print('Odd dimensions through 349:',pairs,'pairs,',labels,'labels,',zeros,'zeros')

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    run()

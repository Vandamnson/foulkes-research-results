"""Exact tests of the scales, convex cost, perturbation and donor counts."""
from itertools import product


def cost(t, cap):
    return t*t - max(0,t-cap)**2


def main():
    nsplit = nscale = nmarks = 0
    for cap in range(4, 57):
        for t in range(6, 4*cap+1):
            assert cost(t, cap) >= min(cap, t)*t
            assert 0 < cost(t+1, cap) - cost(t, cap) <= 2*cap
            assert cost(t, cap) >= cost(3, cap)+cost(t-3, cap)
            nsplit += 1

    for C in range(1, 10):
        levels = [C+20]
        for _ in range(C+1):
            levels.append(100*(levels[-1]+C+20)**2)
        D = levels[-1]
        denominator = 10**6*D**2
        for L,J in zip(levels,levels[1:]):
            assert (2*L+1)*(19+C+L)+(C+3)**2 < 2*J-1
            assert (2*L+1)*(C+L)+(C+3)**2 <= denominator//10000
            assert 2*L+1 <= denominator//10000
            assert 2*D*100 < denominator
            for d in (J+1,J+2,2*J,D,D+1,100*denominator+1):
                if d <= J:
                    continue
                for X in (0,1,10,19,20,100,5*d):
                    loss = cost(d,D) - ((2*L+1)*(X+C+d)+(C+3)**2)
                    assert 2*(loss+(2*L+1)*X) >= J*d
                    if X < 20:
                        assert 3*loss >= J*d
                        if d > 100*denominator:
                            assert loss > denominator
                    else:
                        assert (40*X-400)*denominator + 100*loss > 0
                    nscale += 1

    for B,p in product((12,21,40),range(6)):
        for tau in range(-2*B,31):
            for s in range(tau,50):
                if tau >= -B+2:
                    zeros = max(0,-s-1)
                    j = max(0,-tau-1)-zeros
                    q = max(2,tau+3)
                    h = p+3
                    row = 'A'
                elif s>=0:
                    if p == 0 and s <= 1:
                        continue
                    h,q,j,zeros,row = p+3,0,-tau-3,0,'B'
                elif p == 0:
                    continue
                elif s>=-2:
                    h,q,j,zeros,row = p+2,0,s-tau-1,-s-1,'C'
                else:
                    h,q,j,zeros,row = p+2,0,s-tau,-s-2,'D'
                l = s-tau-j
                assert h >= 3 and min(q,j,l,zeros) >= 0
                assert tau-p-q+j+zeros == -h
                # Strict steps by block, followed by the indicated equality if any.
                base = 300
                z = base-1-s-zeros
                assert z+l+q == base+h-1-p
                assert min(z,l,q) >= 0
                if row in 'AC':
                    assert z <= base and z+l <= base+1 and z+l+q <= base+2
                if row=='B':
                    assert z<=base and z+l==base+2 and q==0 and j>=1
                    assert s-tau>=B-1
                if row=='D':
                    assert zeros>=1 and z==base+1 and l==q==0
                nmarks += 1
    print('convex cost and splitting tests',nsplit)
    print('scale and perturbation tests',nscale)
    print('mark tables and final transfer tests',nmarks)


if __name__ == '__main__':
    main()

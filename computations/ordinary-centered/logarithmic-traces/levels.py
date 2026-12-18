"""Exact level recurrences and upper orthant inequalities on pairs of weights."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'balanced-flags'))
from check import branch, dim, info, pts

assert __debug__


def main():
    labels = nonintegral = adjacent = visited = thresholds = 0
    for r in range(3,8):
        for m in range(1, min(16,r*r)+1):
            for rho in pts(m,m,r):
                mean,_,_,x = info(rho)
                if not x:
                    continue
                D = dim(rho)
                one, flux, two = Counter(), Counter(), Counter()
                for mu in branch(rho):
                    s = m-sum(mu)
                    t = s-mean
                    c = (r*r-1)*x-r*(r-2)*info(mu)[3]-Q(r,r-1)*t*t
                    one[s] += dim(mu)
                    flux[s] += c*dim(mu)
                    for nu in branch(mu):
                        two[s,sum(mu)-sum(nu)] += dim(nu)
                        visited += 1
                assert sum(one.values()) == D == sum(two.values())
                assert all(two[i,h] == two[h,i] for i,h in two)
                for s in range(rho[-1]-1, rho[0]+1):
                    t = s-mean
                    assert flux[s+1]+r*(t+1)*one[s+1] == flux[s]-r*t*one[s]
                    adjacent += 1
                tail = Counter()
                joint = Counter()
                for i in range(rho[0],rho[-1]-1,-1):
                    tail[i] = tail[i+1]+one[i]
                    for h in range(rho[0],rho[-1]-1,-1):
                        joint[i,h] = two[i,h]+joint[i+1,h]+joint[i,h+1]-joint[i+1,h+1]
                for i in range(rho[-1]+1, rho[0]+1):
                    for h in range(rho[-1]+1, rho[0]+1):
                        assert joint[i,h]*D <= tail[i]*tail[h]
                        thresholds += 1
                labels += 1
                nonintegral += int(mean.denominator > 1)
    print('Level laws:',labels,'labels,',nonintegral,'nonintegral means,',adjacent,'recurrences')
    print('Two-coordinate upper tails:',visited,'paths,',thresholds,'threshold pairs')


if __name__ == '__main__':
    main()


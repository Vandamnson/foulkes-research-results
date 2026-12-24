"""Use compressed rows for the two examples. Test sizes and older hypotheses only."""
from collections import Counter
from math import isqrt,log
assert __debug__


def main():
    cnt=Counter()
    print("power   r    positive area / a   negative area / a   width-one choices / a")
    for power in (8,12,16,24,32,48,64,96):
        a=10**power
        g=isqrt(a)
        b=a+g
        B=int(a*a/log(a))
        M=isqrt(int(a*log(log(a))))
        for r in (1,g):
            short=0 if r==1 else g
            v=((B,1),(a,1),(r+M,M),(r,a-3-M-short),(1,short))
            first=a*b-sum(x*h for x,h in v)
            rows=[(first,1)]+[(x,h) for x,h in v if h]
            assert sum(h for x,h in rows)==a
            assert sum(x*h for x,h in rows)==a*b
            assert min(h for x,h in rows)>0
            assert all(x>z for (x,h),(z,j) in zip(rows,rows[1:]))
            assert r+M<a**.75 and 3+M<a**.75 and short<a**.75
            cnt["valid diagrams"]+=1
            # For this finite check use 3 unrestricted rows and columns.
            assert (sum(h for x,h in rows if x>=4)<=a**.75)==(r==1)
            cnt["moving rectangle needed at this cutoff"]+=r>1
            positive=M*M
            negative=(r-1)*short+g*r
            assert positive==sum(max(0,x-r)*h for x,h in rows[3:])
            assert negative==sum(max(0,r-x)*h for x,h in rows)+g*r
            # For j<=r use one new axis for each of M rows and i=0,...,M-1.
            assert M*M*(M-1)//2<=B-r
            assert M*M>a+2*a/log(a)**60
            # For j>r the missing budget is smallest at the first odd j>r.
            j=r+1+r%2
            miss=sum(max(0,j-x)*h for x,h in rows[2:])
            assert miss>a+2*a/log(a)**60
            cnt["odd-width exclusions"]+=1
            # A lower bound uniform in the earlier starting width s.
            K=int(a**(1/10**14))
            assert min((M-K)**2,a-3-M-short)>a**.9
            cnt["interval exclusions"]+=1
            print(f"{power:4d}    {('1' if r==1 else 'sqrt'):4s}     {positive/a:10.6f}          {negative/a:10.6f}        {M*M/a:10.6f}")
    for k,v in cnt.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()

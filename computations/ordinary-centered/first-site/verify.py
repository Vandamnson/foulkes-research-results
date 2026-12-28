"""Verify finite sweep counts and samples. --full reproduces the large runs."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import check_output,run
import os
import sys
from profiles import tasks,orders
assert __debug__

def count(N0,N1):
    # Count the families directly, including the ones below the shift cutoff.
    total=[0,0,0]
    skipped=tests=orders_count=0
    for N in range(N0,N1+1):
        for D in range(3,N-2,2):
            r=N-D
            limits=[D-1,(D-3)//2,(D-1)//2]
            for mode,cnt in enumerate(limits):
                total[mode]+=cnt
                if N<95 or D<20:
                    skipped+=cnt
                    continue
                lo=max(0 if mode==0 else 1,20-r)
                hi=min(D-2,N-20) if mode==0 else cnt
                good=max(0,hi-lo+1)
                skipped+=cnt-good
                tests+=2*good-int(mode==0 and lo==0 and good>0)
                for i in range(lo,hi+1):
                    # Lower term in a step or reflection, using r'=r.
                    if mode==0:break
                    j=i-1
                    if mode==1:
                        orders_count+=1+(j*(N-j)+r*(D-j-1))//2
                    if j:
                        orders_count+=1+((j-1)*(N-j+1)+r*(D-j-1))//2
    return (f"through {N1} singles {total[0]} steps {total[1]} reflections {total[2]} "
            f"narrow {skipped} shifts {tests} comparisons {orders_count} exceptions 0")

def inventory():
    # Each profile is an exact list product on its entire infinite range.
    sizes=[]
    for S in range(4,42):
        ntest=0
        for a,t in tasks(S):
            n,alpha,items=orders(a,t)
            L=a.starts()
            assert 0<n and 7*(n*L+alpha)<=8*n*(L-S)
            for sign,s,c,I,J in items:
                assert len(J)>=3 and s>=0 and (not s or s*L+c>=L-S)
                assert min(I)+L>=L-S
                if 1 not in J:
                    for i in range(len(I)+1):
                        m=s+2*i
                        if 0<m<=n:
                            assert (m*alpha-n*c)//(2*n)<=sum(sorted(I)[:i])
            if (a.mode,a.x,a.b,a.kind,t)==(1,2,3,2,"Z"):continue
            ntest+=1
        sizes.append(f"S {S} checked {ntest} of {ntest}")
    return sizes

def main():
    large=Path("finite.txt").read_text().splitlines()
    assert large[-1]==count(6,502)
    assert len(large)==51
    for j,line in enumerate(large,1):
        assert line.startswith("through "+str(min(10*j,502))+" ") and line.endswith(" exceptions 0")
    print(large[-1],flush=True)
    small=Path("bounded.txt").read_text().splitlines()
    assert small[0]=="exception 8 5 0 0 -1 check 1 position 1"
    assert small[-1].endswith(" exceptions 1")
    print(small[-1],flush=True)
    lines=inventory()
    assert Path("bounds.txt").read_text().splitlines()==lines
    print("inequalities with one unbounded part",sum(int(l.split()[3]) for l in lines),flush=True)
    full='--full' in sys.argv
    with TemporaryDirectory() as d:
        for base in ("bounded","finite"):
            exe=os.path.join(d,base)
            run([os.environ.get("CXX","c++"),"-O3","-std=c++17",base+".cpp","-o",exe],check=True)
            if base=="bounded":
                assert check_output([exe],text=True).splitlines()==small
                print("small finite range reproduced",flush=True)
            else:
                result=check_output([exe,"95","111"],text=True).splitlines()
                assert result[-1]==count(95,111)
                print("large finite sweep sample",result[-1],flush=True)
                if full:assert check_output([exe],text=True).splitlines()==large
    if full:
        assert check_output([sys.executable,"-B","bounds.py"],text=True).splitlines()==lines
    samples=check_output([sys.executable,"-B","bounds.py","--quick"],text=True).splitlines()
    assert not any("failed" in line for line in samples)
    print("partial fraction samples",sum(int(l.split()[3]) for l in samples))

if __name__=='__main__':main()

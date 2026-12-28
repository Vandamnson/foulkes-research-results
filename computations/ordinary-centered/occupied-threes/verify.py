"""Independent range counts, profile checks and compiled replays."""
import os,sys
from collections import Counter
from pathlib import Path
from subprocess import check_output,run
from tempfile import TemporaryDirectory
from math import comb
import early,image
assert __debug__

def finite(N0):
    total=tests=0
    for N in range(7,N0+1):
        for t in range(3,N-3):
            if (N-3-t)%2!=1:continue
            u=N-3-t
            if N<=260 or u<=49:cap=u//2
            else:cap=min(49-t,u//2)
            for i in range(cap+1):
                j=u-i
                assert i<j and (N<=260 or N-max(t,j)<=52)
                tri=lambda a:a*(a-1)//2
                m=tri(N)-tri(t)-tri(i)-tri(j)
                m+=j-i-1+N+1-((t+i+2)+(t+j+2)+(i+1)+(j+1))
                tests+=1
                total+=1+m//2
    return f"through {N0} tests {tests} comparisons {total} failures 0"

def short(V):
    tests=total=suffix=0
    for n in range(15):
        for u in range(1,16-n):
            for r in range(max(3,n+1),n+4):
                W=2*r+u
                assert 6<W<=35
                for w in range(u+1,V+1):
                    d=(W-n-3)*n+W*w
                    tests+=1
                    total+=min(d+1,(d+W+1)//2)
                    suffix+=max(0,d+1-(d+W)//2)
    return f"through 17 short prefix {tests} comparisons {total} suffix {suffix} failures 0"

def profiles():
    expected=set()
    for i in range(50):
        for z in range(50-i):
            if z>=3:expected.add((i+z+3,i,z,False))
            if z>i and (z-i)%2 and z>=2:expected.add((i+z+3,i,z,True))
    assert set(early.profiles())==expected
    assert len(expected)==len(list(early.profiles()))
    assert Path('early.txt').read_text().splitlines()[-1]==f'total {len(expected)} failures 0'
    img={(r-3+j,u,r-j,3) for r in range(3,18) for j in range(3) for u in range(1,19-r-j)}
    assert img=={(n,u,s,h) for r in range(3,18) for n,s,h in image.rows(r) for u in range(1,16-n)}
    assert Path('image.txt').read_text().splitlines()[-1]==f'through 17 products {len(img)} failures 0'
    print('profiles',len(expected),len(img),flush=True)
    for m,i,z,larger in expected:
        V=701-m
        indices=early.lists(m,i,z,larger,V)
        assert indices==early.lists(m,i,z,larger,1000)
        I,J,F=indices
        # Compare the first-difference factors after cancellation at the first V.
        t,j=(V,z) if larger else (z,V)
        start=Counter(list(range(V+1,702))+[703,j-i])
        start.subtract(list(range(1,i+1))+list(range(1,z+1))+[t+i+3,t+j+3,i+2,j+2])
        final=Counter([a+V for a in I]+[len(F)])
        final.subtract(J)
        assert final==start
    a=sorted(expected)[::143]+[max(expected)]
    for profile in a:assert early.trial(*profile) is True
    c=sorted(img)[::32]+[max(img)]
    for case in c:assert image.anchor(*case) is True
    print('unbounded samples',len(a),len(c),flush=True)

def main():
    full='--full' in sys.argv
    assert 2**511>max(3**260,comb(700,49)*2**49)*32*700**8
    assert 2**255>4*comb(384,35)*2**35
    with TemporaryDirectory() as d:
        for name,small,limit,count in (('early',70,700,finite),('image',41,349,short)):
            ref=Path(name+'-small.txt').read_text()
            assert count(limit)==ref.splitlines()[-1]
            print(ref.splitlines()[-1],flush=True)
            exe=os.path.join(d,name)
            run([os.environ.get('CXX','c++'),'-std=c++17','-O3',name+'.cpp','-o',exe],check=True)
            output=check_output([exe,str(small)],text=True).splitlines()[-1]
            assert count(small)==output,(output,count(small))
            print('sample',output,flush=True)
            if full:assert check_output([exe],text=True)==ref
    profiles()
    if full:
        for name in ('early','image'):
            assert check_output([sys.executable,'-B',name+'.py'],text=True)==Path(name+'.txt').read_text()

if __name__=='__main__':main()

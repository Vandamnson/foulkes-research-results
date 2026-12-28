"""Inventory of the finite ranges and the infinite profiles, with sample replays."""
from collections import Counter
from math import comb
import os,sys
from subprocess import check_output,run
from tempfile import TemporaryDirectory
from pathlib import Path
from endpoints import cases,parameters,anchor,large_n
from rays import profiles,products,lists,certify
assert __debug__

def initial():
    # Through 2521 covers a complete period past the last numerator term.
    f=[1]+[0]*2521
    for i in range(2,8):
        for k in range(i,len(f)):f[k]+=f[k-i]
    H=[v-(f[k-1] if k else 0)+(k==1) for k,v in enumerate(f)]
    for i in range(4):
        for k in range(len(H)-1,419,-1):H[k]-=H[k-420]
    assert min(H)>=0
    print("base for the one-prefix differences",len(H))

def inventory(start,stop):
    # Count triples by their maximum and the number with i=j.
    R=C=T=0
    for B in range(start,stop-1):
        for S in range(16,min(2*B//3,49 if B+2>=260 else B)+1):
            L=B-S
            pairs=min(L,S-1)-max(1,S-L)+1
            triples=3*pairs-3*int(S>L)+int(S==2*L)
            equal=int(S%2==0)+int(L<S<2*L)
            one=(1+int(S-1<L)) if S-1<=L else 0
            assert triples>=equal and (triples-equal)%2==0
            for h in range(2,5):
                if B+h>stop or (B+h>=260 and S>=50):continue
                a=(triples-equal)//2
                b=(triples+equal)//2-one if h>=3 else 0
                R+=a
                C+=b
                T+=h*a+2*b
    return f"through {stop-2} reflections {R} moves {C} tests {T} comparisons "

def single(stop):
    a=b=0
    for N in range(2,stop+1):
        for k in range(17,min(N//2,52 if N>=260 else N)+1):
            a+=1
            b+=k*(N-k)//2-1
    return f"through {stop} tests {a} comparisons {b} failures 0"

def bounded(V):
    a=b=c=d=0
    for r in range(3,53):
        for g,t,M,beta in parameters(r):
            n=t-1;K=M-g+1
            if n>=50:continue
            for u in range(1,16):
                for s in range(K+1):
                    W=n+u+s+(g if s else g-1)
                    U=V if u+n<16 else 15-u-s
                    count=max(0,U-u)
                    if n+u<16:
                        assert r<=17 and W<=36
                        a+=count
                    else:b+=count
                    for v in range(u+1,U+1):
                        D=n*(u+s)+W*v
                        E=(M-1)*u+M*M+2*t*K-t+beta+1-(t+1)*s+(K-s if s else M-g)*v
                        assert E>0
                        c+=min(D+1,(D+E+1)//2)
                        if not s:d+=max(0,D+1-(D+E)//2)
    return f"through 52 short prefix {a} short sum {b} comparisons {c} suffix {d} failures 0"

def inventory_rays():
    data=[]
    sample=[]
    for S in range(16,52):
        cases_=list(profiles(S))
        data.append(f"S {S} tested {len(cases_)} of {len(cases_)} failures 0")
        for I,J,M in cases_:
            n=len(I)
            alpha=sum(I)+1-sum(J)
            v=701-M
            assert n>=14 and len(J)==n+1 and J[0]==1
            assert (n-3)*v+alpha>M and alpha<=n*M
            assert 7*(n*v+alpha)<=8*n*v
        if S in (16,20,25,32,41,49,51):
            sample.extend([cases_[0],cases_[len(cases_)//2],cases_[-1]])
    return data,list(dict.fromkeys(sample))

def inventory_pairs():
    cnt=Counter(map(sum,cases()))
    out=[]
    for W in range(3,37):
        out.append(f"W {W} pairs {cnt[W]} failed 0 []")
    out.append("large n products 609")
    return out

def lines(filename):
    return Path(filename).read_text().splitlines()

def main():
    full='--full' in sys.argv
    initial()
    checks={'finite':inventory(3,700),'single':single(700),'bounded':bounded(349)}
    for name,last in checks.items():
        data=lines(name+'.txt')
        assert data[-1].startswith(last) and all(row.endswith(" failures 0") for row in data)
        print(data[-1],flush=True)
    rays,sample=inventory_rays()
    assert lines("rays.txt")==rays
    print("distinct formal products by smaller sum",sum(int(line.split()[3]) for line in rays))
    assert lines("endpoints.txt")==inventory_pairs()
    print("endpoint families",len(list(cases())))
    for I,J,M in sample:
        ok=certify(I,J,M)
        if ok!=True and ok[0]==7:ok=certify(I,J,M,first=14)
        assert ok is True
    print("formal samples",len(sample))
    case_list=sorted(cases(),key=sum)
    subset=case_list[::100]+case_list[-2:]
    for case in subset:
        for tail in (False,True):assert anchor(case,tail,350) is True
    print("endpoint samples",len(subset))
    large_n()
    with TemporaryDirectory() as d:
        for name,args,last in (('finite',['3','72'],inventory(3,72)),
                               ('single',['155'],single(155)),
                               ('bounded',['29'],bounded(29))):
            exe=os.path.join(d,name)
            run([os.environ.get("CXX","c++"),"-std=c++17","-O3",name+".cpp","-o",exe],check=True)
            result=check_output([exe]+args,text=True).splitlines()
            assert result[-1].startswith(last) and result[-1].endswith(' failures 0')
            print("sample",name,result[-1],flush=True)
            if full:assert check_output([exe],text=True).splitlines()==lines(name+".txt")
    if full:
        for name in ("endpoints","rays"):
            assert check_output([sys.executable,"-B",name+".py"],text=True).splitlines()==lines(name+".txt")

if __name__=='__main__':main()

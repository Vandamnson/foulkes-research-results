"""Run the same polynomial recurrence over the thin shapes, comparing every sign."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import check_output,run
import os

def alternate():
    # Reuse the preceding implementation and specialize only its index range
    # and the sign test. Fail explicitly if the expected lines change.
    src=Path("../hook-coefficients/check.cpp").read_text()
    def replace(a,b):
        nonlocal src
        assert src.count(a)==1
        src=src.replace(a,b)
    replace("N=11;N<=bound","N=5;N<=bound")
    replace("t<=N-8","t<=N-4")
    replace("t<3 || A%2==0","A%2==0")
    replace("if (x<3) continue;","if (x>2 && t>2) break;")
    replace("if(t!=4 || x!=5 || y!=6 || D!=2*j) std::abort();",
            '''if(j<1) std::abort();''')
    replace('<<D-2*j<<std::endl;', '''<<D-2*j<<" ";
                    Number<L> delta=last-Q[j];
                    for(int k=1;k<L;++k) if(delta.word[k]) std::abort();
                    std::cout<<delta.word[0]<<std::endl;''')
    return src

def expected(t,x,y):
    if x==1:
        if t%2==0 and y in (2,4) or t==2 and y%2==0 or (t,y)==(4,6):return 0,1
    if (x,y)==(2,3):
        loss=(t+2)//6+(t%6==2)
        if loss:return 0,loss
    if t==2 and y==x+1:
        if x in (3,4):return 2,1
        if x in (5,6):return 0,x

def main():
    with TemporaryDirectory() as td:
        file=Path(td)/"thin.cpp"
        exe=file.with_suffix("")
        file.write_text(alternate())
        run([os.environ.get("CXX","c++"),"-std=c++17","-O3",str(file),"-o",str(exe)],check=True)
        lines=check_output([str(exe)],text=True).splitlines()
    found=[tuple(map(int,line.split()[1:])) for line in lines if line.startswith("loss ")]
    wanted=[]
    triples=terms=0
    for t in range(1,397):
        for x in range(1,200):
            if min(t,x)>2:continue
            for y in range(x+1,400-t-x,2):
                triples+=1
                terms+=1+(x*y+y-x-1+t*(x+y-1))//2
                bad=expected(t,x,y)
                if bad:wanted.append((t,x,y)+bad)
    assert lines[-1].startswith(f"through 400 triples {triples} coefficients {terms} ties ")
    assert sorted(found)==sorted(wanted)
    print(lines[-1])
    print("verified losses",len(found),"at weights",sorted(set(a[3] for a in found)))

if __name__=="__main__":main()

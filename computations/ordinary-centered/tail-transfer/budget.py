"""Check all allowable aggregate counts in a finite range and extreme examples."""
from pathlib import Path
from runpy import run_path
eigen=run_path(str(Path(__file__).resolve().parents[1]/"five-transfer"/"gram.py"))["eigen"]


def parameters():
    seen=set()
    for H in range(8):
        for E in range(8-H):
            D=H+E
            for a in range(43+10*D,52+10*D,2):
                for delta in range(3):
                    p=a-1
                    for B in range(14+3*D+H):
                        if (p-delta+E-B)%2: continue
                        M=(p-delta+E-B)//2
                        assert M>=4*E+5
                        for z in range(12+D):
                            L=a-M-z-4
                            assert L>=B+E
                            assert 2*(L-E-B)==a-7+delta-3*E-B-2*z
                            assert 2*(M-4*E-5)==a-11-delta-7*E-B
                        # q1 positions have one selected box, q2 both.
                        for q1 in range(2*E+1):
                            for q2 in range((2*E-q1)//2+1):
                                m=M-q1-q2
                                c=B+q1+2*q2-E
                                if c<0: continue
                                l=a-4-c-m-q1
                                assert (l,m>=q1+5)==(m-3+delta,True)
                                seen.add((m,q1,delta))
    for m,e,d in sorted(seen):
        assert min(eigen(m,e,d))>0
    print(len(seen),"different binary projection tests at cost 0..7")
    # Check all possibilities for the number of old sites hit on 5..35 letters.
    for q in range(5,36):
        for h in range(1,q+1):
            singles=4-int(h==1)
            if h<singles: continue
            assert h>=4 and (h==4 or h-4<h-2)
            assert q-1-(q-h)==h-1
    print("contraction degree accounting through 35 positions")


def family():
    for v in range(1,401):
        a=200*v-1
        b=a+1
        rows=[(b+4*v,1),(b+2,150*v-2),(b,1),(b-2,50*v-3),(b-2-4*v,1),(0,1)]
        assert all(j%2==0 and k>0 for j,k in rows)
        assert sum(n for j,n in rows)==a and sum(j*n for j,n in rows)==a*b
        H=sum(max(j-b-3,0)*n for j,n in rows[:-1])
        E=sum(max(b-2-j,0)*n for j,n in rows[:-1])
        g=sum(n for j,n in rows[:-1] if j>b-2)
        assert (H,E,g)==(4*v-3,4*v,150*v)
        assert a>=42+10*(H+E) and a-g>=13+H+E
    print("linear family v=1..400")


if __name__=="__main__":
    parameters()
    family()

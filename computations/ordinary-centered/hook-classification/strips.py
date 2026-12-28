"""Run the polynomial certificates for additional small prefixes."""
import sys
sys.path.insert(0,"../hook-coefficients")
from narrow import cert

def main():
    totals=[0,0]
    for m in range(5,30):
        for mode in (0,1):
            for x in range(1,m-1):
                B=m-x-1
                if min(x,B)>=3 or B==1:continue
                if mode and (B<=x or (B-x)%2==0 or m<=6):continue
                result=cert(mode,x,B,401-m)
                assert result is True,(m,mode,x,B,result)
                totals[mode]+=1
    print("parameter pairs for L=y and L=t",*totals)

if __name__=="__main__":main()

"""Independent exact Gaussian-character checks on finished coefficient tables."""
import argparse
import mmap
from pathlib import Path
from functools import lru_cache
from bounds import upper

@lru_cache(None)
def p(slots,weight):
    if weight<0:return 0
    if not weight:return 1
    if not slots:return 0
    return p(slots-1,weight)+p(slots,weight-slots)

def rank(shape):
    padded=list(shape)+[0]*(10-len(shape));left=sum(shape);minimum=0;rank=0
    for i in range(9,0,-1):
        part=padded[i]
        rank+=p(i+1,left-(i+1)*minimum)-p(i+1,left-(i+1)*part)
        left-=part;minimum=part
    return rank

@lru_cache(None)
def gaussian(a,b):
    if not a or not b:return (1,)
    left,right=gaussian(a-1,b),gaussian(a,b-1)
    return tuple((left[i] if i<len(left) else 0)+(right[i-a] if a<=i<len(right)+a else 0)
                 for i in range(a*b+1))

def verify(path):
    outer,inner=(int(x[1:]) for x in path.stem.split('-'))
    if not outer:return 0
    bits=upper(outer,inner).bit_length()+4
    width=next(w for w in (1,2,4,8,16) if 8*w>=bits);mask=2**(8*width)-1
    n=outer*inner;base=gaussian(outer,inner);old=gaussian(outer-1,inner)
    def at(z,i):return z[i] if 0<=i<len(z) else 0
    def depth1(i):
        return sum(at(old,i-j) for j in range(inner))-at(base,i)-at(base,i+1)
    with path.open('rb') as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as data:
        def value(shape):
            k=rank(shape)*width
            return (int.from_bytes(data[k+width:k+2*width],'little')-
                    int.from_bytes(data[k:k+width],'little'))&mask
        checked=0
        for k in range(n//2+1):
            if k and outer<2:continue
            assert value((n-k,k))==at(base,k)-at(base,k-1)
            checked+=1
        if outer>=3:
            for k in range(1,(n-1)//2+1):
                assert value((n-1-k,k,1))==depth1(k)-depth1(k-1)
                checked+=1
    return checked

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('tables',type=Path)
    folder=parser.parse_args().tables
    receipts=sorted(folder.glob('*.done'))
    if not receipts:raise SystemExit("No complete coefficient tables")
    print("Independent Gaussian-character checks passed:",sum(verify(p.with_suffix('.bin')) for p in receipts))

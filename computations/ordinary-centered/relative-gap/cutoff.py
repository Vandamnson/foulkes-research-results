"""Two-letter exact ranks for the last pair with lower cutoff two."""
from collections import Counter
from functools import cache
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"capped-growth"))
from cohomology import sites, rank, highest
from caps import interlace
assert __debug__


def rel(v,b,x,y):
    for i in (0,1):
        for row in sites(2,b,v,x-(i==0),y-(i==1)):
            out=Counter()
            for r,(j,k) in enumerate(row):
                if j+k<b:
                    new=(j+(i==0),k+(i==1))
                    out[tuple(sorted(row[:r]+row[r+1:]+(new,)))]+=1
            if out:
                yield out


@cache
def image(v,b,B,x,y):
    # Unordered representatives in the coinvariants. Each produces one row
    # for multiplication by either coordinate sum. Work over the rationals.
    if min(x,y)<0:
        return (0,0)
    p=B//2
    columns=[]
    for j in range(B+1):
        k=B-j
        for old in sites(2,p-1,v-2,x-j,y-k):
            out=Counter()
            for a in range(max(0,p-k),min(p,j)+1):
                c=p-a
                pair=((a,c),(j-a,k-c))
                out[tuple(sorted(old+pair))]+=comb(j,a)*comb(k,c)
            columns.append(out)
    if not columns:
        return (0,0)
    relations=list(rel(v,b,x,y))
    base=rank(relations)
    return len(columns),rank(relations+columns)-base


def loss(v,b,B,x,y):
    return sum(len(sites(2,b,v-2,x-B-max(0,b+1-B-k),y-k)) for k in range(y+1))


def check():
    counts=Counter()
    witness=None
    for B in (6,8,10):
        for v in range(3,6):
            for size in range(B+2*(v-2),min(18,B+(B//2-1)*(v-2))+1):
                for b in (B-1,B,B+2):
                    for y in range(0,min(3,size//2)+1):
                        x=size-y
                        a,i=image(v,b,B,x,y)
                        c,j=image(v,b,B,x+1,y-1)
                        supply,got=a-c,i-j
                        assert supply>=got>=0
                        if b<B:
                            counts["control losses at b below B"]+=got<supply
                            continue
                        err=loss(v,b,B,x,y)
                        assert supply-err<=got,(v,b,B,x,y,supply,got,err)
                        counts["tested ranks"]+=1
                        counts["positive inputs"]+=supply>0
                        counts["positive bounds with charge"]+=supply>err>0
                        counts["strict lower bounds"]+=supply-err<got
                        counts["rank losses"]+=got<supply
                        if x+y<=13:
                            assert got<=highest(2,b,v,(x,y),0)
                            counts["kernel bounds"]+=1
                        if witness is None and supply>err>0 and y:
                            witness=(v,b,B,x,y,supply,err,got)
    assert witness and counts["control losses at b below B"]
    for k in sorted(counts):
        print(k,counts[k])
    print("Example sites b B scalar vector supply charge image",witness)


if __name__=="__main__":
    check()

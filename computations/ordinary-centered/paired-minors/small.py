"""Check the small supports in Section 2 and four cubic coefficients."""
from functools import cache
from pathlib import Path
from runpy import run_path


def partitions(n,length,cap):
    if not n:
        yield (0,)*length
    elif length:
        for f in range(min(n,cap),0,-1):
            for tail in partitions(n-f,length-1,f):
                yield (f,)+tail


def supports(heights,m):
    masks = [0]*m
    pos = 0
    for j,h in enumerate(heights):
        assert 0<h<=m
        for r in range(h):
            masks[(pos+r)%m] |= 1<<j
        pos += h
    return masks


@cache
def options(mask):
    # Complementing every bit of one index preserves separation.
    x = mask^(mask&-mask)
    words = [0]
    while x:
        t = x&-x
        x -= t
        words += [v|t for v in words]
    return tuple(words)


def separated(S,v,T,w):
    return 0<((v^w)&S&T)<(S&T)


def colour(masks):
    def visit(left):
        if not left:
            return True
        index = min(range(len(left)),key=lambda x:len(left[x][1]))
        S,words = left[index]
        for v in words:
            next_rows = [(T,tuple(w for w in D if separated(S,v,T,w)))
                         for T,D in left[:index]+left[index+1:]]
            if all(D for T,D in next_rows) and visit(next_rows):
                return True
        return False
    return visit([(mask,options(mask)) for mask in masks])


if __name__=='__main__':
    total = 0
    for a in (5,7,9):
        for m in range(a,(3*a-1)//2+1):
            count = 0
            for delta in partitions(a,m+1,a-1):
                masks = supports([a-d for d in delta],m)
                assert all(x.bit_count()==a for x in masks)
                assert colour(masks)
                count += 1
            print('a m supports',a,m,count)
            total += count
    print('support instances',total)
    coeff = run_path(str(Path(__file__).resolve().parents[1]/
                         'full-determinant'/'multiplicities.py'))['coeff']
    for b in (6,8):
        values = coeff((b+2,b,b-2)),coeff((b+2,b+2,b-4))
        assert values==(2,1 if b==6 else 2)
        print('cubic',b,values)

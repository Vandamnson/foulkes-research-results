"""Exercise the splitting and mark records on synthetic degree groups.

Use integer scales with K much smaller than C and r much larger than C.
The checked objects are graded products, without assuming a highest label.
"""
from collections import Counter
from random import Random

rng = Random(670101)


def low(d,C,i,u):
    if d==0:
        assert i==u
        return (i+2 if i<=C-2 else i),u,(2 if i==1 else 0)
    F = C-3
    moved = i<F or (i==F and u==F-1)
    p = i+int(moved)
    h = 3-u if p==3 else (p-u)%2
    if not moved and ((i==F and u<=i-2) or (i==F+1 and u==i-2)):
        h += 2
    return p,u,h


def low_inverse(d,C):
    inverse = {}
    for i in range(1+d,C+1):
        for u in (range(i+1) if d else (i,)):
            target = low(d,C,i,u)
            p,z,h = target
            assert target not in inverse and z==u
            assert p-2<=i-d and p<=C and h<=3
            assert (p==3 and h==3-u) or (p>=4 and h in range(p-u,-1,-2))
            assert target not in [(4,0,4),(5,0,3),(6,0,2)]
            inverse[target] = (i,u)
    return inverse


def drop(x,key):
    assert x[key]>0
    x[key] -= 1
    if not x[key]:
        del x[key]


def sample(C,K,d,many,heavy):
    # High groups have u=-1. Include repetitions and occupied split degrees.
    src = Counter()
    for i in rng.sample(range(3*C,10*C+1), K+5 if many else K//5):
        src[i,-1,rng.randrange(4)] += 1
    src[10*C,-1,0] += 1
    src[26*C,-1,0] += 1
    src[36*C,-1,2] += K
    src[37*C,-1,3] += K//2
    for _ in range(12):
        i = rng.randint(d+1,C)
        u = rng.randint(0,i) if d else i
        m = rng.randint(0,min(i-d,8))
        src[i,u,m] += rng.randint(1,3)
    if heavy:
        for i,u in [(C,C),(C-1,C-1),(C+7,-1)]:
            src[i,u,i-d] += 1
            src[i,u,i-2] += 1
        for m in range(C//2,C//2+3):
            src[C+1,-1,m] += 1
    src[18*C,-1,0] += 500*C-sum(n for (i,u,m),n in src.items() if u<0)
    return src


def simulate(C,K,d,many,heavy,inverse):
    src = sample(C,K,d,many,heavy)
    groups = src.copy()
    high = {i for i,u,m in src if u<0}
    assert (len(high)>=K)==many
    B = sum(m*n for (i,u,m),n in src.items())
    assert 10*B<K*C
    split = []
    if not many:
        w = 10*C+1
        rejected = [0,0]
        for i,u,m in sorted(src):
            if i-d-m<=30*C:
                continue
            for _ in range(min(K-len(split),src[i,u,m])):
                count = rng.randint(1,128)
                while count:
                    w -= 1
                    if w in high:
                        rejected[0] += 1
                    elif i-w in high:
                        rejected[1] += 1
                    else:
                        count -= 1
                assert 3*C<=w<=10*C and i-w>20*C and i-w-2>=m
                assert not split or split[-1][0]-split[-1][2]<i-w
                split.append((i,m,w))
                drop(groups,(i,-1,m))
                groups[w,-1,0] += 1
                groups[i-w,-1,m] += 1
        assert max(rejected)<K and len(split)==K
    levels = sorted({i for i,u,m in groups if u<0})
    assert len(levels)>=K and (many or len(levels)<3*K)
    for j in (0,1):
        def high_total(x):
            return sum(i**j*n for (i,u,m),n in x.items() if u<0)
        assert high_total(groups)-high_total(src)==(0 if j else len(split))

    marks = {m for i,u,m in groups}
    z = next(j for j in range((C+1)//2,2*C//3+1) if not marks & {j,j+1})
    encoded = Counter()
    E = cost = 0
    q,b = Counter(),Counter()
    for (i,u,m),n in groups.items():
        kind = low(d,C,i,u) if u>=0 else (i,-1,0)
        if u>=0:
            assert inverse.setdefault(kind,(i,u))==(i,u)
        p = kind[0]
        t = m-2 if m>z+1 else m
        assert 0<=t<=p-2
        E += n*(m-t)
        assert not encoded[kind,t]
        encoded[kind,t] = n
        if u>=0:
            cost += n*(p-2)
        else:
            q[p] += n*(p-2)
            b[p] += n*t
    assert E<z and E+8<=C and E%2==0
    assert sum(t*n for (kind,t),n in encoded.items())+E==B
    U0 = sum((i-d)*n for (i,u,m),n in src.items() if u>=0)
    r = sum(n for (i,u,m),n in src.items() if u<0)
    R = U0+(2-d)*r-d+2*len(split)-cost-(E+6 if E else 0)
    assert 2*R>=r+len(split) and R>200*C
    total = sum(b.values())
    L = len(levels)
    prefix = [0]
    for i in levels:
        prefix.append(prefix[-1]+L*b[i]-total)
    assert not prefix[-1]
    shift = prefix.index(max(prefix))
    P,M = R,0
    for j,i in enumerate(levels[shift:]+levels[:shift],1):
        M += b[i]
        assert 10*M<=j*C and P>=M and q[i]>=b[i]
        P += q[i]-b[i]
    assert M==total and P>=max(marks)

    recovered = Counter()
    for (kind,t),n in encoded.items():
        i,u = inverse[kind] if kind[1]>=0 else (kind[0],-1)
        recovered[i,u,t+2 if t>=z else t] += n
    left = {w for i,m,w in split}
    right = {i-w for i,m,w in split}
    assert len(left)==len(right)==len(split)
    check = []
    for w,x in zip(sorted(left,reverse=True),sorted(right)):
        m, = [m for i,u,m in recovered if i==x]
        drop(recovered,(w,-1,0))
        drop(recovered,(x,-1,m))
        recovered[w+x,-1,m] += 1
        check.append((w+x,m,w))
    assert recovered==src and check==split
    return E//2,len(split),int(shift>0),int(z>(C+1)//2)


if __name__=='__main__':
    # Rescale K relative to C for affordable tests including large marks.
    C = 3000
    for d in (0,1):
        inv = low_inverse(d,480)
        print('gap',2-d,'low pairs through C=480',len(inv))
        totals = [0,0,0,0]
        for k in range(240):
            K = rng.randint(90,120)
            # Recover just the low types present at this larger scale.
            data = simulate(C,K,d,k%2==0,k%4<2,{})
            totals = [x+y for x,y in zip(totals,data)]
        print('gap',2-d,'profiles',240,'transferred',totals[0],
              'splits',totals[1],'rotations',totals[2],'later gaps',totals[3])

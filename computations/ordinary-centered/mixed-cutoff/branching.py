"""Finite tests for the allocations and last branching in Sections 7-8."""
from itertools import product


def choice(g,f,C,i,u):
    if g==2:
        return (i+2 if i<=C-2 else i),u,(2 if i==1 else 0)
    F = f+7
    shifted = (i<F or (i==F and u==F-1))
    p = i+int(shifted)
    h = (3-u if p==3 else (p-u)%2)
    if (not shifted and ((p==F and u<=F-2) or (p==F+1 and u==F-1))):
        h += 2
    return p,u,h


def allocations():
    used = set()
    cases = assign = marked = 0
    unused = {(4,0,4),(5,0,3),(6,0,2)}
    for f in range(1,51):
        for C in sorted({f+11,f+12,f+13,63+f}):
            for g in (1,2):
                cases += 1
                d = 2-g
                used.clear()
                for i in range(d+1,C+1):
                    for u in (range(i+1) if d else (i,)):
                        label = choice(g,f,C,i,u)
                        p,z,h = label
                        assert 3<=p<=C and z==u
                        if p==3:
                            assert h==3-u
                        else:
                            assert h in range(p-u,-1,-2)
                        assert label not in unused and label not in used
                        assert h<=3 and min(f,i-d)<=p-2<=i-d
                        used.add(label)
                        assign += 1
                        marked += min(f,i-d)+1
    print('allocation cases',cases,'summands',assign,'including all m',marked)


def fillers():
    tests = 0
    for w,R in product(range(-3,4),range(32,251)):
        if (w-R)%2:
            continue
        corrections = {0:(),1:(-3,2),2:(-2,),3:(-3,)}[abs(w)]
        if w<0:
            corrections = tuple(-z for z in corrections)
        assert sum(corrections)+w==0
        v3,v2 = [sum(abs(z)==k for z in corrections) for k in (3,2)]
        counts = set()
        for b in range(4):
            rem = R-3*v3-4*v2-6*b
            if rem>=0 and rem%4==0:
                a = rem//4
                labels = (2*a,2*b+v3,v2)
                assert 2*labels[0]+3*labels[1]+4*labels[2]==R
                counts.add(labels)
        assert len(counts)>=2
        tests += 1
    print('weight and cost tests',tests)


def partitions(size,n,cap):
    if n==0:
        if not size:
            yield ()
        return
    for u in range(min(size,cap),-1,-1):
        for rest in partitions(size-u,n-1,u):
            yield (u,)+rest


def last_branch():
    """Coefficient h_R s_alpha via Weyl numerator vs branching of s_alpha."""
    from itertools import permutations
    tests = nz = beyond = failures = 0
    for n in (2,3,4,5):
        signed = []
        for p in permutations(range(n)):
            sign = (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
            signed.append((p,sign))
        for v in range(n,16):
            for delta in partitions(v,n,12):
                if not delta[-1]:
                    continue
                for R in range(v+1):
                    for alpha in partitions(v-R,n,v-R):
                        # A term survives iff every residual exponent is
                        # nonnegative, then h_R has coefficient one.
                        left = sum(sgn for p,sgn in signed
                                   if all(delta[i]-i>=alpha[j]-j for i,j in enumerate(p)))
                        right = int(all(alpha[i]>=delta[i+1]>=alpha[i+1]
                                        for i in range(n-1)))
                        if R<delta[1]:
                            failures += left!=right
                        else:
                            assert left==right
                            tests += 1
                            nz += left
                            beyond += left and sum(delta[1:])>R
    print('last branching tests',tests,'nonzero',nz,'nonzero with larger tail',beyond)
    print('disagreements below the required first part',failures)
    assert failures and beyond


if __name__=='__main__':
    allocations()
    fillers()
    last_branch()

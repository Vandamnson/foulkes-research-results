"""Direct test of the marked transfer and full highest-space ranks."""
from random import Random
from math import prod

def parts(n, lo=2):
    if not n:
        yield ()
    for x in range(lo, n+1):
        for mu in parts(n-x, x):
            yield (x,) + mu


def multiply(A, B):
    # The variables s_i square to zero, sets of labels are bit masks.
    C = {}
    for i, x in A.items():
        for j, y in B.items():
            if not i & j:
                C[i | j] = C.get(i | j, 0) + x*y
    return {k:v for k,v in C.items() if v}


def add(A, B):
    for j, y in B.items():
        A[j] = A.get(j, 0) + y


def determinant(A):
    if len(A) == 1:
        return A[0][0]
    return sum((-1)**i*x*determinant([z[:i]+z[i+1:] for z in A[1:]])
               for i,x in enumerate(A[0]))


def det(z,w):
    return z[0]*w[1]-z[1]*w[0]


def evaluate(z,x,L,shapes,planar=False):
    b=len(x)
    ans=[0]*len(shapes)
    def form(u):
        return u[0]*L[0]+u[1]*L[1]
    for r in range(b):
        J=[i for i in range(b) if i!=r]
        mask=sum(1<<i for i in J)
        args=[]
        if not planar:
            mark={0:form(z[r])}
            mark.update({1<<j:-form(z[j]) for j in J})
            for i in J:
                v={0:det(z[r],z[i])}
                v.update({1<<j:det(z[i],z[j]) for j in J})
                args.append(multiply({0:x[i],1<<i:x[r]},v))
        else:
            w=[(x[i]*z[i][0],x[i]*z[i][1]) for i in range(b)]
            mark={0:sum(form(w[i]) for i in J)}
            mark.update({1<<j:form(w[j]) for j in J})
            for i in J:
                v={0:sum(det(w[i],w[j]) for j in J)}
                v.update({1<<j:det(w[i],w[j]) for j in J})
                args.append(multiply({0:1,1<<i:1},v))
        powers=[{} for _ in range(b)]
        for v in args:
            A=v
            for t in range(2,b):
                A=multiply(A,v)
                add(powers[t],A)
        for j,p in enumerate(shapes):
            result=mark
            for q in args if p=='elementary' else (powers[t] for t in p):
                result=multiply(result,q)
            ans[j]+=result.get(mask,0)
    return ans


def main():
    for b in [4,6,8,10]:
        shapes=list(parts(b-1))
        rng=Random(2991+b)
        rows=[]
        for _ in shapes:
            z=[(rng.randrange(-9,10),rng.randrange(-9,10)) for i in range(b-1)]
            x=[rng.choice([-4,-3,-2,-1,1,2,3,4]) for i in range(b-1)]+[1]
            z.append(tuple(-sum(a*c for a,c in zip(x,col)) for col in zip(*z)))
            L=(rng.randrange(-9,10),rng.randrange(-9,10))
            out=evaluate(z,x,L,shapes)
            assert evaluate(z,x,L,shapes,True)==[-prod(x)*v for v in out]
            rows.append(out)
        D=determinant(rows)
        print('b =',b,'columns =',len(shapes),'full-rank determinant =',D,flush=True)
        assert D


if __name__=='__main__':
    main()

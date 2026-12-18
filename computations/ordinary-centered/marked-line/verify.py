"""Recompute small ordinary coefficients, then audit the two binary formulas."""
from collections import Counter
from line import schur, matrices, rank, structural_rank
from cluster import parts, cluster, layers, bundle, add, hw, G, mul, red
from monomials import grid
from full import ordinary as trace_character


def direct():
    stats=Counter()
    for r,N in [(3,7),(4,6),(5,5)]:
        ref=grid(N,r)
        for n in range(3,N+1):
            for c in range(1,N+1):
                f=ref[n,c]
                for m in range(0,(r-2)*2+1):
                    for nu in parts(m):
                        if len(nu)>r-2:
                            continue
                        ordinary={k[0] if k else 0:v for k,v in f.items() if k[1:]==nu}
                        if m<=n*c:
                            via_trace=hw(trace_character(n,c,nu))
                            by_b={(n*c-m-s)//2:h for s,h in via_trace.items()}
                            assert by_b==ordinary,(n,c,nu,by_b,ordinary)
                            stats['cycle traces vs ordinary']+=1
                        if max(nu,default=0)<=2 and c>=n-2:
                            calc=cluster(n,c,nu)
                            assert calc==ordinary,(n,c,nu,calc,ordinary)
                            stats['cluster vs ordinary']+=1
                            stats['nonzero coefficients']+=len(calc)
                        if not (r==len(nu)+2 or (not nu and r==3)):
                            continue
                        if (n<=4 and m<=4 and c<=5) or (n==5 and c<=4 and m<=3):
                            sym=schur(n,c,nu)
                            ext=schur(n,c,nu,True)
                            assert sym==ext==ordinary,(n,c,nu,sym,ext,ordinary)
                            stats['both matrices vs ordinary']+=1
    for k,v in sorted(stats.items()):print(k,v)


def bundles():
    h=0
    for n in range(3,11):
        for c in range(n-2,n+4):
            for m in range(2*n-3):
                for k,v in layers(n,c,m).items():
                    assert v==bundle(n,c,m,k),(n,c,m,k)
                    h+=1
    print('cluster vs bundle layers',h)


def obstacles():
    for b,xs,cs,ids in matrices(4,5,(2,1)):
        if b==4:
            data=len(xs),len(ids),structural_rank(cs),rank(cs)
            assert data==(120,120,120,118)
            print('matching obstruction',data)
            def strong(x):
                return all(sum(x[0][:d])>=sum(max(0,d-1-k) for r in x[1:] for k in r)
                           for d in range(2,len(x[0])+1))
            cols=[v for x,v in zip(xs,cs) if strong(x)]
            data=len(cols),len(set().union(*cols)),structural_rank(cols),rank(cols)
            assert data==(109,109,109,107)
            print('after all subset size inequalities',data)
    a,b=4,5
    for nu in [(2,1),(2,2)]:
        m=sum(nu)
        v=layers(a,b,m)[4]
        w=layers(b,a,m)[4]
        delta=hw(add(w,v,-1))
        weighted=hw(mul(add(w,v,-1),red(4,nu)))
        print('layer k=4, tail',nu,'unweighted',delta,'with red factor',weighted)
    for a in range(4,13):
        b=a+1
        for j in range(1,a-1):
            for u in range(1,j+1):
                nu=(2,)*u+(1,)*(j-u)
                m=sum(nu)
                for k in range(j+2,a+1):
                    w=layers(b,a,m).get(k,())
                    v=layers(a,b,m).get(k,())
                    delta=hw(mul(add(w,v,-1),red(k,nu)))
                    for s,h in delta.items():
                        if h<0:
                            B=(a*b-m-s)//2
                            src,dst=cluster(a,b,nu),cluster(b,a,nu)
                            assert dst.get(B,0)>=src.get(B,0)
                            print('failure at fixed k',a,b,nu,k,'second part',B,'gap',h,
                                  'whole multiplicities',src.get(B,0),dst.get(B,0))
                            return
    raise AssertionError('no obstruction found')


if __name__=='__main__':
    obstacles()
    bundles()
    direct()

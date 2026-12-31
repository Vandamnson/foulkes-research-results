"""First-row remainder directly and by the complemented formula."""
from branch import pleth, partitions, coefficient, product, Counter
from verify import shifted, exterior


def formula(n, c, lam):
    r, q = lam[:2]
    e = r-q
    if e >= n:
        return 0
    assert q >= c
    k = q-c
    theta = tuple(q-v for v in (lam+(0,)*(n-len(lam)))[:0:-1])
    assert sum(theta)==n*k+e
    if e>sum(v>0 for v in theta):
        return 0
    rank = len(theta)
    sign = q%2
    result = 0
    for p in range(e+1):
        factor = (exterior if sign else pleth)(n-p,k,rank)
        if sign:
            second = Counter()
            from verify import schur, put
            for a in partitions(p*k,rank):
                m = coefficient(pleth(p,k,rank),a)
                if not m: continue
                assert sum(v>0 for v in a)<=p
                put(second,schur(tuple(b+int(i<e) for i,b in enumerate(a))),m)
        else:
            second = shifted(p,k,e,rank)
        result+=(-1)**(e-p)*coefficient(product(factor,second),theta)
    assert result>=0
    if k<=1:
        t = tuple(v for v in theta if v)
        if k==0:
            quick = q%2==0 and e==0
        elif not sign:
            quick = e<=n-3 and t==(n-e,)+(2,)*e
        else:
            quick = any(t==(e+2,)+(2,)*h+(1,)*(n-2-2*h)
                        for h in range(1,min(e,n-e)))
        assert result == int(quick), (n,c,lam,t,result,quick)
    return result


def test():
    total = Counter()
    for n,c in [(n,c) for n in range(2,6) for c in range(2,6)]+[(6,2),(6,3),(6,4),(7,2)]:
        A = pleth(n,c,n)
        marks=[]
        for p in range(n):
            old = pleth(p,c-1,n)
            other = {(p,)+v:m for v,m in pleth(n-p,c,n-1).items()}
            marks.append(product(old,other))
        for lam in partitions(n*c,n):
            e=lam[0]-lam[1]
            k=lam[1]-c
            if e>=n or k>2 or (n>5 and k>1):
                continue
            residual = coefficient(A,lam)-sum(coefficient(v,lam) for v in marks[:e+1])
            pred=formula(n,c,lam)
            assert residual==pred,(n,c,lam,residual,pred)
            total["tested"]+=1
            total["positive"]+=residual>0
            if k<=1:
                assert residual in (0,1)
                total["k at most one"]+=1
                total[f"indicator k={k} parity={lam[1]%2}"]+=residual
            elif residual>=2:
                if not total["above one"]:
                    print("larger remainder",n,c,lam,residual)
                total["above one"]+=1
        for fn in (exterior,pleth,shifted):
            fn.cache_clear()
        print("finished",n,c,total["tested"],flush=True)
    print(dict(sorted(total.items())))


if __name__=="__main__":
    test()

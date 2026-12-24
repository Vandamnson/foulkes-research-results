"""Check regular and reversed column bookkeeping along unequal finite steps."""
from collections import Counter
from columns import grid, data, answer, reference, sites
assert __debug__


def main():
    totals=Counter()
    example={}
    for n,c,e,r in ((4,4,2,1),(5,5,2,1),(5,5,3,3),(5,6,2,3),(6,6,2,3)):
        sub=Counter()
        for t,sign in grid(n,c+e,r,3,13):
            h=int(sign==-1)
            R=r-h
            if R==0 or t[1]>10:
                continue
            u=((n+1)*c-sum(t[1:]),)+t[1:]
            if u[0]<u[1]:
                continue
            k,p,q=data(n,t,r,sign)
            l,a,b=data(n+1,u,r,sign)
            assert l==k+h and a==p and b==(R,)+q
            D=sum(p)+sum(q)
            N=n-k-D
            Nt=n+1-l-sum(a)-sum(b)
            assert Nt==N+1-r
            assert r-1-h-R==-1
            assert sum(min(abs(v-r),abs(v-r-sign)) for v in
                       t[3:]+(0,)*(n-len(t)))==D
            S=answer(t,n,c+e,r,sign)
            T=answer(u,n+1,c,r,sign)
            assert S==reference(t,n,c+e) and T==reference(u,n+1,c)
            sub['steps']+=1
            sub['growing column']+=h
            sub['fixed column']+=1-h
            sub['both positive']+=min(S,T)>0
            sub['decreasing']+=T<S
            sub['increasing']+=T>S
            sub['target exponent <= 0']+=Nt<=0
            if T<S and sign not in example:
                example[sign]=(n,c+e,t,S,n+1,c,u,T)
        print('n c drop odd',n,c,e,r,'steps',sub['steps'],'decreases',sub['decreasing'])
        totals.update(sub)
        sites.cache_clear()
    for name,count in sorted(totals.items()):
        print(name,count)
    for sign,v in sorted(example.items()):
        print("finite decrease",sign,*v)
    assert min(totals[k] for k in ('growing column','fixed column','both positive'))>0


if __name__=='__main__':
    main()

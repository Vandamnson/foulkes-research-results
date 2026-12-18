"""Audit the printed tables. Cross-check the three-row cases by the ordinary product formula."""
from ast import literal_eval
from pathlib import Path
from functools import cache

root=Path(__file__).resolve().parent

def lines(name):
    return (root/(name+'.txt')).read_text().splitlines()

def count(n,c,u,v):
    # Nonzero pairs (x,y) encode degree-c monomials.
    # Multiply the geometric series, including (0,0) for unused places.
    # The order is unrelated to the Newton recurrence for the primary table.
    assert u>=v>=2 and n*c-u-v>=u
    A=u+2
    B=v+1
    stride=A*B
    C=[0]*((n+1)*stride)
    C[0]=1
    for x in range(min(c,A-1)+1):
        for y in range(min(c-x,B-1)+1):
            shift=stride+x*B+y
            for t in range(1,n+1):
                for i in range(x,A):
                    start=t*stride+i*B
                    for k in range(start+y,start+B):
                        C[k]+=C[k-shift]
    def w(i,j):return C[n*stride+i*B+j]
    # Weyl product with the first letter dehomogenized.
    return w(u,v)-w(u-1,v)-w(u+1,v-1)+w(u-1,v-1)+w(u+1,v-2)-w(u,v-2)

def tex_int(n):
    return f'{n:,}'.replace(',','{,}')

def main():
    paper=(root/'Separation.md').read_text().replace(' ','')
    small=[list(map(int,r.split())) for r in lines('endpoints') if r[0].isdigit()]
    assert len(small)==5
    for a,t,p,f,b,s in small:
        assert p==f+b
        assert f'{a}&{t}&{p}&{f}&{b}' in paper
    print('small tails legal equal strict skipped',*map(sum,list(zip(*small))[1:]),flush=True)
    ordinary=triple=0
    for row in lines('boundary')[1:]:
        a,n,rest=row.split(' ',2)
        a,n=int(a),int(n)
        shape,_,values=rest.partition(') ')
        lam=literal_eval(shape+')')
        S,T,gap,K,C,step,X,H,B,M=map(int,values.split())
        assert sum(lam)==a*n and sum(lam[1:])==3*a-2
        assert gap==T-S>=0 and step==K-C>=0 and X>=H and B>=M
        assert step>=X-H+B-M and (n>a+1 or step==gap)
        tex='&'.join([str(a),str(n),str(lam).replace(' ','')]+list(map(tex_int,(S,T,step))))
        assert tex in paper,tex
        ordinary+=1
        if len(lam)==3:
            u,v=lam[1:]
            s=count(a,n,u,v)
            t=count(n,a,u,v)
            c=s-count(a,n-1,u,v)
            k=t-count(n-1,a,u,v)
            assert (s,t,k,c)==(S,T,K,C),(a,n,s,t,k,c,S,T,K,C)
            print(a,n,'independent product',s,t,k-c,flush=True)
            triple+=1
    print('printed rows',ordinary,'three-row checks',triple)
    tests=[r.split() for r in lines('steps')[1:]]
    print('increments total boundary direct nonzero-high nonzero-demand flat',
          sum(int(r[4]) for r in tests),
          sum(int(r[4]) for r in tests if int(r[0])-int(r[1])==4),
          sum(int(r[4]) for r in tests if r[-1]=='direct'),
          *(sum(int(r[i]) for r in tests) for i in range(5,8)))
    for name in ('powers','equal','separate'):
        rows=[list(map(int,r.split())) for r in lines(name)[1:]]
        print(name,len(rows),*map(sum,zip(*rows)))
    for name in ('derivative','double'):
        rows=[list(map(int,r.split()[4:])) for r in lines('transfers') if r.startswith(name)]
        print(name,len(rows),*map(sum,zip(*rows)))

if __name__=='__main__':main()

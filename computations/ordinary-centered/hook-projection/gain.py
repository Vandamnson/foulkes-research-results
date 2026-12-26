"""All nonzero square-minus-source increments for the three hooks."""
from small import parts,coef,raw


def profile(b,t,delta):
    j=t-delta
    y=(b-delta,)+(1,)*t
    table={}
    for k in range(t+2*j+1):
        for tail in parts(k,k,k):
            x=(b+j-k,)+tail
            assert x==tuple(sorted(x,reverse=True)) and len(x)+len(y)<=b-1
            s=coef(b-1,x,y)
            m=coef(b,x,y)
            assert m>=s
            table[tail]=m-s
    return table


if __name__=='__main__':
    for t in (1,2,3):
        for delta in (0,1):
            tab=profile(18,t,delta)
            assert tab==profile(20,t,delta)
            print('t delta',t,delta,'labels',len(tab),'positive',sum(v>0 for v in tab.values()),
                  'sum',sum(tab.values()),'maximum',max(tab.values()))
            for tail,g in tab.items():
                if g:print('   ',','.join(map(str,tail)) or '-',g)
        raw.cache_clear()

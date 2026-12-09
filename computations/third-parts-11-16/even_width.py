"""Three even widths at all even gaps, plus small degrees and finite triangles."""
import gc
from odd_width import Strip,Rule,certify,plus,neg

class EvenRule(Rule):
    def __init__(self,w):
        self.S=Strip(w)
        self.w=w
        self.c=c=self.S.c
        self.u={}
        self.baseline={12:{2:[(8,14)],3:[(9,28)]},
                       14:{2:[(1,2)],3:[(26,28)]},
                       16:{3:[(39,30)]}}[w]
        self.M0=m=2*c+4
        for i in range(2):
            self.sample(i,[m,m+2,m+6])
        for i in range(4,c-1):
            self.sample(i,[m,m+1,m+4,m+8,m+12])
        for i,p in self.u.items():
            assert 0<=i<c-1
            assert all(v>0 and i*m+k>0 and (k-w-c)%2==0 for k,v in p.items())
        for i,terms in self.baseline.items():
            assert all(b>0 and k>=i and (b+i*(k-i)-w-c)%2==0 for b,k in terms)
        print('initial brackets',sorted(self.u[0].items()),sorted(self.u[1].items()))
        print('translated offsets',sum(map(len,self.u.values())),
              'copies',sum(sum(p.values()) for p in self.u.values()),flush=True)

def check(w):
    R=EvenRule(w)
    c=R.c
    b=c+int(c%2==0)
    print('width',w,'even cutoff',c,'small degree cutoff',b,flush=True)
    S=R.S if b==c else Strip(w,b)
    S.finite()
    from check_occupied_ternary import slicez
    for a,m in [(3,w+1),(w-2,w-1),(w,w+1),(b,3*b+3)]:
        assert S.small(a,m)==plus(slicez(m,a,w),neg(slicez(a,m,w)))
    print('Direct actual comparisons',4,flush=True)
    R.S.test()
    from check_newton_tail import f
    f.cache_clear()
    n=0
    for i in range(3,b):
        P=S.small_data(i)
        cnt=certify(P,i,max(0,i+1-w),i*w-w,i)
        n+=cnt[1]
        print('small',i,*cnt,flush=True)
    for i in range(c):
        P=R.data(i)
        cnt=certify(P,i,R.M0,w+i,min(i,w-1))
        n+=cnt[1]
        print('strip',i,*cnt,flush=True)
    print('passed',w,'tested entries',n,flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    for w in (12,14,16):
        check(w)
        gc.collect()

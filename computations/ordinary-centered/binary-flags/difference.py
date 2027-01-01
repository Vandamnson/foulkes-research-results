"""Direct Weyl exact coefficient comparison along the second transvectant."""
from binary_counts import *
def examine(a,b,h):
 I=pleth(a,b,h);J=pleth(b,a,h)
 K=pleth(a,b+1,h);L=pleth(b+1,a,h)
 report=Counter()
 for lam in partitions(a*b,h):
    if lam[0]-lam[1]<2:continue
    eta=(lam[0]+a-2,lam[1]+2)+lam[2:]
    x,y,z,w=[coefficient(P,mu) for P,mu in [(I,lam),(J,lam),(K,eta),(L,eta)]]
    assert z>=x and w>=y
    report['tested']+=1
    if y>x:report['positive']+=1
    if y-x>w-z:
        if not report['fail']:print('FAIL',a,b,lam,x,y,z,w,flush=True)
        report['fail']+=1
    if w-z==y-x and y>x:report['flat']+=1
 print(a,b,h,report,flush=True)
if __name__=='__main__':
 for h in (3,4):
    for a in range(5,9 if h==3 else 7):
        for b in range(a+1,a+(9 if h==3 else 4)):
            examine(a,b,h)
        pleth.cache_clear()

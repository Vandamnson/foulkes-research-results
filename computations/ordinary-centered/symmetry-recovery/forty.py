"""Check the actual forty-pair schedule without storing a full pattern."""
from blocks import walk


def exercise(m,s,J,k=40,ell=200):
    Q = m//ell-k+1
    L = 2*J*(s+1)
    D = Q*ell*L//2
    before = [0]*(2*k)
    peak = total = boundary = 0
    for t in range(Q+k-1):
        active = {u:walk(ell,J,s) for u in range(k) if u <= t < u+Q}
        peak=max(peak,len(active))
        for b in range(ell):
            step = [0]*(2*k)
            for u,w in active.items():
                step[2*(k-1-u):2*(k-u)] = w[b]
            assert sum(step)==L*len(active)
            after = [x+y for x,y in zip(before,step)]
            # Diagonal interlacing requires the new reduction in row i
            # to be at most the preceding reduction in row i+1.
            assert all(x<=y for x,y in zip(after,before[1:]))
            assert after[-1]<=D
            boundary += sum(x==y and x>0 and x<D for x,y in zip(after,before[1:]))
            assert all(z%(s+1)==0 for z in step)
            before=after
            total+=1
    assert before==[D]*(2*k) and peak==k and total<=m<total+ell
    print("m",m,"s",s,"J",J,"Q",Q,"peak",peak,"unused",m-total,
          "reduction",D,"interior contacts",boundary)


if __name__=="__main__":
    exercise(100000,0,1)
    exercise(100199,37,3)
    exercise(100200,100000,(1<<320)+1)

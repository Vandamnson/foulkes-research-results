"""Three leading rows, one retained column and two numerical mark variables.
Solve the finite log moment equations with two factorial cutoffs.
"""
from collections import Counter
from math import exp,log
assert __debug__


def evaluate(f,c,P,K):
    # w, log y, -a alpha, -beta, log p_+, log p_-
    w,v,s,b,u,r=P
    z,y,x,t,p,q=(exp(i) for i in (w,v,s/f,b,u,r))
    chunks=[[0.]*6 for _ in range(2*K+1)]
    U,V=1.,1.
    for i in range(K+1):
        if i:
            U*=p/i
        V=1.
        for j in range(K+1):
            if j:
                V*=q/j
            if i+j:
                a=chunks[K+i-j]
                for l,m in enumerate((1,i,j,i*i,i*j,j*j)):
                    a[l]+=U*V*m
    for i in range(1,len(chunks)):
        for l in range(6):
            chunks[i][l]+=chunks[i-1][l]
    vec=[0.]*6
    hess=[[0.]*6 for _ in vec]
    L=0.
    for e in (0,1):
        eps=(-1)**(e+c)
        F=f-c-e
        for j in range(F+K+1):
            a=z*y**e*x**j
            for k in range(F+K+1-j):
                m=a*t**k
                free=m/(1-eps*m) if j+k<=F else 0.
                C,I,J,II,IJ,JJ=chunks[min(2*K,K+F-j-k)]
                L+=m*((j+k<=F)+C)
                mass=free+m*C
                curve=mass+eps*free**2
                first=(1,e,j/f,k)
                for l,o in enumerate(first):
                    vec[l]+=o*mass
                    for d in range(l+1):
                        hess[l][d]+=o*first[d]*curve
                    hess[4][l]+=o*m*I
                    hess[5][l]+=o*m*J
                vec[4]+=m*I
                vec[5]+=m*J
                hess[4][4]+=m*II
                hess[5][4]+=m*IJ
                hess[5][5]+=m*JJ
    for i in range(6):
        for j in range(i):
            hess[j][i]=hess[i][j]
    return vec,hess,L


def solve(h,g):
    a=[row+[v] for row,v in zip(h,g)]
    for i in range(len(g)):
        assert a[i][i]>0
        a[i]=[v/a[i][i] for v in a[i]]
        for j in range(len(g)):
            if j!=i:
                a[j]=[v-a[j][i]*u for v,u in zip(a[j],a[i])]
    return [row[-1] for row in a]


def run(f,c,h,B,Q,D,E):
    n=f+1
    # The retained height and two areas must fit below three leading rows.
    assert h<=f-3 and E>=c and E<=c*(n-3-h)
    assert (Q-c-1)*h>=D>0 and B>=Q
    tail=B+Q+c*(n-3)+h+D-E
    assert (n-1)*(f+1)-tail>=B
    goal=(n,h,(B-c)/f,Q-c,D,E)
    P=[-1.,-.6,-max(1.,f*n/B),log(Q/(Q+n)),log(D/n),log(E/n)]
    def err(v):
        return max(abs(w/t-1) for w,t in zip(v,goal))
    for it in range(80):
        v,M,L=evaluate(f,c,P,22)
        if err(v)<1e-11:
            break
        step=solve(M,[x-y for x,y in zip(goal,v)])
        for j in range(40):
            nxt=[x+2.**(-j)*d for x,d in zip(P,step)]
            if max(map(abs,nxt))>100 or max(nxt[0]+(c%2)*nxt[1],nxt[2],nxt[3])>=0 or max(nxt[4:])>2:
                continue
            if err(evaluate(f,c,nxt,22)[0])<err(v):
                P=nxt
                break
        else:
            raise ArithmeticError((goal,P,v))
    assert err(v)<1e-11
    v,M,L=evaluate(f,c,P,38)
    assert err(v)<1e-10,(err(v),P)
    w,y,s,b,u,r=P
    assert s/f>=b
    assert D/exp(u)<=L*(1+1e-8) and E/exp(r)>=L*(1-1e-8)
    assert L<=exp(w)*(1+exp(y))*exp(exp(u)+exp(r))/((1-exp(s/f))*(1-exp(b)))+1e-8
    solve(M,goal)
    return max(w,w+y), D/exp(u)/L,E/exp(r)/L


def main():
    # An infeasible input. At least 25-2-2-1=20 sites must be unmarked
    # copies at the empty exterior subset. Use dual prices (1/12,1/3).
    price12=71+4*11+sum(max(0,12-i-4*j) for i in range(13) for j in range(4))
    assert price12==239 and price12<12*20
    print("infeasible test, 12 times dual capacity bound",price12,"required",12*20)
    cnt=Counter()
    print("a  c  h  log maximal weight    L+/L       L-/L")
    for f in (24,48):
        for c,h,B,Q,D,E in ((1,2,f*f//5,f,2,1),
                            (1,f//3,f*f//5,f,f//2,f//3),
                            (2,f-5,f*f//5,f,3,2),
                            (2,f//2,f*f//6,f,f,2*f//3)):
            w,r,s=run(f,c,h,B,Q,D,E)
            cnt["finite systems"]+=1
            cnt["maximum positive"]+=w>0
            cnt["maximum negative"]+=w<0
            print(f"{f}  {c} {h:2d} {w:14.6f}      {r:10.7f} {s:10.7f}")
    for k,v in cnt.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()

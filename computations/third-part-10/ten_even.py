"""Exact strip families for the third part ten, cutoff 13."""
from collections import Counter
from functools import cache
from check_newton_tail import G,B,g,plus,neg,mul,genuine
from newton_alt_eight import aschar
from ten_small import grids


@cache
def layers(M):
    N=M+26
    d=[]
    for l in range(13):
        a=plus(*(mul(G(N-I,l),g(l,10,I)) for I in range(11)))
        b=plus(*(mul(G(N-I,l-I),g(N-l,10,I)) for I in range(min(l,10)+1)))
        d.append(plus(a,neg(b),*(neg(mul(G(M,l-j),p)) for j,p in enumerate(d))))
    return d


def deficits(v,z):
    profile=Counter({l:v.get(l-1,0)-v.get(l+1,0) for l in range(1,max(v,default=-1)+2)})
    y=Counter()
    for l in range(max(profile,default=0),0,-1):
        if profile[l]<0:
            a=abs(l-z)+1
            t=-profile[l]
            y[a]+=t
            for j in range(abs(a-z)+1,a+z,2):
                profile[j]+=t
    return y


def initial(M):
    return B(11),plus(B(M+7),B(M-17))

M0=28


def y2(M):
    return plus(mul({0:3},G(M+17,2)),B(11))


def table(samples):
    # Exact selection on finitely many values, independent of sign checks.
    rule={}
    for i in range(3,12):
        rule[i]=Counter()
        for M in samples:
            v=plus(layers(M)[i],neg(mul(B(M-13+i),transfer(i-1,M,rule))))
            v=plus(v,mul(B(13-i),transfer(i,M,rule)))
            for a,k in deficits(v,13-i).items():
                e=a-i*M
                assert i*M0+e>0,(i,e)
                rule[i][e]+=k
    return rule


def transfer(i,M,rule):
    if i<0 or i==12:return {}
    if i<=1:return initial(M)[i]
    if i==2:return y2(M)
    return aschar({i*M+e:k for e,k in rule[i].items()})


def row(i,M,rule):
    return plus(layers(M)[i],mul(B(13-i),transfer(i,M,rule)),
                neg(mul(B(M-13+i),transfer(i-1,M,rule))))


def run():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    rule=table((M0,32,36,40))
    print('Offset table',rule,flush=True)
    for i in range(13):
        vals=[row(i,M,rule) for M in range(M0,M0+i+2)]
        print('i',i,grids(i,vals,i,even=True,residues=(i in (3,4))),flush=True)


if __name__=='__main__':
    run()

"""Coefficient-space tests of (4) and Section 8 with nonuniform orders."""
from math import comb,prod
from itertools import product
from operators import rank

def column(ds,qs,w):
    # Divided powers. The final position of w is the old receiver.
    opts=[]
    for d,q,h in zip(ds,qs,w):
        opts.append([(h-i,comb(h,i)*comb(d-h,q-i))
                    for i in range(max(0,q-d+h),min(h,q)+1)])
    out={}
    for pat in product(*opts):
        left=tuple(h for h,z in pat)
        key=left+(sum(w)-sum(left),)
        out[key]=prod(z for h,z in pat)
    return out

def choices(ds,v):
    return product(*(range(d+1) for d in (*ds,v)))

def uniform(ds,q,v,k):
    d=min(ds)
    assert v+k*q<=d and k<=len(ds)
    cap=k*(d+1-v)-q*k*(k+1)//2
    cols=[column(ds,(q,)*len(ds),w) for w in choices(ds,v)
          if sum(sorted(w[:-1],reverse=True)[:k])<cap]
    assert rank(cols)==len(cols)
    return len(cols)

def varying(ds,qs,v):
    # Retain the first v Taylor orders of the final receiver, allowing
    # all unwanted columns to try to cancel the distinguished ones.
    keep=[]
    rest=[]
    for w in choices(ds,v):
        result={key:t for key,t in column(ds,qs,w).items() if key[-1]<=v}
        high=all(q==0 or d-i>=q+v for d,q,i in zip(ds,qs,w))
        (keep if high else rest).append(result)
    deficiency=rank(rest)
    inc=rank(rest+keep)-deficiency
    assert inc==len(keep)>0
    return len(keep),len(rest),len(rest)-deficiency

def main():
    checks=cols=0
    for q,v,k in product(range(1,4),range(3),range(1,4)):
        d=v+k*q
        ds=(d,d+1,d)
        cols+=uniform(ds,q,v,k)
        checks+=1
    print("uniform tests and columns",checks,cols)
    tests=good=other=lost=0
    for v in range(1,4):
        for qs in [(1,2),(2,1,0),(1,3,2),(3,3,1),(2,2,1),(1,0,2)]:
            ds=tuple(v+q+(i%2) for i,q in enumerate(qs))
            a,b,c=varying(ds,qs,v)
            tests+=1
            good+=a
            other+=b
            lost+=c
    print("unequal-order tests, selected columns, other columns, other defects")
    print(tests,good,other,lost)
    assert lost>0
    print("All tests passed.")

if __name__=="__main__":
    main()

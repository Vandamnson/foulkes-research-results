"""Three-column calculation at the cutoff and the two univariate signs."""
from binary import *
@cache
def patterns(e,l):
    # global: n=r+w+2+e, d=r-1-l, a=w+e+delta
    # G(d+1,a−other), binom(d+1,nonempty-(w+e+2+l))
    rows=Counter()
    if not e or 2*e-1<l:return rows
    for perm in permutations(range(3)):
        parity=sum(x>y for i,x in enumerate(perm) for y in perm[i+1:])
        a,b,c=perm[0],e+perm[1]-1,e+perm[2]-2
        if b<0 or c<0:continue
        for mask in range(-4,8):
            chosen=[mask==i-4 for i in range(3)] if mask<-1 else [int(mask>=0 and mask & (1<<i)!=0) for i in range(3)]
            i,j,k=chosen
            if b<j or c<k:continue
            pos=(int(mask>=0),sum(chosen) if mask>=0 else -1 if mask==-1 else -2)
            neg=int(mask<0)
            z=a-i
            for t in range(min(b-j,c-k)+1):
              for bc in range(min(b-j-t,c-k-t)+1):
               for ab in range(b-j-t-bc+1):
                for ac in range(c-k-t-bc+1):
                 for p in range(b-j-t-bc-ab+1):
                  for q in range(c-k-t-bc-ac+1):
                    u,v=b-j-t-bc-ab-p,c-k-t-bc-ac-q
                    # A=w+e+z-t-ab-ac-i_denom
                    upper=z+bc+p+q+pos[0]-2-l
                    for d0 in range(upper+1):
                        D=upper-d0
                        u0=z-t-ab-ac-d0
                        key=(u0,D,pos[1],tuple(sorted(i0 for i0 in (u,v,d0) if i0)),
                             tuple(sorted(i0 for i0 in (p,q) if i0)),tuple(sorted(i0 for i0 in (bc,ab,ac) if i0)),t)
                        rows[key]+=(-1)**(parity+neg+u+v+d0)
    return {m:x for m,x in rows.items() if x}

@cache
def compute(e,l,r,w):
    d=r-1-l
    if d<0:return ()
    arr=[]
    for (a,u,b,h,t,p,z),c in patterns(e,l).items():
        factors=[G(d+1,w+e+a),E(d+1,u)]
        if b>=0:factors.append(B(d+b))
        elif b==-1:factors.append(B(2))
        factors+=[B(i+1) for i in h]+[G(d+1,i) for i in t]+[E(d+3,i) for i in p]+[G(d+3,z)]
        arr.append((prod(*factors),c))
    return combine(arr)

def total(r,w):
    s=r+w+4
    return combine((prod(E(s+1,l),E(r+3-l,2-e),compute(e,l,r,w)),(-1)**(l+2-e)) for e in (1,2) for l in range(2*e))


@cache
def reduce(r):
    out={}
    for e in (1,2):
      for l in range(min(2*e,r+1)):
        d=r-1-l
        if d==-1:continue
        for (a,u,b,h,t,p,z),c in patterns(e,l).items():
            factors=[E(d+1,u)]
            if b>=0:factors.append(B(d+b))
            elif b==-1:factors.append(B(2))
            factors+=[B(i+1) for i in h]+[G(d+1,i) for i in t]+[E(d+3,i) for i in p]+[G(d+3,z)]
            cf=prod(E(r+3-l,2-e),*factors)
            j=e+a
            for D0 in range(l+1):
                val=combine((prod(E(r+1,i),G(r-l,D0-i),E(r+D0-i+5-j,l)),(-1)**i)
                            for i in range(D0+1))
                out[j-D0]=add(out.get(j-D0,()),prod(val,cf),(-1)**(l+2-e)*c)
    return {a:x for a,x in out.items() if any(x)}


def candidate(r,d):
    out=reduce(r)
    if d==5:return out[-1]
    return add(out[0],mul(B(r+2),G(r,3)),-1)
def raw(Y):
    return {len(Y)-1-2*j:v for j,v in enumerate(Y) if v}
def scaled(Y,d):
    a=raw(Y)
    for b in [1]*(d-2)+[2,3]:
        c=Counter(a)
        for j,v in a.items():
            c[j-2*b]-=v
        a={j:v for j,v in c.items() if v}
    return a
def bounds():
    for e in (1,2):
        for l in range(2*e):
            keys=patterns(e,l)
            assert min(e+a-l for a,*_ in keys)>=-1
            degree=max(u+int(b>=0)+sum(t)+sum(p)+z+2-e+2*l
                       for a,u,b,h,t,p,z in keys)
            assert degree<=11
            print("site offset",e,"l",l,"terms",len(keys),"degree bound",degree)

def fit(d):
    y=scaled(candidate(80,d),d)
    p={(((i+40)//80),i-80*((i+40)//80)):x for i,x in y.items()}
    print(d,len(p),sorted(set(i for i,h in p)),min(h for i,h in p),max(h for i,h in p))
    assert all(abs(i)<=d for i,h in p)
    for r in range(3,31):
        assert set(reduce(r))=={-1,0}
        actual=scaled(candidate(r,d),d)
        for (i,h),v in p.items():
            a=r*i+h
            actual[a]=actual.get(a,0)-v
        assert not any(actual.values()),r
    return p
def certify(d):
    p=fit(d)
    slope=max(abs(j) for i,j in p)+6
    high=max(j for i,j in p if i==d)
    print('highest',d,high,'slope',slope)
    assert high<0
    assert max(i*3+h for i,h in p)<d*3
    N=d*(2*(slope+12*(d-1)))+slope
    partition=[1]+[0]*(N//2+10)
    for a in [1]*(d-3)+[2,3]:
        for j in range(a,len(partition)):
            partition[j]+=partition[j-a]
    def test(r,e):
        ret=0
        for (i,h),c in p.items():
            j=i*r+h-e
            if j>=0 and not j%2:ret+=c*partition[j//2]
        return ret
    count=0
    bad=[]
    for k in range(d):
        for a in range(slope+12):
            for b in range(slope+12):
                if a+b+1<3:continue
                u=d-1 if a>=slope else 1
                v=d-1 if b>=slope else 1
                table={(i,j):test(a+b+1+12*(i+j),k*(a+b+1+12*(i+j))+a+12*i)
                       for i in range(u) for j in range(v)}
                for axis in range(2):
                    table={m:sum(comb(m[axis],t)*(-1)**(m[axis]-t)*table[m[:axis]+(t,)+m[axis+1:]]
                                 for t in range(m[axis]+1)) for m in table}
                if min(table.values())<0:bad.append((k,a,b,min(table.values()),u,v))
                count+=1
    assert not bad,bad[:4]
    print('sign cells',count)
def small():
    for r in range(1,8):
        p=reduce(r)
        for w in range(1,6):
            z=combine((mul(G(r,w+j),v),1) for j,v in p.items())
            assert not any(add(z,total(r,w),-1))
    t=reduce(2)
    assert set(t)=={-1,0,1,2,3}
    assert not any(add(t[1],mul(B(3),t[3]),-1))
    assert not any(add(t[2],t[1]))
    assert not any(add(add(add(t[0],t[3]),B(8)),mul(B(4),G(2,3)),-1))
    assert min(hw(add(t[-1],prod(B(8),B(3)),-1)).values(),default=0)>=0
    t=reduce(1)
    assert set(t)=={-1,1,2,3}
    assert not any(add(t[1],t[3],-1))
    assert not any(add(t[2],mul(B(2),t[3])))
    assert not any(add(t[-1],add(B(5),B(1)),-1))
    print("one and two checked, direct reductions through seven")

if __name__=="__main__":
    bounds()
    small()
    certify(5)
    certify(4)

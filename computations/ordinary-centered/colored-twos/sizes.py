"""Integer inequalities and reversible donor splits for the large-parameter proof."""
from math import isqrt


def bounds(q,b):
    m = 2*(q//2+1)
    assert q>=10000 and b>=q**100 and b%2==0
    M = b+b//10**9
    u = M-b+13*q-1
    p = q+1+u
    L = (b+99999)//100000
    B = b//8*2
    assert u*10**9<=2*b and p*10**9<=3*b
    deficit = M-b+2*p-2
    assert p+deficit < L and (2*deficit+u+2*p)*10**6<b
    assert b-13*q-4*u>99*b//100
    assert b>2*p and M<=2*(b-p)
    assert 40*m*M <= 41*m*b and 160*m*M<=161*m*b
    root = isqrt(b)
    assert root*40*m*2000+2000*40*m < b
    assert (164*m+4000*m*root)*40*m*1000 < 8*b
    assert (L+2*(41*m)**2+2000*m*root)*1000+M < 2*b
    assert 965*b-82*m*10**6>900*b
    assert root > 1000*m*isqrt(isqrt(b))  # crude separation
    assert root**5 > (1000*m)**5*b**2
    assert 41_000*m*m+1000*m < b//(40*m*13)
    N = 2*b//1000
    t = L+161*m
    z = (t+m-1)//m*m
    assert t*1000 < b and (b-13*q-2*N-4*u)*100>99*b
    assert b-z>4*u+2*N and b-z-B>2*N and B-N>=q*(q-1)
    # Exponential moment comparison using log x <= bit_length(x),
    # log(6/5) > 1/6, and log 3 < 6/5.
    assert (B-6*q*(q*b+q).bit_length())*100 > 24*b
    assert 1000*(5*q*q.bit_length()+6*N)<15*b


def split(q,b,case):
    m = 2*(q//2+1)
    M = b+b//10**9
    divisor = 40*m
    limit = b//divisor
    # Construct a concentrated profile with repeated donors and old twos.
    # An old part blocks a candidate close to the mean of a split.
    small = [limit//3,limit//2,limit//2,limit//4+1,limit-1,3,3,4]
    nold = b//10**7
    subtotal = M-2*nold-sum(small)
    k,extra = divmod(subtotal,case)
    donors = [k+1]*extra+[k]*(case-extra)
    assert min(donors)*divisor>=b and max(small)*divisor<b
    assert sum(donors[:m])*100>99*b and case+len(small)+nold < b//100000
    # A simple alternative to enumerating subsets: place the list of
    # large parts as digits in three disjoint blocks in base b^(1/3),
    # using a uniform field size from the known perfect power b=q^100.
    saved = sorted([x for x in donors+small if x*4*divisor>=b])
    assert len(saved)<=161*m
    radix = q**34
    markers = []
    for i,x in enumerate(saved):
        for j in range(3):
            markers.append(len(markers)*radix+1+x%radix)
            x //= radix
        assert not x
    slots = 1000*m
    assert len(markers) <= slots and len(set(markers))==len(markers)
    assert max(markers)<=len(markers)*radix and slots*radix<=isqrt(b)
    # The padding frequencies are consecutive multiples of radix with
    # indices from len(markers)+1 up through slots. Sum them in bulk.
    padding = (slots*(slots+1)-len(markers)*(len(markers)+1))//2
    mass = sum(markers)+padding*radix
    freqs = [k//2000+41*m-i for i,k in enumerate(donors,1)]
    assert len(set(freqs))==len(freqs) and min(freqs)>isqrt(b)
    used = set(small)
    links = {}
    def next_free(n):
        first = n
        while n in used:
            n = links.get(n,n+1)
        links[first]=n+1
        return n
    pieces = []
    for i,(x,n) in enumerate(zip(donors,freqs)):
        residual = x-4*n-(4*mass if i==0 else 0)
        assert 100*residual >= 99*x
        count = (2*residual*divisor+b-1)//b
        avg = residual//count
        batch = []
        for _ in range(count-2):
            u = next_free(avg)
            assert u-avg<1000*m
            used.add(u)
            batch.append(u)
        rest = residual-sum(batch)
        v = next(y for y in range(rest//2+1,rest//2+1000*m)
                 if y not in used and rest-y not in used)
        batch.extend([v,rest-v])
        used.update(batch)
        assert sum(batch)==residual
        assert all(b<=y*4*divisor<=4*b for y in batch)
        pieces.extend(batch)
    assert len(set(pieces))==len(pieces) and not set(pieces)&set(small)
    N = nold+2*(sum(freqs)+mass)
    assert 9*b<=10000*N<=20*b
    assert sum(pieces+small)+2*N==M
    # Recover all large parts with only the recorded frequencies.
    recovered = []
    for i in range(0,len(markers)-2,3):
        y = sum((markers[i+j]-1-(i+j)*radix)*radix**j for j in range(3))
        if y<radix**3-1:
            recovered.append(y)
    assert saved==recovered
    rest = [u for u in pieces+small if 4*divisor*u<b]
    assert sorted(donors+small)==sorted(recovered+rest)
    print('q donors pieces markers fraction_twos_ppm:',
          q,len(donors),len(pieces),slots,N*10**6//b)


if __name__=='__main__':
    for q in (10000,10001,12480,65536,10**6,10**8):
        for multiplier in (1,2,10**10):
            bounds(q, multiplier*2*((q**100+1)//2))
    print('18 parameter sets passed')
    for q,n in ((120,1),(120,3),(120,100),(120,120),(10000,1)):
        split(q,q**100,n)

    for q in (10000, 100000, 10**7):
        b = 2*q*(1<<q)
        a = b-q
        K = 2*q*((1<<q)//10**9)
        k = (b+K)//q
        j = 2*K//q
        assert q**100<=b and q*k==b+K and 10**9*K<=b
        assert j%2==k%2==0 and j<=k and j*q//2==K
        assert (k-j)*q+K==b
        assert (b+k)*q+b*(a-q-2)+b-K==a*b
        m = q+2
        prev = 13*q+(21*m+2)*(m+6*K+72*q+3)
        assert (prev>b)==(q==10**7)
        print('equal donors q b_bits earlier_finite_test:', q,b.bit_length(),b>=prev)

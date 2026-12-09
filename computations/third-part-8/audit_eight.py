"""Independent ternary multiset and Weyl checks for the w=8 certificate."""
from math import comb
from newton_alt_eight import layers, corrected, small, tab
from check_occupied_ternary import slicez

# In these calculations j is the second exponent, not the binary weight.
def slices(nmax, m):
    # All multiplicities, including intermediate entries, are bounded by
    # the total number of multisets of nmax ternary monomials of degree m.
    bits = comb(comb(m+2, 2)+nmax-1, nmax).bit_length()
    mask = (1<<bits)-1
    data = [[0]*9 for _ in range(nmax+1)]
    data[0][0] = 1
    for z in range(min(m,8)+1):
        for y in range(m-z+1):
            for t in range(1,nmax+1):
                for k in range(z,9):
                    data[t][k] += data[t-1][k-z] << (bits*y)
    for n in range(3,nmax+1):
        def get(z,j):
            if j<0:return 0
            return data[n][z] >> (bits*j) & mask
        def cross(j):
            return get(8,j)-get(7,j)-get(7,j+1)+get(6,j+1)
        yield (n,m), {n*m-8-2*j:v for j in range(-1,n*m-6)
                      if (v:=cross(j))}


def test():
    if not __debug__:
        raise RuntimeError('Assertions required')
    top=46
    actual=dict(pair for m in range(3,top-2) for pair in slices(top-m,m))
    count=labels=extended=0
    for N in range(8,top+1,2):
        for a in range(3,N//2):
            b=N-a
            if a*b<24:
                continue
            for pair in [(a,b),(b,a)]:
                assert actual[pair]==slicez(*pair,8),pair
            def gap(h):
                return actual[b,a].get(h,0)-actual[a,b].get(h,0)
            for j in range(8,(a*b-8)//2+1):
                h=a*b-8-2*j
                assert gap(h)>=gap(h+2),(a,b,j)
                labels+=1
            if N<40:
                count+=1
            else:
                extended+=1
    print(count,'pairs at N<40 and',extended,'at N=40,42,44,46')
    print(labels,'valid labels verified by direct multiset products')

    # Compare both transformed expressions with direct multisets using
    # ordinary integer weight specializations x=2 modulo several primes.
    tests=0
    for p in [1000003,1000033]:
        def char(f):
            return sum(c*pow(2,k,p) for k,c in f.items())%p
        def br(k):
            return (pow(2,k,p)-pow(2,-k,p))*pow(2-pow(2,-1,p),-1,p)%p
        def gauss(M,u):
            if not 0<=u<=M:
                return 0
            out=1
            for i in range(1,u+1):
                out=out*br(M-i+1)*pow(br(i),-1,p)%p
            return out
        for N in (40,42,44,46):
            M=N-20
            for a in range(3,N//2):
                b=N-a
                true=char(actual[b,a])-char(actual[a,b])
                if a<10:
                    extra=20*sum(br(a*b-7-2*r) for r in range(8))
                    assert (true+extra-char(small(a,N)))%p==0
                else:
                    u=a-10
                    def Q(z):
                        return gauss(M,u+z)-gauss(M,u-z)
                    def transform(vals):
                        return sum(char(f)*Q(z) for z,f in enumerate(vals,1))
                    assert (true-transform(layers(M)))%p==0
                    add=0
                    for z,row in tab.items():
                        y=sum(t*br((10-z)*M+e) for e,t in row.items())
                        if z==8:
                            y+=4*br(2)*gauss(M-9,2)
                        T=br(u)*gauss(M+1,M-u-z+1)-br(M-u)*gauss(M+1,u-z+1)
                        add+=y*T
                    assert (true-transform(corrected(M))-add)%p==0
                tests+=1
    print(tests, 'extra modular comparisons of full formulas and direct multisets')


if __name__=='__main__':
    test()

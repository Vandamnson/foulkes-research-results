"""Resolve every binary layer. Use width two and two dual column variables."""
from diagonal import G, add, mul, hw, wedge, clean, divisor, product
from endpoints import CASES, shape
from functools import cache
assert __debug__


def conv(x,y):
    # Polynomials indexed from exponent zero, without recentering.
    if not x or not y:
        return ()
    out = [0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        if a:
            for j,b in enumerate(y):
                if b:
                    out[i+j] += a*b
    return tuple(out)


def place(target,x,sign=1,shift=0):
    for i,y in enumerate(x):
        if y:
            assert 0<=i+shift<len(target)
            target[i+shift] += sign*y


def binary(n,c,L,r,t):
    # The transverse diagram is (3^t,2^(r-t),1^(L-2-r)), t=0 or 1.
    # Relative to width 2, apply omega to the deficits. Their two
    # column sizes are H,K. A single positive variable suffices.
    assert 0<=t<=1 and n>=L
    p = L-2+r+t
    H,K = n-r-2,n-L
    size = n*c-p-4
    assert K<=H
    width = c-2
    @cache
    def sites(N,i,j):
        # Four possible subsets of the two negative column letters.
        # Singles alternate and the other two groups are symmetric.
        if min(i,j)<0:
            return ()
        pol = [0]*(N*width+i+j+1)
        for both in range(max(0,i+j-N),min(i,j)+1):
            left,right = i-both,j-both
            mark = left*(left-1)//2+right*(right-1)//2
            val = product(G(width,N-left-right-both),G(width+2,both),
                          wedge(width+1,left),wedge(width+1,right))
            place(pol,val,shift=mark)
        return tuple(pol)

    @cache
    def raw(I,J,T):
        if not T:
            return sites(n,I,J)
        # One occurrence of the positive letter. Its site can carry
        # either column letter and the other sites have no positive letter.
        ans = [0]*(n*width+I+J)
        for l in range(min(1,I)+1):
            for m in range(min(1,J)+1):
                place(ans,product(G(width-1+l+m,1),sites(n-1,I-l,J-m)))
        return tuple(ans)

    @cache
    def dual(I,J,T):
        # Invert (1+y)(1+xy) for both column variables y, with x
        # the binary second variable. Use triangular recurrence.
        if min(I,J)<0:
            return ()
        ans = list(raw(I,J,T))
        signs = [(1,),(1,1),(0,1)]
        for l in range(3):
            for h in range(3):
                if l+h:
                    place(ans,conv(conv(dual(I-l,J-h,T),signs[l]),signs[h]),-1)
        return tuple(ans)

    # The positive variable has the factors (1-w)(1-w/x) and
    # reciprocals 1/(1+w*y). For t=1 use x*w instead of w.
    ans = [0]*(size+2*t+1)
    for i,j,sgn in [(H,K,1),(H+1,K-1,-1)]:
        if j<0:
            continue
        place(ans,dual(i,j,t),sgn,t)
        if t:
            place(ans,conv((1,1),dual(i,j,0)),-sgn)
            place(ans,dual(i-1,j,0),-sgn,1)
            place(ans,dual(i,j-1,0),-sgn,1)
    # Weyl difference and dominant range B>=q, then restore strings.
    out = [0]*(size+1)
    for h in range(t,size//2+1):
        count = ans[h+t]-(ans[h+t-1] if h+t else 0)
        assert count>=0
        for i in range(h,size-h+1):
            out[i] += count
    return clean(out)


def verify(args):
    a,g,h,r,t = args
    b,L = a+g,a-h
    nu,lo,hi,old = shape(*args)
    p = sum(nu)
    @cache
    def K(n,c):
        return binary(n,c,L,r,t)
    @cache
    def Q(s,c):
        v = ()
        for j in range(s-L+1):
            v = add(v,mul(wedge(c,j),K(s-j,c)),(-1)**j)
        return clean(v)

    weights = [a*b-p-2*B for B in range(lo,hi+1)]
    checked = negative = layers = 0
    source = target = ()
    for s in range(L,b+1):
        u,k = a-s,b-s
        last = clean(mul(Q(s,a),G(a,k)))
        target = add(target,last)
        if u<0:
            test = hw(last)
            assert all(test.get(v,0)>=0 for v in weights)
            continue
        first = clean(mul(Q(s,b),G(b,u)))
        source = add(source,first)
        check_s = check_t = ()
        for i in range(k+1):
            Z = ()
            for l in range(i+1):
                Z = add(Z,mul(Q(s,a+k-l),divisor(s,i,u,k,l)),(-1)**(i-l))
            Z = clean(Z)
            x = clean(mul(Z,G(k+i,u-i))) if i<=u else ()
            y = clean(mul(Z,G(u+i,k-i)))
            check_s = add(check_s,x)
            check_t = add(check_t,y)
            if not i:
                assert x==y
                continue
            layers += 1
            radius = (u+i)*(k-i)
            for v,c in hw(Z).items():
                negative += int(c<0)
                if min(abs(v-w) for w in weights)<=radius:
                    assert c>=0
                    checked += 1
            diff = hw(add(y,x,-1))
            assert all(diff.get(w,0)>=0 for w in weights)
        assert first==clean(check_s) and last==clean(check_t)
    assert clean(source)==K(a,b)
    assert clean(target)==K(b,a)
    S,T = hw(source),hw(target)
    result = [(S.get(v,0),T.get(v,0)) for v in weights]
    assert all(0<=x<=y for x,y in result)
    return layers,checked,negative,result


if __name__=="__main__":
    from endpoints import ordinary
    count = 0
    print("a b layers window entries nonzero negative entries anywhere S_maxB T_maxB")
    for args in CASES:
        a,g,h,r,t = args
        nu,lo,hi,old = shape(*args)
        layers,checked,negative,result = verify(args)
        S,T = ordinary(a,a+g,nu),ordinary(a+g,a,nu)
        assert result==[(S[B],T[B]) for B in range(lo,hi+1)]
        print(a,a+g,layers,checked,negative,*result[-1],flush=True)
        count += 2*len(result)
    print("multiplicities matched to transposed extraction",count)

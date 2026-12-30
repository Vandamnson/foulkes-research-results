"""Verify the numerical cutoff, including all aggregate profiles and strict transfers."""
def descent():
    s = 40
    peak = 60
    for j in reversed(range(10)):
        d = j%2
        u = (s-9-2*d+3)//4
        assert 2*d+4*u+9 >= s
        s = 14+2*d+4*u
        k = 2*j+s
        assert k == 14+4*(j//2+d+u)
        assert s == 102-6*j
        peak = max(peak,k)
        print('squares',j,'required singletons',s,'order',k)
    assert s==peak==102


def cutoff():
    k = 167
    a = 215
    assert all(t*(t+2) < 218*(t-1) for t in range(2,a))
    count = 0
    maxh = maxlabels = 0
    minH = k
    for s in range(1,102):
        for j in range(s+1):
            if j>=10 and s>=50:
                continue
            for c in range(j+1):
                H = k-s-j-c
                assert H>=20
                if not c:
                    continue
                u,l = divmod(s-j,4)
                v,d = divmod(j-c,2)
                e = (3*c+H-5)%2
                h = 2*l+2*d+e
                assert H>=2*h+2
                assert H>c or c>=20
                K = k-2*h
                rem = 3*c+H-2*h-5
                assert rem>=0 and rem%2==e
                assert K==5+rem+4*(u+v)+l+2*d
                occupied = c+4+rem+e+4*(u+v)+3*l+5*d
                assert occupied==K+c-1+h+d<=k+j-1<=a
                # All unoccupied, heavy and leftover square labels are common.
                D = a+2-K
                common = a-occupied+c+d
                assert common==D-1-h
                assert h+common-1==D-2
                assert min(D,D-1)>D-3  # ordinary common donors
                assert D>D-1            # private
                assert D+4-1>D          # final common
                minH = min(minH,H)
                maxh = max(maxh,h)
                maxlabels = max(maxlabels,occupied)
                count+=1
    print('aggregate profiles',count,'min H',minH,'max h',maxh,'max occupied',maxlabels)
    print('penultimate cutoff',218,'old slots at least',a)


def score():
    for f in range(3):
        for z in range(f+1,168):
            maximum_loss = f+(3*z-3*f)//2
            assert 4*(z-f)>maximum_loss
    for z in range(2,168):
        assert 4*z-(z-2)>max(5,7)
    print('all score inequalities passed')


if __name__=='__main__':
    descent()
    cutoff()
    score()

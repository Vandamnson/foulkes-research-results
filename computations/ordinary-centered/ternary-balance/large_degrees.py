"""Check Sections 3-4 at the level of counts, allowing independent mark choices."""
from itertools import product


states=set()
moves=set()
for s in range(3):
    for ones,twos in product(range(20), repeat=2):
        if s==2 and ones<3:
            continue
        if 2*ones+twos < 12+3*s:
            continue
        q=min(ones,s+2)
        l=s+3-q
        if twos<l:
            assert q==s+2 and twos==0
            l=0
        g=4+s-q-l
        assert g in (1,2)
        assert g+l>=2 and q+l+g==4+s
        states.add((s,q,l,g))
for s,q,l,g in sorted(states):
    kinds=("external","one","two","large","other")
    for index,w in enumerate(kinds):
        caps=(q-(w=="one"),l-(w=="two"),g-(w=="large"))
        for x,y,z in product(*(range(b+1) for b in caps)):
            if w in kinds[:3] and x+y+z<4-index:
                continue
            new=s+(w=="external")-x
            if new<0:
                continue
            singles=q-x-int(w=="one")+y
            assert new<=2 and (new<2 or singles>=3)
            moves.add((s,q,l,g,w,x,y,z,new,singles))
print("donor states",sorted(states))
print("allowed count moves",len(moves))
for s in range(3):
    print("excess",s,"possible next counts",sorted({(j,n) for i,*_,j,n in moves if i==s}))

# Verify the deliberately loose coefficient in the squared-degree bound.
count=0
for H in range(1,301):
    for total in range(4*H,15*H+1):
        for d in (5,7,9,13,H+4):
            if total<4*(H-1)+d:
                continue
            gain=2*(total-d)+H-1+16-d*d
            assert gain<=31*H+16-d*d
            count+=1
print("heavy square bounds",count)
assert (3+5,3+5+3+20)==(8,31)

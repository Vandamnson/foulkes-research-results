"""True small multiplicities via independent cycle traces and weight extraction."""
from collections import Counter
from groups import parts
from full import ordinary
from comparison import direct
assert __debug__


def main():
    data=Counter()
    example=None
    count=0
    for a,b in ((4,5),(4,6),(5,6),(5,7),(6,7),(6,8)):
        for p in range(a,2*a+4):
            for nu in parts(p):
                if len(nu)!=2 or nu[-1]<2:
                    continue
                ends=[nu[0], (a*b-p)//2]
                for B in sorted(set(ends+[(ends[0]+ends[1])//2])):
                    A=a*b-p-B
                    if not A>=B>=nu[0]:
                        continue
                    lam=(A,B)+nu
                    S,T=[direct(n,d,lam) for n,d in ((a,b),(b,a))]
                    for n,d,value in ((a,b,S),(b,a,T)):
                        row=ordinary(n,d,nu)
                        assert row[B]-row[B-1]==value
                    assert T>=S>=0
                    k="at least 2a" if p>=2*a else "below 2a"
                    data[k,"inputs"]+=1
                    data[k,"strict"]+=T>S
                    data[k,"positive source"]+=S>0
                    if p>=2*a and S>0 and T>S and not example:
                        example=(a,b,lam,S,T)
                    count+=1
    assert example
    print("inputs",count,"independent multiplicity checks",2*count)
    for key,v in sorted(data.items()):
        print(*key,v)
    print("example a b diagram source target",example)


if __name__=="__main__":
    main()

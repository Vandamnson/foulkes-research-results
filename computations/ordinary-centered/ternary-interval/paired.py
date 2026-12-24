"""Extract both endpoints with fixed column weights and the growing deficit."""
from collections import Counter
from interval import answer, reference, sites
assert __debug__


def main():
    count=Counter()
    shapes=set()
    for a,b in ((4,5),(4,6),(5,6),(5,7)):
        sample=0
        for rows in ((2,),(3,),(4,),(3,2),(3,3),(4,1),(4,2),(4,3),(4,4)):
            if len(rows)>a-3:
                continue
            for c in range(3):
                for m in range(2,4):
                    if rows[0]<c+m:
                        continue
                    for q in (rows[0],rows[0]+1):
                        for B in range(q,q+3):
                            tail=(B,q)+rows
                            vals=[]
                            data=[]
                            for n,f in ((a,b),(a+1,a),(b,a)):
                                A=n*f-sum(tail)
                                if A<B:
                                    break
                                lam=(A,)+tail
                                value=reference(lam,n,f)
                                vals.append(value)
                                if len(vals)<=2:
                                    got,h,p,r=answer(lam,n,f,c,m)
                                    assert got==value
                                    data.append((h,p,r))
                            if len(vals)<3:
                                continue
                            assert data[1][:2]==data[0][:2]
                            assert data[1][2]==((c,) if c else ())+data[0][2]
                            assert vals[2]>=max(vals[:2])
                            sample+=1
                            count["paths"]+=1
                            count["positive original"]+=vals[0]>0
                            count["base zero"]+=c==0
                            count["growing deficit"]+=c>0
                            count["drop two"]+=b-a==2
                            count["strict first step"]+=vals[1]>vals[0]
                            count["equal first step"]+=vals[1]==vals[0]
                            count["decreasing first step"]+=vals[1]<vals[0]
                            count["strict final comparison"]+=vals[2]>vals[0]
                            shapes.add((a,b,tail))
        print("a b",a,b,"representations",sample)
        sites.cache_clear()
    count["distinct (a,b,tail)"]=len(shapes)
    for k,v in sorted(count.items()):
        print(k,v)
    assert count["positive original"] and count["growing deficit"] and count["base zero"]


if __name__=="__main__":
    main()

"""Check bidegrees of the entries used in the simultaneous coefficient test."""
from itertools import product
assert __debug__


def catalogue(d):
    rows={}
    def record(j,s,t,name):
        key=(j,s,t)
        assert s>=2 and t>=2 and key not in rows,(key,rows.get(key),name)
        rows[key]=name
        # A possible shifted source entry at this key would have
        # both s,t >= 13 and core degree at least d-1.
        core=d+1+t-s-j
        assert core>=0 and (min(s,t)<13 or core<d-1),key
    for i in range(1,3*d+1):
        t=100+4*i
        if i<=2*d:
            record(2,3,t,'kill untouched')
            record(1,3,t-1,'kill contraction')
            record(1,3,t,'H output')
        else:
            record(0,4,t,'retain exterior')
    for j in (5,6):
        record(2,j,j+1,'kill V')
        record(1,j,j,'V output')
        # H outputs on these slots are allowed below the diagonal block.
        record(1,j,j+1,'off diagonal')
    for j in (7,8):
        record(0,j+1,j,'kill U')
        record(1,j,j,'U output')
    for j in (3,4,9,10,11):
        record(1,j,j,'degree d')
    for r in range(d):
        record(1,d+12-r,12,'residue')
    frame=[3]+[13+i for i in range(2,d)]
    adj=[5,6] if d==2 else list(range(20*d+1,21*d+1))
    assert len(frame)==d-1 and len(adj)==d
    for t in frame+adj:
        record(1,d+t-1,t,'M')
    for t in range(100*d+1,130*d+1):
        record(1,d+t,t,'L')
    for i in range(8*d):
        # All sum residues can be reached with the last pair.
        T=120*d+1
        K=T+1+(i-2*T-1)%(8*d)
        assert T<K<=130*d and (T+K)%(8*d)==i
    return len(rows)


def residual(d):
    decoded={}
    for t in range(1,17):
        for s in (range(t+2) if t>1 else [2]):
            for i,j in product(range(min(s,1)+1),range(2)):
                for a,b in product(range(s-i+1),range(t-j+1)):
                    h,k=s-i-a,t-j-b
                    # The common test puts 00 into z1 and 11 into z2.
                    mask=(1-j)+2*i
                    raw=mask,h+13,k+13,a,b
                    assert d+1+(k+13+b)-(h+13+a)-mask.bit_count()==d+t-s
                    assert (1+mask.bit_count())%2==(i+j)%2
                    assert raw not in decoded
                    decoded[raw]=i,j,h,k,a,b
    return len(decoded)


if __name__=='__main__':
    print("decoded tuples",residual(2))
    for d in (2,3,4,7,12,41,130):
        print("d",d,"separate marker coordinates",catalogue(d))

"""Exercise Sections 4-7 on synthetic profiles, with rescaled cutoffs.

The tests check accounting and reversibility. The starting multisets
need not carry a particular highest weight.
"""
from collections import Counter
from random import Random

rng = Random(887663)


def ceildiv(n,d):
    return -((-n)//d)


def mass(x):
    return sum(k*v for k,v in x.items())


def drop(x,d):
    assert x[d]>0
    x[d] -= 1
    if x[d]==0:
        del x[d]


def lift(low,q,s,t,g):
    w = low.copy()
    retained = []
    determinants = []
    for d in range(s-g,s):
        count = w.pop(d,0)
        m = min(count,max(0,d+1-s+t))
        retained += [d]*m
        w[d+1] += count-m
        determinants.append(q-count+m)
    return retained,determinants,w[s]


def simulate(trial):
    V,c,R = 10**9,10**4,72
    a = 1100*V+trial%2
    s = rng.choice((10,21,V//97))
    q = a+s
    t = rng.randint(1,8)
    g = 1 if trial%6==0 else rng.randint(1,10)
    x = Counter()
    if trial%6:
        x.update(rng.choices((10*V,11*V,24*V,q,q-1), k=rng.randint(0,4)))
        if trial%3==2:
            # An old donor, with most old sites at the minimum.
            x[q] += 1
            if g<=t:
                x[s-g] += a-rng.choice((4*V,9*V,100*V))
        elif trial%3==1:
            x[s-1] += a-rng.choice((2*V,11*V,400*V))
            x[q] += 1
    x.update(s+z for z in rng.choices((0,1,2,3,c,2*c,V,4*V,9*V),k=80))
    for d in range(s-g,s):
        x[d] += rng.randint(0,3)
    if s>2*c:
        x[s-1] += 1
    x[s] += a-1-sum(x.values())
    x = +x
    initial = Counter({d:x[d] for d in range(s-g,s+1)})
    marks,dets,ground = lift(initial,q,s,t,g)
    assert len(marks)<=t*(t+1)//2
    assert all(v>=q-a//2 for v in dets[:max(0,g-t)])
    w = Counter({d:n for d,n in x.items() if d>s})
    w[s] = ground
    assert mass(w)+sum(marks)+sum(dets)==mass(x)+g*q
    old = []
    for d in sorted(w,reverse=True):
        if d>=10*V:
            old += [d]*w.pop(d)
    donors = sorted(old+[d for d in dets if d>=10*V],reverse=True)
    H = len(donors)
    assert H>=1 and donors[0]>=1000*V
    mandatory = marks+[d for d in dets if d<10*V]
    assert len(mandatory)<R
    larger = [ceildiv(v-4*V,2*V) for v in donors[2:]]
    P = R*H
    needed = P-len(mandatory)+sum(larger)+int(H==1)
    selected = []
    for d in sorted(list(w)):
        if d>s+c or w[d]<12:
            continue
        for _ in range(min(needed-len(selected),w[d])):
            drop(w,d)
            selected.append(d)
        if len(selected)==needed:
            break
    assert len(selected)==needed
    receivers = mandatory+selected[:P-len(mandatory)+sum(larger)]
    if H==1:
        donors.append(selected[-1])
    second = H>=2 and 2*donors[1]>=donors[0]
    pay = int(second)
    paid = donors.copy()
    degrees, leftovers, increments = [],[],[]

    def send(k,lo,hi,last=False):
        d = receivers[len(degrees)]
        for _ in range(1000):
            u = rng.randint(lo,hi)
            y,z = d+u,paid[k]-u
            if not w[y] and (not last or (not w[z] and z!=y)):
                break
        else:
            raise AssertionError('no available increment')
        assert z>=y and s+c//2<=y<11*V
        increments.append(u)
        degrees.append(y)
        w[y] += 1
        paid[k] = z
        if last:
            assert 350*V<=100*z<=425*V
            leftovers.append(z)
            w[z] += 1

    for i in range(P):
        k = i//R
        send(pay if k<2 else k,c,2*c)
    for i,r in enumerate(larger,2):
        lo = ceildiv(4*(donors[i]-4*V)-V,4*r)
        hi = (4*(donors[i]-4*V)+V)//(4*r)
        for j in range(r):
            send(i,lo,hi,j==r-1)
    M = paid[0]+paid[1]
    assert 900*V<=M<=2*q and abs(paid[0]-paid[1])>=c
    assert min(w)>=s and max(w)<11*V
    assert sum(w.values())==a+g-3 and mass(w)+M==mass(x)+g*q
    assert len(set(degrees+leftovers))==P+sum(larger)+len(larger)

    # Reverse from w and the data specified in the proof.
    recovered = w.copy()
    for d in degrees+leftovers:
        drop(recovered,d)
    recovered.update(old)
    recovered.update(selected)
    retained,determinants,bottom = lift(initial,q,s,t,g)
    assert recovered[s]==bottom
    del recovered[s]
    recovered.update(initial)
    assert +recovered==x
    all_selected = sorted(Counter(selected).elements())
    start = retained+[d for d in determinants if d<10*V]+all_selected
    assert [y-x0 for y,x0 in zip(degrees,start)]==increments
    return H,second,len(degrees),len(mandatory)


def main():
    counts = Counter()
    for trial in range(360):
        H,second,size,required = simulate(trial)
        counts['profiles'] += 1
        counts['receivers'] += size
        counts['mandatory'] += required
        counts['one donor' if H==1 else 'second pays' if second else 'first of two pays'] += 1
    assert min(counts.get(k,0) for k in ('one donor','second pays','first of two pays'))>0
    print(dict(sorted(counts.items())))


if __name__=='__main__':
    main()

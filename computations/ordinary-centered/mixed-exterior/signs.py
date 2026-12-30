"""Vary even omission sizes in the one-marker signs of Rank.md."""
from random import Random

assert __debug__
count=0

def inv(word):
    return sum(x>y for i,x in enumerate(word) for y in word[i+1:])%2

def ratio(q,w,I,C):
    omit={x:i for i,A in enumerate(C) for x in A}
    p=w*sum(I)
    slots=[]
    for x in range(q):
        absent=None if x in I else omit.get(x,w)
        if absent is not None:
            p+=absent
        slots.extend(i for i in range(w+1) if i!=absent)
    p+=inv(slots)
    p+=inv(sum(C,[])+I)
    for A in C:
        p+=inv([x for x in range(q) if x not in A]+A)
    return p%2

rng=Random(20261230)
for q in range(7,26):
    for w in range(1,5):
        for d in range(0,min(6,q-2*w)):
            signs={}
            for _ in range(100):
                arr=rng.sample(range(q),q)
                I=sorted(arr[:d])
                v=d
                C=[]
                for i in range(w):
                    size=2*rng.randint(1,(q-v-1-2*(w-1-i))//2)
                    C.append(sorted(arr[v:v+size]))
                    v+=size
                p=ratio(q,w,I,C)
                key=tuple(map(len,C))
                if signs and p!=next(iter(signs.values())):
                    print(q,w,d,key,p,signs)
                    raise AssertionError('inconsistent signs')
                signs[key]=p
                count+=1
print("Mixed exterior signs",count)

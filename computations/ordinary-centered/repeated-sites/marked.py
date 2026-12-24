"""Recovering the initial rows and a marked pair at separate levels."""
from collections import Counter
from functools import cache
from groups import parts, chi
from polarization import pieri, product_schur
assert __debug__


def remove_two(shape):
    for p in parts(sum(shape)-2):
        q=p+(0,)*(len(shape)-len(p))
        if len(p)<=len(shape) and all(x>=y>=z for x,y,z in zip(shape,q,shape[1:]+(0,))):
            yield p


@cache
def levels(t,copies,J):
    # All distinct size/level multiplicity profiles, one entry per level.
    if not copies:
        return [()] if not t else []
    return [(z,)+rest for u in range(t+1) for z in parts(u,J)
            for rest in levels(t-u,copies-1,J)]


def main():
    seen=Counter()
    for gamma_size in range(2,8):
        for gamma in parts(gamma_size):
            if len(gamma)>2:
                continue
            for front in ((),(gamma[0],),(gamma[0]+1,),(gamma[0]+5,)):
                if front and front[0]<2:
                    continue
                beta=gamma if front else None
                if not front:
                    for nu in parts(gamma_size+2):
                        if len(nu)>3 or gamma not in set(remove_two(nu)):
                            continue
                        assert chi(nu,(1,)*sum(nu))<=sum(nu)*(sum(nu)-1)*chi(gamma,(1,)*sum(gamma))
                        check(nu,gamma,front,seen)
                else:
                    check(front+beta,gamma,front,seen)
    for key,v in sorted(seen.items()):
        print(key,v)
    assert seen["splits"] and seen["strict"]


def check(nu,gamma,front,seen):
    J=max(4,gamma[0]+2)
    length=sum(front)-2 if front else 0
    extra=(J,)*(length//J)+((length%J,) if length%J else ())
    for P in (1,2):
        seen_codes=set()
        for input_profile in levels(sum(gamma),P,J):
            k=sum(map(len,input_profile))
            if k+len(extra)+1>J:
                continue
            groups=tuple((d,n) for profile in input_profile for d,n in Counter(profile).items())
            source=product_schur(3,groups)[gamma+(0,)*(3-len(gamma))]
            if not source:
                continue
            marked=pieri(3,groups,(2,)+extra)[nu+(0,)*(3-len(nu))]
            assert marked>=source
            code=input_profile+tuple((d,) for d in extra)
            assert code not in seen_codes and code[:P]==input_profile
            seen_codes.add(code)
            seen["level assignments"]+=1
            seen["strict"]+=marked>source
            seen["splits"]+=len(extra)>=2
            seen["no initial row"]+=not front
            seen["old sum"]+=source
            seen["new sum"]+=marked


if __name__=="__main__":
    main()

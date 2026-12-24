"""Compare products before deleting and after restoring the distinguished columns."""
from collections import Counter
from attach import lr,parts,exterior,inside,transpose,mult
from filling import fill
assert __debug__


def main():
    seen=Counter()
    best=None
    cases=((2,1),(3,1),(3,2),(4,2),(4,1),(4,1,1),(4,2,1),(5,2),(5,2,1),
           (3,3),(2,2,1),(3,2,2))
    for b in cases:
        g=max(0,2*b[0]-sum(b))
        core=[b[0]-g]+list(b[1:])
        odd=sum(core)%2
        if odd:
            core[-1]-=1
        code=fill(tuple(core))
        marked=tuple((len(A),m) for A,m in code.items())+((1,1),)*odd
        assert sum(m for i,m in marked)+g<=max(b[0],sum(b)/2)+1
        assert mult(transpose((b[0]-g,)+b[1:]),marked)>0
        for reserve in {((2,1),)*g,((2,g),) if g else (),
                        ((3,1),)+((2,1),)*(g-1) if g else ()}:
            small=tuple((i-1,n) for i,n in reserve)
            t=sum(i*m for i,m in small)
            for q in range(t+2,min(16-sum(b),t+7)):
                test=((2,1),)+((1,1),)*(q-t-2)
                for B in parts(q,b[-1]):
                    nu=transpose(b+B)
                    actual=mult(nu,tuple(sorted(reserve+marked+test)))
                    contribution=0
                    for A in parts(t,g):
                        if not inside(A,B):
                            continue
                        n=exterior(transpose(A),small)
                        if not n:
                            continue
                        for D in parts(q-t,b[-1]):
                            if not inside(D,B):
                                continue
                            contribution+=n*mult(transpose(D),test)*lr(A,D,B)
                    # Even when many (A,D) contribute, their submodules
                    # arise from direct summands and therefore add.
                    assert actual>=contribution,(b,B,reserve,actual,contribution)
                    seen["full product comparisons"]+=1
                    seen["positive residual contributions"]+=contribution>0
                    seen["positive and strictly larger"]+=0<contribution<actual
                    seen["positive with a reservation"]+=contribution>0 and g>0
                    seen["positive odd totals"]+=contribution>0 and odd
                    if contribution:
                        case=(contribution,actual,b,B,reserve,nu)
                        best=max(best,case) if best else case
    for k,v in sorted(seen.items()):
        print(k,v)
    print("residual contribution, actual, b, B, reserved groups, shape",best)
    assert seen["positive with a reservation"] and seen["positive odd totals"]


if __name__=="__main__":
    main()

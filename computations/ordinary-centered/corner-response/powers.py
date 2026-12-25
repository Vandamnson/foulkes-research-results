"""Strict exponent comparisons with exact rational numbers for all three choices."""
from fractions import Fraction as Q
assert __debug__

s=Q(1,10**7)
eta=s/10**22
u=100*s
k=20*s
tau=Q(6,5)*s
groups=2*s
for i in (6,12,18):
    d=s/10**i
    checks={
        "cut":[eta,s/5-eta,1-s-tau-Q(81,100),1-s-tau-groups,100*d-eta,
               100000*d-90000*d,s-90000*d,70000*d-69000*d-6*d,69000*d-310*d,
               50*d-eta,17000*d-50*d,8000*d-50*d,1-Q(81,100)-23000*d-tau],
        "patterns":[Q(4,1000)-k,Q(7,1000)-Q(4,1000),Q(1,100)-Q(7,1000),
                    Q(4,100)-Q(1,100),Q(10,100)-Q(8,100)-10*s,
                    Q(2,100)-Q(1,100)-20400*d,6*s-(4*s+tau),
                    2*s-1002*d-Q(19,10)*s,17*s/10-tau,
                    Q(1,10)-tau,Q(8,100)-6*s],
        "strips":[1-3*s-500*d-tau,50000*d-23000*d,
                  s-23000*d,1-s-tau,k-tau-16*s,7*s-5*s,16*s-8*s],
        "gamma":[1-50*d-(1-100*d),1000*d-150*d,190*d-150*d,
                 1-150*d-Q(8,10),1-150*d-12*s,
                 2*10000*d-2*1100*d-2*d-17000*d,15000*d-2*d-14000*d,
                 14000*d-2*d-10000*d,Q(2,5)*(1-d)-13*s,1-200*d-13*s,
                 50*s-101*d-tau,10*s-groups-101*d-tau,5*s-100*d-tau],
        "tail":[100*d-10*d,4000*d-100*d,s-23000*d-100*d,
                50000*d-23000*d-50*d,s-1000*d-d-100*d,
                k-tau-17*s,17*s-Q(33,2)*s,Q(33,2)*s-8*groups],
        "sign":[190*u-23*s,1-8*s-80*u-310*u,Q(7,100)-310*u,
                Q(9,100)-Q(8,100)-10*s,Q(9,20)-8*s-Q(2,5),
                1-8*s-8*groups,Q(1,5)-8*s-310*u,50*u-18*s-groups,
                60*u-50*u-Q(3,2)*groups,Q(2,5)-60*u-4*groups,
                Q(1,5)-10*s-Q(3,2)*groups,Q(2,5)-45*u,45*u-20*s],
        "ratio":[Q(3,4)-Q(1,2),Q(15,16)-Q(1,2),Q(1000,30)-30,1-2*groups]
    }
    for name,values in checks.items():
        assert min(values)>0,(name,values)
    print("d = sigma/10^"+str(i),*(f"{name} {len(v)}" for name,v in checks.items()),
          "total",sum(map(len,checks.values())))

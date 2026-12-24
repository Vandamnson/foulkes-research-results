"""Check numerical exponent comparisons, without assuming a value of a.
Linear expressions are in powers of a, a^delta and N. Dividing their
logs by delta*log(a) gives the variables x=1/delta and y=(log N)/(delta*log a)=10^-9.
This checks arithmetic only. It cannot establish the analytic estimates.
"""
from fractions import Fraction as Q
assert __debug__


def ledger():
    x0=100000
    ymax=Q(1,10**9)
    margins={}

    def dominated(group,name,a=0,h=0,n=0):
        # Check a^a (a^delta)^h N^n tends to zero at the largest possible exponent.
        assert a<=0
        q=a*x0+h
        p=q+n*ymax
        assert p<0,(group,name,q,p)
        margins.setdefault(group,[]).append((name,-p))

    f=dominated
    f("cut","U at least N^10^7",-1,1,10**7)
    f("cut","D below a divided by polylogs",0,-1,2)
    f("cut","small positive column toggle",0,Q(-1,2),5)
    f("cut","dropped scalar budgets",0,-1,1)
    f("cut","moved column heights",-1,1,3)
    f("cut","all large bits matched",0,Q(-1,4),1)
    f("transform","analytic Taylor tail",0,0,10+6-500)
    f("transform","Vandermonde distortion",0,0,2000+3-4000)
    f("transform","full width and height gap",0,0,2-6)
    f("transform","J squared over U",-1,1,20000+10**6)
    f("transform","global error against mixed order",0,0,1000+1-2000)
    f("transform","resolvent telescoping",0,0,12+2-10000)
    f("transform","factor per derivative order",-1,1,4*3000+2*3000+8000+10**6)
    f("small diagrams","site inverse ratio",0,-1,2*250000+2*12+2)
    f("small diagrams","relative mixed sum",0,0,14000+2-250000+10**5)
    f("small diagrams","repeated labels",-1,1,2+2*14000+10**5)
    f("small diagrams","contraction",0,-2,6+10**5)
    f("small diagrams","cap absorption",0,-1,40)
    f("small diagrams","interpolation radius",Q(-1,5),0,31)
    f("small diagrams","log derivative with large price",0,Q(-3,4),40+3*21+4-150)
    f("stationarity","weak curvature",0,Q(-1,4),150+100)
    f("stationarity","strong curvature",0,Q(-3,4),150+100)
    f("stationarity","global log envelope",0,-1,40+120)
    f("stationarity","absorbed gradient",0,Q(-1,4),410+110)
    f("stationarity","minimum inside local ball",0,Q(-1,8),40)
    f("stationarity","cost at long transposition",0,Q(-1,4),150+150)
    f("stationarity","nonclose quadratic term",Q(-1,100),0,160)
    f("stationarity","close movement to cube",Q(-1,20),1,120)
    f("stationarity","localizing polynomial",Q(-7,100),14,0)
    f("stationarity","replacement outside", -1,9+14,100)
    f("stationarity","replacement error beats chosen list",0,-6,7)
    f("alternation","Gaussian tail beats polynomial",Q(-1,5),15,110)
    f("alternation","Gaussian cost times rank",0,-3,281)
    f("alternation","nested rectangles",0,-2,Q(3,2))
    f("alternation","relative Vandermonde",Q(-2,5)+Q(1,8),6,4)
    f("alternation","Taylor remainder",Q(-1,5)+Q(1,8),0,170)
    f("alternation","displacement of chosen list",-1,1,8+110)
    print("domain x >=",x0,"and y =",ymax)
    for g,vals in margins.items():
        print(g,len(vals),"strict comparisons")
    print("total",sum(map(len,margins.values())))
    C=10**13
    sigma,rho=Q(1,10),Q(1,4)
    rank=sigma/C*rho/10**5
    assert rank==Q(1,4*10**19)
    assert sigma/C/3/C*rho/10**5==rank/(3*C)
    assert Q(3,4000)>Q(1,10**5)
    assert 3*Q(7,10)>2  # (rho log N)^3 versus Lambda^2 times logs
    assert Q(1,4)>Q(1,5)
    # Entropy H(3/4)>1, since exp(1)<3 and (7/4)^7/(3/4)^3 > 3^4.
    assert Q(7,4)**7/Q(3,4)**3>3**4
    assert Q(3,10)>Q(1,4)>2*Q(1,10)
    assert 1-Q(1,4)>Q(2,3)
    print("square exponent",rank,"and rank exponent with arbitrary gap and base",rank/(3*C))


if __name__=="__main__":
    ledger()

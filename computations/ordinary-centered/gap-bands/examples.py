"""The large family arithmetically, plus actual small plethysms.
Smaller examples retain the same determinant construction. They do
not satisfy the two numerical hypotheses of the large theorem.
"""
from pathlib import Path
from runpy import run_path
assert __debug__
root=Path(__file__).resolve().parents[1]
pleth=run_path(str(root/'linear-output'/'characters.py'))['pleth']
rows=run_path(str(root/'two-column-tails'/'rows.py'))


def strict(n):
    a=2**127*n
    b=2*a
    h=a-a//2**51
    v=2*n
    m=v+v*(b-v)
    d=m+(h-2)*v
    P=(m-v)//(a//8+1-v)
    assert 2*v<h and v%2==(b-v)%2==0
    assert a*b-d>=m>b>a and 0<P<h-1
    assert d==v*(h-1+b-v)
    assert 2**123*d<=a*a and 2**120*P<=a and 2**50*(a-h+2)<=a
    print('n',n,'height defect',a-h,'P',P,'simultaneous cap sites',v)


def ordinary(a,h):
    b=2*a
    v=2
    m=v+v*(b-v)
    tail=(m,)+(v,)*(h-2)
    def mult(n,t):
        top=n*t-sum(tail)
        if top<m:
            return 0
        return pleth(n,t,(top,)+tail,0)
    S=mult(a,b)
    T=mult(b,a)
    C=S-mult(a,b-1)
    K=T-mult(b-1,a)
    # Full Newton extraction and two independent orientations of
    # the two-column-tail difference.
    for name in ('original','reflected'):
        delta=rows['evaluate'](rows[name],a,b,h-2,h-2)
        assert delta[m]==T-S
    assert T>S>=C>0 and K>=0
    print('scaled ordinary test: a',a,'h',h,'b',b,'S T',S,T,'C K',C,K)


if __name__=='__main__':
    for n in (1,3,100,2**20,10**30):
        strict(n)
    for a,h in [(5,4),(6,4),(6,5),(7,5),(7,6),(8,6)]:
        ordinary(a,h)

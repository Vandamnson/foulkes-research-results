"""An identity in Q(q,A,B,Z), A=q^a, B=q^b, Z=q^j."""
from sympy import cancel, symbols
q,A,B,Z=symbols('q A B Z', nonzero=True)
def Q(u):return (1-u)/(1-q)
def ratio(z):
    return q/z*Q(A*B/z)*Q(z)/(Q(q*A/z)*Q(q*B/z))
def g(z):
    return Q(z)*Q(A/z)*Q(B/z)/(Q(A)*Q(B))
h=ratio(Z)
e=Q(Z)/Z+q/Z*Q(Z/q**2)*h
difference=e-g(Z)-(1+1/q)*h*g(Z/q)-h*ratio(Z/q)*g(Z/q**2)/q
assert cancel(difference)==0
print('The general tail recurrence holds identically in Q(q,A,B,Z).')

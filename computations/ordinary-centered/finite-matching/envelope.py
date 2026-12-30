"""Track the exponents of Section 9 using integer arithmetic on exponents."""
# Addition of at most twelve estimates costs at most one exponent of P or W.
# This uses P >= 13 and W = P^10000 q. Multiplication adds exponents.
def add(*args):
    assert 1 <= len(args) <= 12
    return max(args) + 1


def mult(c, power):
    return add(*([power]*c))


# First use P as base. Track the exponent of q separately (at most one).
data = 10*4*45
assert data <= 2000
data = 2000
Z = mult(2, 3+2*data)
principal = add(mult(3,Z), 3, 0, 2)+1
assert principal <= 4010
A0 = add(4010, mult(6,1), mult(4,0))
assert A0 <= 4012
f = add(mult(2, mult(4,2+4012)), 1, 2, 4010)
assert f <= 4017
ZB = mult(2, 3+4017+2*data)
B = add(mult(3,ZB), 3+4017, 0)+1
assert B <= 8100
print('powers of P for data, principal, A0, f, B', data,principal,A0,f,B)

# Change to W as base. All the preceding costs are bounded by W.
g = q = n = principal = H = 1


def radical(d):
    # j <= 30, including the variable in the Rabinowitsch equation.
    return add(d,d,0,0) * 2**32


t = radical(add(n,0,0,0,0))
T = add(0, 29*add(n,0)+t)
J = q+T
L = add(q, q+add(J,J,g))
h = add(principal,L+n,g,g,0,0)
R = q+add(g,g+h)
occupied = add(principal,L+n,R+H,g+h,g+h,mult(6,q))
assert T <= 2**36 and J <= 2**37 and L <= 2**38
assert R <= 2**39 and occupied <= 2**40
# The last call handles degree at most 2^40 in the exponent of W.
last_t = radical(2**40)
assert 7**29 < 13**10000
new_q = add(0, 1+last_t)
assert add(mult(6,new_q),occupied) <= 2**80
print('powers of W for T, J, L, h, R, occupied, next q', T,J,L,h,R,occupied,new_q)

p = 0
for i in range(1, 8):
    p = (10000+p)*2**80
    assert p == 10000*sum(2**(80*j) for j in range(1,i+1))
    print('iteration', i, 'exponent less than 2 to power', p.bit_length())
assert p < 2**575
assert 8*2**575 == 2**578
print('final row exponent 2^578')

# Verify the scalar slack used in passing to the bounded matching theorem.
for g in range(3, 5001):
    G = g+1
    for m in [1,2,3,g,3*g,G*G,2**256]:
        M = Q = 2*G
        S = 4*(3*Q+G)+4*M+g+2
        assert S <= 40*G
        J = g*m*G + M
        assert J <= 2*m*G**2
        step = (7*G+1)*2*m*G**2+40*G+m*g+3*g+4+M
        assert step <= 30*m*G**3
        T = (m+5)*M+m*30*m*G**3
        assert T <= 40*m*m*G**3
        D = 8*g*(3*g+M)+6*g+G*(Q+1)+2*m+M+4*M
        assert D <= 60*G**2+2*m
        upper = 80*m**3*G**3*(60*G**2+2*m)+M+100*G+3
        assert upper <= 10000*m**3*G**3*(G**2+m)
        if m >= max(20000,G**2):
            assert 10000*m**3*G**3*(G**2+m) <= m**8
print('bounded matching parameter comparisons', 4998*7)

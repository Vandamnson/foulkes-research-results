"""Sparse integer polynomials and the seven target generators."""
from collections import Counter, defaultdict


class Poly(dict):
    def __init__(self, a=0):
        if isinstance(a, int):
            a = {(): a}
        super().__init__((s, x) for s, x in a.items() if x)

    def __add__(self, other):
        t = Counter(self)
        t.update(Poly(other))
        return Poly(t)

    __radd__ = __add__

    def __neg__(self):
        return Poly({s: -x for s, x in self.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        p = self
        q = Poly(other)
        t = defaultdict(int)
        for s, x in p.items():
            for u, y in q.items():
                t[tuple(sorted(s+u))] += x*y
        return Poly(t)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n >= 0
        if n == 0:
            return Poly(1)
        if n == 1:
            return self
        p = self**(n//2)
        return p*p if n % 2 == 0 else self*(p*p)

    def diff(self, v):
        t = {}
        for s, x in self.items():
            if v in s:
                i = s.index(v)
                t[s[:i]+s[i+1:]] = x*s.count(v)
        return Poly(t)

    def degree(self):
        return max(map(len, self), default=-1)

    def sub(self, vals):
        ans = Poly()
        for s, x in self.items():
            term = Poly(x)
            for i in s:
                term *= vals[i]
            ans += term
        return ans


def variables(count):
    return [Poly({(i,):1}) for i in range(count)]


def test():
    u, w, t, v, z, l = variables(6)
    J = v**2+4*u**3
    H = w*v-u*z
    P = u*t-w**2
    R = 2*u*P+v*l-z**2
    S = v*P-2*(u*u*l-2*u*w*z+v*w*w)
    x, y, a, b, c, d, e, f = variables(8)
    raw = [a-x**2, b-x*y, c-y**2, d-3*x*a+2*x**3,
           e-y*a-2*x*b+2*x**2*y, f-x*c-2*y*b+2*x*y**2]
    weights = [(2,0),(1,1),(0,2),(3,0),(2,1),(1,2)]
    data = [('u',u,2,(2,0),1), ('v',v,3,(3,0),1), ('J',J,4,(6,0),3),
            ('H',H,3,(4,1),2), ('P',P,3,(2,2),2), ('R',R,4,(4,2),3),
            ('S',S,5,(5,2),3)]
    for name, pol, sites, weight, order in data:
        assert pol and pol.degree() == order
        assert pol.sub(raw).degree() == sites
        assert not (u*pol.diff(1)+2*w*pol.diff(2)+v*pol.diff(4)+2*z*pol.diff(5))
        for mon in pol:
            assert tuple(sum(weights[i][j] for i in mon) for j in range(2)) == weight
        print(name, 'weight', weight, 'sites', sites, 'order', order)


if __name__ == '__main__':
    test()

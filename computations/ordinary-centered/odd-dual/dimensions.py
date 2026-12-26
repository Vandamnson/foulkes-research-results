"""Pivot room, gain exponents and absolute degree accounting."""
from math import comb
from random import Random


def dims(t, e):
    return tuple(comb(2*t+e+j-1, t-1) for j in (-2, -1, 0, 1))


def fixed(e, t, f):
    g = f-t
    G, P, A, Q = dims(f, e)
    b, p, a, q = dims(t, e)
    assert G-b >= f+1 and P >= 3*p and Q >= 3*q and A >= 3*a
    assert A-g >= a
    kset = {3, p, (p+3)//2}
    hset = {0} if e else {0, 1, q//2, q}
    gains = []
    for k in kset:
        assert 3 <= k <= p and P-p >= k
        assert comb(k, 2)*(G-b) >= k*f+1 and k*(G-b) >= f
        assert k*(A-a) >= f and comb(k, 2)*(P-p) >= k and k*(P-p) >= 1
        for h in hset:
            assert Q-q >= h
            source = 3+comb(t, 2)+k*(p-1)+h*(q-1)
            target = k*(P-k)-(f*f-1)+h*(Q-h)
            assert target > source
            gains.append((target-source, e, f, t, k, h))
    return gains


def growing(rng, e, h):
    r = rng.randrange(3, 6)
    t = r-e
    f = rng.randint(200, 450)
    d = f+e
    g = f-t
    k = rng.randint(3, min(8, dims(t, e)[1]))
    a = 10**14+rng.randrange(10000)
    a += 1-(a+d)%2
    b = a+g
    p = a+d
    H, L = rng.randrange(100), rng.randrange(300)
    n = H+L+rng.randrange(100)
    mu = 0 if h == 0 else rng.randrange(3000)
    z = n+rng.randrange(3000)
    phi = mu+z+H+L-n
    p0 = rng.randrange(dims(t, e)[2]+1)
    p2 = rng.randrange(100)
    I = H if h == 0 else a//3
    D = a+phi-p0+p2-I
    B = f*p-d*b-I+D
    assert B >= 0 and f*p == d*b+I-D+B
    assert D == I+B+e*a-t*d
    assert (t+e)*a+I-D+B == t*p
    Q = comb(k, 2)*f+3*f*(f-1)+h*k*f*f
    theta = Q-(k+h)*f+g+p0-p2
    assert f*f <= theta <= f+comb(f, 2)*(d-1)
    assert phi+Q-(k+h)*f-theta == I+D-b
    zadd = 2*H+2*f*((L+2*(f//32)-1)//(2*(f//32)))
    zadd += (L if h else 0)+k*(H+mu)+k*L+f*rng.randrange(400)
    yadd = h*H
    x = z+zadd+2*Q-h*k*f*f-k*f
    y = mu+yadd+h*k*f*f-h*f
    sites = n+zadd+yadd+Q+theta
    assert sites == b+x+y+H+L-I-D
    core = d*sites+y+H-x-L+B
    assert core+(d-1)*(D-L-x)+(d+1)*(I-H-y) == f*p
    if e == 0:
        rem = (core+(d+1)*(I-H-y)) % f
        assert (core+(d+1)*(I-H-y)+(d-1)*rem) % f == 0
    else:
        assert h == 0 and core % f == 0


if __name__ == "__main__":
    for e in (0, 1):
        vals = []
        for f in range(5-e, 70):
            for t in range(3-e, f):
                vals.extend(fixed(e, t, f))
        print("fixed tests", len(vals), "minimum gain e f t k h", *min(vals))
    rng = Random(7021)
    for e, h in [(0, 0), (0, 1), (0, 5), (1, 0)]:
        for _ in range(1000):
            growing(rng, e, h)
        print("growing e h", e, h, "lists and degrees", 1000)

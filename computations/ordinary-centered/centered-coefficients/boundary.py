"""Finite equality cases. Run with Python >=3.10 and assertions on.

The two auxiliary alphabets of mixed-center/Mixed.md have lengths len(alpha)
and 1 (source) or 2 (target). Negative letters specialize to (1) or (1,u).
The Adams step is derived by multiplying the alternant by h_r(X^l).
"""
from functools import cache
from itertools import product

assert __debug__


def partitions(n, cap):
    if n == 0:
        yield ()
    for i in range(1, min(n, cap)+1):
        for p in partitions(n-i, i):
            yield (i,)+p


def labels(a):
    for c in range(2, (a-2)//2+1):
        for S in range(c, a-c-1):
            for p in partitions(S-c, c):
                f = a-2-len(p)-S-c
                if f < 0:
                    continue
                alpha = (a+c, 1+c)+tuple(1+r for r in p)+(1,)*f
                lam = tuple(a+r for r in alpha)+(a,)*(S+c-1)+(1,)
                assert len(lam) == a and sum(lam) == a*(a+1)
                assert sum(alpha) == 2*a-1 and lam[0]-lam[1] == a-1
                yield lam, alpha


@cache
def vertical(alpha):
    """All partitions obtained by removing a vertical strip."""
    # Inside each run of equal parts one removes from a suffix.
    start = 0
    choices = []
    while start < len(alpha):
        r = alpha[start]
        end = start+1
        while end < len(alpha) and alpha[end] == r:
            end += 1
        choices.append([(r,)*(end-start-i) + ((r-1,)*i if r>1 else ())
                        for i in range(end-start+1)])
        start = end
    return tuple((sum(alpha)-sum(t), t) for run in product(*choices)
                 for t in (sum(run, ()),))


@cache
def strips(alpha, step):
    """Return (r, nu, sign) with [s_alpha] h_r(X^step) s_nu != 0."""
    # Beads A_i = alpha_i+L-i. The ascending options lie strictly above
    # the next bead of the same residue, up to and including A_i.
    L = len(alpha)
    beads = tuple(r+L-i-1 for i,r in enumerate(alpha))
    options = []
    for i, z in enumerate(beads):
        stop = next((v for v in beads[i+1:] if (z-v)%step == 0), -1)
        options.append(range(z, stop, -step))
    out = []
    for raw in product(*options):
        nu = tuple(v-L+i+1 for i,v in enumerate(sorted(raw, reverse=True))
                   if v-L+i+1)
        sign = (-1)**sum(v<w for i,v in enumerate(raw) for w in raw[i+1:])
        r, rem = divmod(sum(alpha)-sum(nu), step)
        assert not rem and all(0<u<=v for u,v in zip(nu,alpha))
        out.append((r, nu, sign))
    return tuple(out)


@cache
def positive(n, alpha, d):
    """Schur coefficient at alpha of h_n[W_d], in u for d=0."""
    if n == 0:
        return (int(not alpha),)
    if sum(alpha)<n*d:
        return (0,)
    if n == 1:
        return (int(len(alpha) <= 1),) if d else (int(len(alpha) <= 1),)*(1+sum(alpha))
    out = [0] if d else [0]*(sum(alpha)+1)
    for step in range(1,n+1):
        for r, nu, sign in strips(alpha, step):
            if r<d or sum(nu)<(n-step)*d:
                continue
            coeff = positive(n-step,nu,d)
            if d:
                out[0] += sign*coeff[0]
            else:
                for i, v in enumerate(coeff):
                    if v:
                        for j in range(i,i+step*r+1,step):
                            out[j] += sign*v
    assert all(v>=0 and v%n == 0 for v in out)
    assert out==out[::-1]
    return tuple(v//n for v in out)


def mixed(a,alpha):
    source = target = 0
    for r, nu in vertical(alpha):
        source += (-1)**r * positive(a,nu,1)[0]
        for s, mu in vertical(nu):
            coeff = positive(a+1,mu,0)
            def take(i):
                return coeff[i-s] if 0<=i-s<len(coeff) else 0
            target += (-1)**(r+s)*(take(a-1)-take(a-2))
    return source,target


def main():
    total = 0
    for a in range(6,18,2):
        data = []
        for lam,alpha in labels(a):
            m,n = mixed(a,alpha)
            assert n>=m>=0
            print(lam, m, n)
            data.append((m,n))
        total += len(data)
        print('a',a,'count', len(data), 'positive sources', sum(m>0 for m,n in data),
              'minimum margin',min(n-m for m,n in data),flush=True)
    print('checked',total,'partitions')
    assert total==100


if __name__=='__main__':
    main()

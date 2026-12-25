"""Check both site degrees, the full row tuple, and determinant congruences."""
from random import Random
rng = Random(801041)

count = 0
for l in (1, 2, 3, 6, 9):
    for g in (1, 5, 32, 201, 1004):
        r = 3
        d = r+g
        for it in range(300):
            a = 10**30+g
            c = a+d-1
            b = a+g
            assert c % 2 == 0
            E, H, Delta = (rng.randrange(10**10) for _ in range(3))
            J = a+r*(d-1)+E-Delta
            h = (J-H)//2+rng.randrange(1, 10**12)
            total = J-H-h
            # Positive last part and a mixture of large and small differences.
            rem = total
            parts = []
            for i in range(l-1):
                m = rem//(l-i) + rng.randrange(0, rem//(l-i)**2)
                parts.append(m)
                rem -= m
            parts.append(rem)
            parts.sort(reverse=True)
            assert sum(parts) == total and h >= parts[0]
            nq = total-rng.randrange(10**10)
            n0 = rng.randrange(10**10, 10**11)
            np = a-nq-n0
            z = total-nq if l >= 2 else 0
            Lq = 6*(J-2*nq)
            Lp = rng.randrange(10**14)
            sites = n0-z+Lp+l*Lq
            if l == 1:
                mu0 = [h-nq+Lq, parts[0]-nq+Lq]
                kappa = [nq-Lq]
                y = sum(mu0)
            else:
                mu0 = [h-nq-z+l*Lq]+[Lq]*l
                kappa = [v-Lq for v in parts]
                y = sum(mu0)
            X = np+g-Lp
            assert min(kappa+[X]) > 0
            assert sites+X+sum(kappa) == b
            assert y+H+2*sum(kappa) == J
            assert [mu0[0]+sum(kappa)]+[x+v for x, v in zip(mu0[1:], kappa)] == [h]+parts
            e = (d-1)*(sites+X)+y+H-E+Delta
            assert e+(d+1)*sum(kappa) == d*c
            w = d*(10**9+7)
            mu = [0]*l
            m = [0]*l
            for j in range(l-2, -1, -1):
                m[j], q = divmod(kappa[j]-kappa[j+1], w)
                mu[j] = q+mu[j+1]
            nu = [mu[0]-v for v in reversed(mu)]
            t = l*kappa[-1]+sum(mu)
            assert (t+l*Lq+sum(nu)) == l*(kappa[-1]+Lq+mu[0])
            assert (e+(d+1)*t) % d == 0
            assert [kappa[-1]+mu[j]+w*sum(m[j:]) for j in range(l)] == kappa
            count += 1
print(count, "formal residual degree tests covering one and several pair rows")

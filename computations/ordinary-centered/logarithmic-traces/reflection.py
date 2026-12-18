"""Sample the Taylor coefficients of the logarithm on complex circles."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'balanced-flags'))
from modified import motion, comm, np

assert __debug__


def check():
    rng = np.random.default_rng(72507)
    rows = samples = nonzero_cubics = 0
    for lam in [(5, 2, 0), (9, 7, 4, 0), (15, 6, 5, 4, 1), (7, 5, 4, 2, 0, 0)]:
        n = len(lam)
        for k in ([0, 2] if n >= 4 else [0]):
            p = n-k
            P = np.diag([1]*p + [0]*k)
            for _ in range(5):
                def random():
                    return rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
                U = np.linalg.qr(random())[0]
                X = random()
                X = P@(X-X.conj().T)@P
                X -= np.trace(X)*P/p
                X /= np.linalg.norm(X, 2)
                H = U@np.diag((np.array(lam)-np.mean(lam))/n)@U.conj().T
                A = U.conj().T@X@U
                q = n*n*np.linalg.norm(comm(X,P@H@P))**2/(4*p)
                for h in range(1,n):
                    q += (lam[h-1]-lam[h])*np.linalg.norm(A[h:,:h])**2/2
                radius = .12/(1+(lam[0]-lam[-1])/n)
                count = 16
                points = radius*np.exp(2j*np.pi*np.arange(count)/count)
                values = np.array([np.log(motion(lam,U,z*X,np.eye(n),'fixed',k,False))
                                   for z in points])
                for i, val in enumerate(values):
                    assert abs(val.conjugate()-values[(count//2-i) % count]) < 1.e-10
                coeff = np.fft.fft(values)/count / radius**np.arange(count)
                assert max(abs(coeff[0]), abs(coeff[1]), abs(coeff[2]+q)) < 1.e-8
                assert abs(coeff[3].real) < 1.e-7 and abs(coeff[4].imag) < 1.e-6
                nonzero_cubics += abs(coeff[3].imag) > 1.e-6
                rows += 1
                samples += count
    print('Complex reflection and Taylor coefficients on', rows, 'flags,', samples, 'samples')
    print('Cubic imaginary part above 1e-6 on', nonzero_cubics, 'flags')


if __name__ == '__main__':
    check()


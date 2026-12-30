"""Smooth pivot clearing for rank-one matrices using higher minors.
A determinant of size m has order m-1 at a general rank-one matrix.
After multiplication by its first pivot to power m-2 it is a determinant
of m-1 by m-1 chart equations. These examples include determinants outside
the corresponding ordinary ideal power by total degree.
"""
from random import Random
from lifts import determinant

rng = Random(119)
checks = 0
for m in range(3, 12):
    sharp = 0
    for _ in range(50):
        x = [rng.randrange(1,10) for i in range(m)]
        y = [rng.randrange(1,10) for i in range(m)]
        error = [[rng.randrange(-5,6) for j in range(m)] for i in range(m)]
        assert x[0]*y[0]
        values = []
        for t in range(m+1):
            matrix = [[a*b+t*error[i][j] for j,b in enumerate(y)] for i,a in enumerate(x)]
            a = matrix[0][0]
            pivots = [[a*cell-row[0]*v for cell,v in zip(row[1:],matrix[0][1:])]
                      for row in matrix[1:]]
            value = determinant(matrix)
            assert a**(m-2) * value == determinant(pivots)
            assert a**(m-1) * value == a*determinant(pivots)
            if t == 0:
                assert not any(any(u) for u in pivots)
            else:
                assert all(all(z % t == 0 for z in u) for u in pivots)
            values.append(value)
            checks += 1
        leading = determinant(error)
        subleading = values[1]-leading
        for t, value in enumerate(values):
            assert value == t**(m-1)*subleading + t**m*leading
        sharp += int(bool(subleading))
    assert sharp
    print('size',m,'sharp vanishing orders',sharp)
print('chart identities', checks)

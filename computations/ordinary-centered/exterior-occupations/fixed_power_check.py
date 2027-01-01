"""Exact exponent comparisons used in FixedPower.md. Python 3 standard library.

This checks strict inequalities of powers only. Fixed multiplicative constants
and the analytic and representation-theoretic arguments require the proof.
"""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def decimal(s):
    return Q(str(s))


n = Q(1, 10**12)
B = 2*n
R = Q(1, 10**4)
delta = -R/2
loss = 1 - 3*n
groups = {}


def less(group, left, right):
    gap = decimal(right) - decimal(left)
    assert gap > 0, (group, left, right, gap)
    groups.setdefault(group, []).append(gap)


less("patterns", 100*B, "0.00000001")
less("patterns", 20*B, 1)
less("patterns", decimal(".9")+n, 1)
less("patterns", decimal(".2")+2*B, 1-18*B)
less("patterns", decimal(".02")+2*B, decimal(".2")-n)
less("patterns", R, ".02")
less("patterns", 1+n-R, 1)
less("patterns", decimal(".1")+2*B, 1-7*B)

less("probabilities", decimal("-.8")+3*B, -n)
less("probabilities", decimal("-.7")+6*B, -n)
less("probabilities", decimal(".2")+10*B, loss)
less("probabilities", 4*B-R, delta)
less("probabilities", 2*B+delta, 0)
less("probabilities", 2*B-decimal(".08"), "-.07")
less("probabilities", 3*B+R-decimal(".8"), "-.07")
less("probabilities", "-.07", delta)
less("probabilities", 5*B+R+decimal(".1"), decimal(".2")+delta-decimal(".09"))
less("probabilities", n, R)
less("probabilities", R-decimal(".09"), delta)
less("probabilities", 7*B+delta, -n)
less("probabilities", 1+10*B+delta, loss)
# For these two comparisons the variable is log n, not log a.
# Their positive differences are multiples of log n, which diverges.
less("probabilities", 1-11*n, loss)
less("probabilities", 1-12*n, loss)

less("global decay", 20*B+3*n, 26*B)
less("global decay", 26*B+2*n, 32*B)
less("global decay", 32*B+n, 35*B)
less("global decay", 35*B+n, 40*B)
less("global decay", ".009", decimal(".01")-40*B-4*R)
less("global decay", 2*n, ".001")
less("global decay", ".001", ".009")

less("local integral", 5*(R-decimal(".445")), -2)
less("local integral", R+n/2-decimal(".445"), "-.4")
less("local integral", decimal(".2")+2*B-decimal(".4"), 0)
less("local integral", 2*R-decimal(".045")+decimal(".01"), 0)
less("local integral", 3*B+decimal(".2")+R-decimal(".445"), 0)
less("local integral", 1+n-2, 0)
less("information", decimal(".5")+10*B, ".55")
less("information", ".001", ".5")
less("information", ".8", loss)
less("information", ".99999", loss)

for key, gaps in groups.items():
    print(key, len(gaps), "strict inequalities with minimum exponent margin", min(gaps))
print("total strict inequalities", sum(map(len, groups.values())))

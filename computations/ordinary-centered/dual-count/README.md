# Two counts and a polynomial lift for ordinary Foulkes multiplicities

Research drafts, 13 December 2026. Characteristic zero. Independent mathematical review pending. The unrestricted conjecture is unresolved here. There is no priority claim, Lean verification or assertion about injectivity of the canonical map.

Let $a<b$ and $\lambda\vdash ab$. Write $S=[s_\lambda] h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. We seek $S\le T$. When $\ell(\lambda)>a$ the source vanishes, so we may pad to $a$ rows.

## Two explicit results to review first

* [Slices.md, Theorem 8](Slices.md) gives a polynomial lift at **every parameter gap** near the rectangle $(b^a)$. Write $d=b-a$ and $c=\sum_i(\lambda_i-b)_+$. Let $D=d$ for $d$ even or one and $D=d+1$ otherwise. For even $b$, the condition is $b-2Dc\ge\max(d,\lfloor c/2\rfloor)$. For odd $b$ the source vanishes for $c\le a-2$. This permits linearly many moved boxes at each fixed gap. The proof realizes the target as the joint kernel of three operator families, then normalizes their actions by a rectangular invariant. It uses two external invariant existence results linked in Section 1. The older notes supplied for context are not needed to derive the operator identities.
* [Two-excess.md, Theorem 7](Two-excess.md) gives a comparison at second row $a+2$ for every height when $b=a+1$ or $a+2$ and $6(\lambda_1-\lambda_2)\le a$. See Section 6 for propagation to larger $b$ at fixed tail. For even $a$ the proof uses $\mathrm O_2$ invariants. For odd $a$ it removes a row and a column, then pairs terms with the Koszul complex. The proof uses the exact character identity (26) of [Corrections.md](Corrections.md).

The two distances are different. For example at $b=a+1$, the label $((a+2)^{a-1},2)$ has tied top rows and $a-1$ moved boxes. Theorem 7 applies even though (36) fails. For even $a\ge4$ both usual multiplicities are one here. The unrestricted centered source already has at least two copies, ruling out a surjection onto that larger space.

## Bounds and reductions

1. [Height.md](Height.md) proves two finite conditions on the column heights when $\lambda_2=a+k$. In particular a possible counterexample must have $\ell(\lambda)-1\le k(k+1)(1+h_*)+k-2$ where $h_*$ counts the rows after the first longer than $a$.
2. [Bounded.md](Bounded.md) and [Growing-rank.md](Growing-rank.md) compare a space gained by adding a centered site to the loss from imposing a degree cap. At $Z=\lambda_3$ sufficiently large, $1\le k\le Z^{1/4}$ and $\ell(\lambda)-1\le Z^{1/32}$, they give an exponential lower bound for $T-S$. The separate bounded-rank estimate allows a larger range of $k$.
3. [Reduction.md](Reduction.md) combines these estimates with a lower-tail version of the earlier flag bound and an earlier exact cancellation. For $1\le k\le a^{1/67}$ and $a$ sufficiently large, any counterexample would give one at $a<b'\le a+k$ within $O(ka\log a)$ moved boxes of the $a$ by $b'$ rectangle. Here $b'=\min(b,a+k)$ and the first part is adjusted. The only earlier proofs this reduction requires are the indicated portions of the supplied centered-flags and binary-asymptotics sources.
4. [Complement.md](Complement.md) goes in the other direction using all but one of the source constraints. It gives a second exponential estimate when few rows fall short of the second row, with zero padding counted. Together with Theorem 7 it treats second row $a+2$ at all gaps for sufficiently large $a$ if at most $(\log(a/6))^{1/3}-2$ rows among positions two through $a$ are shorter.

There is a gap between the $O(ka\log a)$ reduction and the sufficient linear range at fixed $d,k$. In particular (27) and (19) still leave cases at second row $a+2$ with large first-row separation and many shorter rows. No step reduces general excess $k$ to the growing range of Theorem 5. The asymptotic arguments give no numerical onsets.

## Reproducing the checks

Extract the entire archive and run the following commands with Python 3.10 or newer. Only the standard library is used. Keep assertions enabled.

~~~sh
cd ordinary-centered/dual-count
python3 -B reproduce.py
~~~

This verifies SHA-256 hashes and compares all five generated outputs byte for byte. The final test is the slowest. The archive also contains selected prior drafts for the dependencies above. It need not be installed in a git checkout. Running package.py regenerates the archive and the manifest, so use reproduce.py for verification.

| Program | Record | Check |
| --- | --- | --- |
| [slices.py](slices.py) | [slices.txt](slices.txt) | Exact finite-field operator, scaling and recovery tests at four gaps. |
| [rectangle.py](rectangle.py) | [rectangle.txt](rectangle.txt) | Residual rectangular multiplicity and target in 25 cases with one excess and one deficit row. |
| [near.py](near.py) | [near.txt](near.txt) | Two exact character formulas in both orientations on 287 labels, plus larger ties. |
| [small.py](small.py) | [small.txt](small.txt) | Correction terms against 1,836 direct monomial calculations, then selected height examples. |
| [stable.py](stable.py) | [stable.txt](stable.txt) | 86 comparisons inside (27), 175 outside it and 129 checks of stable signs. Outside (27) the stable formulas fail in 83 samples. |

The separate test grids can overlap. They check sample consequences of the proofs. They do not establish the general statements. For the primary mathematical review points see [Review.md](Review.md).


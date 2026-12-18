# An ordinary Foulkes comparison using common roots

Local review package, 13 December 2026. Independent review is pending. The drafts give a partial result over characteristic zero, with no claim of a complete proof of Foulkes or injectivity of any particular transfer map.

## Main result and its scope

Write $b=a+d$, $\lambda=(A,B,\nu)\vdash ab$ of length $L=a-h\ge4$, $q=\lambda_3$. Choose an even reference width $2\le r\le q$. Count the deviations from the width-$r$ rectangle on the **positive** tail rows by
\[
        w=q-r,\qquad t=\sum_{i=3}^L(\lambda_i-r)_+,\qquad
        D=\sum_{i=3}^L(r-\lambda_i)_+ .
\]
Let $z$ be the number of entries of $\nu$ equal to $q$. The general sufficient conditions are
\[
       (h+1)r+2w+t+D+2\mathbf1_{r=2}\le a,\qquad z\ge h.           \tag{A}
\]
The drafts prove the ordinary comparison for **every even gap** under (A). The number $h$ of missing rows can be unbounded. At $r=q\ge4$ the conditions reduce to $q+\sum_{i=3}^a(q-\lambda_i)\le a$ with zero padding. At $q=2$ they reduce to $|\nu|\ge a$. For example $a=6h+6$ with $L=a-h$ and $\nu=(4^{L-2-j},3^j)$ works for $0\le j\le2h+2$ and all even gaps. The first two parts may vary over all valid choices.

For $r\ge4$ under (A), the same comparison holds at **every gap** when $h\le2$. Further odd-gap cases, including a finite calculation for $h\le32$ at every odd gap from 3 through 33 with no upper bound on $a$, are detailed in [Odd.md](Odd.md). The analytical results for $r=2$ there have a separate threshold. These are sufficient hypotheses only. In particular the adjacent gap with $h\ge3$ is not covered in general. There is also no general reduction of arbitrary partitions to (A).

## Reading order

1. [Binary.md](Binary.md) is independent of plethysm. It compares two graded pieces of a torsion-free module using binary forms which share a specified number of roots. The restriction argument gives a lower bound and an Euler calculation gives an exact identity on the other side. Symplectic exterior multiplication then proves the comparison at even gaps.
2. [Many.md](Many.md) proves the result with $r=q$ by separating sites of positive transverse degree. Section 3 controls the kernel of the separation by a parabolic shuffle argument. Section 4 bounds the shifts in the free resolution by counting the unused sites. It is important that this controls relations as well as generators.
3. [Odd.md](Odd.md) uses two additional properties of the common-root coefficient spaces. It includes a test for remaining gaps. Failure of the test has no implication for the truth of ordinary Foulkes.
4. [Mixed.md](Mixed.md) allows $q>r$. It replaces the dual incidence calculation by an ordinary free resolution obtained on a Grassmannian of two-dimensional quotients. The argument includes a module identification and the bounds on the slot weights needed to apply the earlier results.

The external representation-theoretic formulas used in the drafts are [Kostant's theorem, Theorem 1.3.6 in Kapranov and Pimenov](https://cims.nyu.edu/~tschinke/books/maxim14/submitted/DerCompl2.pdf#page=12) and [Borel–Weil–Bott, Theorem 3.1 for the Grassmannian](https://users.ictp.it/~ssinha1/A_Borel_Weil_Bott_theorem_of_Quot_schemes_on_P%5E1.pdf#page=10). The slot and dual conventions for the former and the dualization of the ambient space for the latter are specified in the proofs.

## Reproducing the calculations

Run from this directory, with assertions enabled and Python 3.10 or newer. No external packages are used.

~~~sh
python3 -B reproduce.py
~~~

The replay verifies SHA-256 hashes and compares fresh outputs with each recorded file. The complete binary characters are compared, even when only total dimensions are printed. These computations test the results of individual mathematical steps. They are not a formal proof.

| Recorded output | Check |
| --- | --- |
| [small.txt](small.txt) | 60 complete binary characters against direct monomial enumeration, including 21 mixed shapes. |
| [weights.txt](weights.txt) | 178 Euler calculations checked against a separate cycle index and symmetric group character calculation. |
| [compare.txt](compare.txt) | Each summand of the source and target comparison for 14 parameter sets. Two dimensions mean source and constructed lower bound. A third dimension is the actual target where evaluated. |
| [mixed.txt](mixed.txt) | 20 checks using all three of the Grassmannian, mixed incidence and ordinary character formulas. Four comparisons with additions above the reference width. |
| [euler.txt](euler.txt) | 5,376 tests of the free character identity, including negative twists. The six further cases compute the common coefficient spaces from the Hilbert numerators of the truncations. |
| [slots.txt](slots.txt) | All two-block shuffles on 1,080 test shapes, and the bounds for 392,496 pairs of resolution indices. |
| [odd.txt](odd.txt) | The sufficient character test of [Odd.md](Odd.md), including the failing cases of that test. |

### Character algorithms

The ordinary cycle computation in [full.py](full.py) applies the Weyl denominator to the transverse and binary letters. [monomials.py](monomials.py) enumerates multisets of ordinary monomials and applies the full Weyl denominator. [dual.py](dual.py) uses permutation cycles on the sites and two vertical-strip removals for the bilinear incidence equations. [weights.py](weights.py) instead works in monomials of the dual rows. At even width $r$ with binary residual degree $l=c-r$, the series before dual highest projection is
\[
  \prod_j(1-z_j)(1-v z_j)
       \prod_{\alpha\ge0}\prod_{i=0}^{l+|\alpha|}
                   (1-x z^\alpha v^i)^{-1}.
\]
Here $x$ counts sites and $v$ the exponent of the second binary letter. The recurrence takes the logarithmic derivative in total dual degree. Its zero-degree term is the binary symmetric power. The highest projection on the $z$ variables is a signed sum with Weyl shifts. The coefficient of $v$ is encoded by substituting $2^{256}$ for $v$ throughout. All arithmetic before decoding is exact, including checks of integer division. An explicit bound on the dimension of the ordered ambient space ensures each final digit fits.

For the mixed tests [mixed.py](mixed.py) uses a related series with positive marks $y$, dual marks $z$, independent binary letters, denominator factors indexed by $(\alpha,\beta)$ of residual degree $l-|\alpha|+|\beta|$ when nonnegative, and numerator $\prod_{i,j}(1-y_i z_j)$. The latter imposes the equations pairing just the marks, giving the rational slot coefficient for the positive and negative shapes. Equivalently on the dense locus one can use complementary minors as in the ordinary incidence calculation. For tall columns of positive marks of width one, shifting the reference width up by one and using exterior site cycles gives the same rational slot coefficient. This reduces the size of the expansion.

Two operations on these coefficients are tested. The direct calculation adds the binary-dual equations, subtracts positive marks against the two binary letters by the Weyl denominator and retains valid binary highest weights. The other calculation adds two successive vertical strips to the kernel-bundle weight in [Mixed.md](Mixed.md), discards the singular terms and includes the determinant weights. Both agree with an ordinary calculation in the indicated tests.

The common-root tests in [euler.py](euler.py) take the alternating outer Koszul sum for each projected space. Multiplying its series by the binary polynomial-ring denominator yields the Hilbert numerator. Its alternating coefficients are checked for nonnegative irreducible multiplicities after the expected sign. Substitution in the Euler formula of [Binary.md](Binary.md) then tests each common-root layer and the comparison. The six checks support the calculation. The proof of the free-resolution bound is separate.


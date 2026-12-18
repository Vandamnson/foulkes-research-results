# Ordinary Foulkes at and near full length

Review package, 13 December 2026. The arguments below are local research drafts in characteristic zero. They await independent review. The unrestricted ordinary conjecture remains open in this investigation. No rank assertion for the canonical Foulkes–Howe map is used.

## What to read

The source is $h_a[h_b]$, the target $h_b[h_a]$, with $a\le b$. Throughout, $A,B$ are the first two rows, and every displayed shape is required to be a partition of $ab$. The conclusions are uniform in both $A$ and $B$.

* [Free.md](Free.md) proves a structural inclusion at full length. For any positive tail $\nu$ of length $a-2$ and size at least $a$, the binary space at the diagonal, multiplied by the binary generators in the target, is free. Its comparison theorem uses this result and a separate source generation argument. In particular it allows arbitrary perturbations of an even width $r$ with $M+t+h+\mathbf 1_{t>0}\le a-r$. Here $M,t$ count respectively the deleted and added boxes relative to width $r$, and $h$ is the largest addition in one row. It also gives the full-length comparison for $\nu=(1^{a-2})+\tau$ if $|\tau|+\tau_1\le a-2$.
* [One-short.md](One-short.md) treats **exactly $a-1$ rows**. Take $\lambda=(A,B,\nu)$, $r=\nu_1$ even, $r\ge4$, $\nu_{a-3}\ge3$, and $\sum(r-\nu_i)\le a-2r$ on these $a-3$ tail rows. Then the comparison holds at **every gap**. The first proof handles a rectangle, and Section 5 includes arbitrary distributions of the deletions. The two new ingredients to check are the Koszul resolution of the binary ideal in Section 1 and the use of relations, as well as generators, in Section 5. The only external cohomology formula used there is [Kostant's theorem in Kapranov and Pimenov, Theorem 1.3.6](https://cims.nyu.edu/~tschinke/books/maxim14/submitted/DerCompl2.pdf#page=12).
* [Deficits.md](Deficits.md) treats odd third parts $q$, counting missing boxes $M$ after padding to $a$ rows. For each fixed $C$, if $q\ge65$ is odd, $M\le Cq$, and $q=o(a)$, the comparison holds eventually, simultaneously at all gaps. Sections 6 and 8 give explicit integer tests. For example the tests cover all gaps for $a=6{,}389{,}760$, $q=65$, $M=65$. The size of this sufficient example reflects losses in the estimates. Neither the test nor the theorem asserts a minimal threshold.
* [Overlap.md](../double-overlap/Overlap.md) adds arbitrary positive shapes to an odd baseline. For example take $a=40u$, $q=32u+1$, $u\ge8$ and $\lambda=(A,B,(q^{a-2})+\sigma)$ for any partition $\sigma$ of $u$. Here the letter $q$ is the last part, unlike the third part in the preceding draft. Section 7 gives more general ranges. The coefficient extraction in Sections 3–5 and the simultaneous binary estimates of Section 6 are separate steps.

The first two drafts form one route. The other two use independent constructions for the case in which the determinant twist produces a sign. Earlier source notes are included in the neighboring marked-line directory for context. In particular [Marked-line.md, Lemma 1](../marked-line/Marked-line.md) supplies the polynomial embedding used in Section 5 of the one-missing-row draft.

## Finite evidence

From this directory run the following with Python 3.10 or newer. Only the standard library is used.

~~~sh
python3 -B reproduce.py
~~~

The script checks the recorded hashes and compares output byte for byte. The scripts validate selected consequences and polynomial identities. They are not formal proof verification.

| Output | What is checked |
| --- | --- |
| [free.txt](free.txt) | The intermediate binary character bounds, including cases with both additions and deletions, and the obstruction to generation at constant odd width three. |
| [short.txt](short.txt) | Both binary restrictions in 1,716 cases, then 90 one-missing-row source and intermediate checks, including seven complete target checks. |
| [missing.txt](missing.txt) | 100 checks for nonconstant tails, including 30 with even $k$ and even defect. Three compare both multiplicities and the intervening bounds at every binary type. |
| [pivots.txt](pivots.txt) | Positive-support projections on products of a determinant with arbitrary small polynomials, and mixed coefficients for seven complementary minors. |
| [dual.txt](dual.txt) | Incidence characters compared with 976 ordinary characters, with an additional direct monomial check on 73 of them. Also tests the odd-width source estimates. |
| [criterion.txt](criterion.txt) | Exact sufficient inequalities and all-gap examples. The reported advantage in bits is a lower bound for the binary logarithm of the ratio of the two dimension estimates. |
| [bounds.txt](../double-overlap/bounds.txt), [identities.txt](../double-overlap/identities.txt) | Parameter inequalities, determinant and transvectant calculations, alternating polynomials of shape $(2,1)$, and complete binary character comparisons for the two repeated points. |
| [transfer.txt](transfer.txt) | An unsuccessful approach, explained below. |

### How the character checks differ

In [full.py](full.py) the permutation cycles of the sites give the ordinary symmetric power. For a cycle of length $i$ carrying transverse degree $j$ at each site, the power sums on the transverse letters are raised by the $i$th Adams operation, and the powers for the second binary variable advance in steps of $i$. The transverse Schur coefficient uses the symmetric group character by the Murnaghan–Nakayama rule. Two vertical-strip subtractions and the binary difference implement the Weyl denominator. [monomials.py](monomials.py) instead builds the weight table by adjoining monomials one at a time and takes the alternating sum over all letters.

In [dual.py](dual.py) the input shape is the complementary partition $\beta$ of the tail inside the width $q$ rectangle. Before the equations in [Deficits.md](Deficits.md), take the exterior power for odd $q$ or symmetric power for even $q$ on the direct sum of $U_{c-q+i}\otimes\mathrm{Sym}^i Z$ for $i\ge0$. The sign of a cycle changes only for the exterior power. With binary weights $1,v$ and dual letters $z_j$, the equations contribute the Euler factor $\prod_j (1-z_j)(1-vz_j)$, because they form a regular sequence as detailed in Section 5.1 of [One-short.md](One-short.md). Accordingly the two strip removals now shift the binary exponent in the opposite direction from the ordinary calculation. In [short.py](short.py) a single dual row also allows a direct sum over occupied profiles followed by the two-equation Euler factor. The binary lists have centered step-two weights, so nonnegative differences through the middle are equivalent to nonnegative irreducible multiplicities. The reported total dimensions are summaries only. This comparison is made on the complete characters.

### A failed map and a boundary

The four columns in [transfer.txt](transfer.txt) give $n,k$, the central weight dimension, and its rank loss modulo $1{,}000{,}003$. In the trial map $U_n G(n+1,k)\to G(n,k)U_{n+k}$ choose one of the $k$ sites for the final output, transfer one binary letter from each other site to that site, insert the input $U_n$ at the vacated position and symmetrize. Powers of $n+1$ from polarization denominators are suppressed. A modular rank loss alone would be inconclusive. At $k=2$ and odd $n$ there is a direct obstruction. The first step through $G(n+1,2)\to U_n U_{n+2}$ kills the invariant in $G(n+1,2)$ because the target has no scalar. This does not contradict the binary character identity. Section 3 of [One-short.md](One-short.md) uses a different argument.

The full-length projection needs a determinant. With one missing row we replace it by an analysis of the kernel of reduction modulo the binary ideal. For two or more missing rows the analogous kernel can have several independent degrees of generators. In addition the odd-width estimates require many distinct sites. In particular no argument here handles all general shorter shapes or all failures of diagonal generation.


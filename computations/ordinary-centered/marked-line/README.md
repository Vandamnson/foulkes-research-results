# Ordinary Foulkes on a marked line

Local research checkpoint, 13 December 2026. The unrestricted conjecture remains open in this work. All theorems here are research drafts awaiting independent review. No claim of priority, external certification or Lean verification is made.

## Reading order

* [Constant-tail.md](Constant-tail.md) gives a standalone proof draft for every $\lambda=(A,B,q^{a-2})$ of size $ab$ with $3\le a\le b$. Sections 5–6 use the interpolation lemma. Section 6 covers all gaps for tails $((q+1)^s,q^{a-2-s})$ with odd $7\le q\le a-1$ and $1\le s\le q-3$.
* [Marked-line.md](Marked-line.md) derives a single lowering matrix for arbitrary ordinary multiplicities, with a symmetric and an exterior realization. The cluster filtration gives a positive character formula at third part at most two in the range $c\ge n-2$ for outer degree $n$, inner degree $c$. It gives bounds at higher third parts. This formula alone does not compare the two orientations.
* [Full-length.md](Full-length.md) proves proposed comparisons for every gap and every full-length tail of width at most two, and for specified larger tails under the stated generation and parity hypotheses. It uses Sections 1–2 of the marked-line draft. In the remaining parity case a scalar test in one fixed degree suffices under the generation bound. The even last-part variant allows quadratic tail sizes.

Links in these notes to earlier local work outside this directory are historical context. All mathematical arguments used from the earlier local drafts are supplied again here.

## Questions for independent review

1. In the odd constant-tail construction, the permanent specialization applies after dividing out common Vandermondes. Check that no different direction assignments survive. In the extra extension the case of one repeated direction is expressly excluded.
2. The target estimate in the full-length draft uses a restriction of the new polynomial to repeated inputs. Check the lower bound direction and the assertion about preservation of vanishing orders under multiplication by a nonzero vector in a symmetric algebra.
3. In the higher odd gap argument, pointwise evaluation of an element of the kernel at $Y=X$ is zero. Its restriction to $Y=zX+Z$ is constant in $z$ for the linear factor. Check the derivative and the simple residue obstruction. No generic rank heuristic is used.
4. In the even last-part extension, only permutations of the unused sites are needed to remove top cohomology. They act by the cohomological sign. In the first generation argument the original site character after division by a single determinant is alternating.
5. In the cluster filtration, verify the polynomial dependence on the number of moved points even when evaluating the section of a quotient bundle. The order-$2(b-1)$ charge in the bundle calculation differs from the order-$2b$ charge in the original filtration. Review the projective-space multiplication lemma used to attain the bounds.

## Reproduction

Use Python 3.9 or newer with assertions enabled. No external Python packages are required. From this folder run

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -B reproduce.py
~~~

The verifier reruns the four programs and compares complete text outputs. The scripts use unbounded integers. The evidence is finite. In particular the counts of checked families can overlap.

| File | Method |
| --- | --- |
| [audit.txt](audit.txt) | Two exact primitive integer matrix eliminations, direct monomial counts with Weyl extraction, cycle traces and the independent formula for cluster layers. |
| [full.txt](full.txt) | Characters of the target quotient and both ordinary orientations. The scalar checks through $a=12$ concern the residual even $t$ with $\tau_1>1$ under the case II size bound. |
| [constant.txt](constant.txt) | Brute-force determinant orderings for 12 seed polynomials, 74 small ordinary comparisons and one nonconstant example. |
| [projected.txt](projected.txt) | Direct rank of the section 6 construction after removing pure binary generators for $a=8,q=7,s=2$. The parameter space has dimension 15. |

The direct monomial routine [monomials.py](monomials.py) is copied from the earlier degree-profile checkpoint. [line.py](line.py) supplies the two derivative matrices. [cluster.py](cluster.py) uses lists of binary weight multiplicities centered at zero, with the first entry at the largest weight. [verify.py](verify.py) compares these methods, the bundle resolution and the cycle trace calculation in [full.py](full.py). [constant.py](constant.py) uses integer binary projections of independent full vectors, so its determinant signs can be computed relative to that basis.

For the trace oracle, write $Z$ for the transverse letters. In transverse degree $m$, store $n!m!$ times the power-sum coefficients in $Z$ of $h_n[h_c](1,q,Z)$. Newton's recurrence chooses a cycle of length $k$. An inner transverse degree $j$ contributes
\[
       (1+q^k+\cdots+q^{k(c-j)})
                   \sum_{\rho\vdash j} p_{k\rho}(Z)/z_\rho .
\]
The remaining state has indices $n-k,m-kj$. Murnaghan–Nakayama converts the resulting power sums to Schur coefficients. Multiply by $\prod_{z\in Z}(1-z)(1-z/q)$ using vertical-strip removal, then by $1-q$. Weyl extraction at the dominant indices gives ordinary multiplicities. The separate monomial check compares 628 tail calculations against this oracle.

## Frontier

The proof for constant tails supplies a scalar binary invariant at the first relevant degree for odd last part. Multiplication by binary forms in the target ring is then injective. For a nonconstant tail a whole module may occur at the first degree. An injection there alone does not give independence of all its polynomial multiples. Section 6 proves independence modulo the purely binary variables for one family. With more transverse columns, the analogous alternating source comes with extra vanishing conditions, and the same degree projection need not recover all its generators. A second obstruction is the need to transfer multiplicities across cluster lengths even for width two. The exact example in Section 6 of the marked-line draft rules out a termwise approach.

# Reaching the exact scalar midpoint

This appendix supplies the centering estimate for the [main paper](Proof.md).
For $a$ scalar arguments let $P^{\le E}_u(a)$ denote homogeneous
polynomials of total degree $u$ with degree at most $E$ in any one
argument. Write $R^{\le E}_u(a)$ for those killed by the sum of
the derivatives. The degree in question can be **exactly** $aE/2$.
We use binary covariants whose values span a prescribed binary
representation at a generic form. All spaces are over $\mathbb C$.

## 1. A spanning lemma for binary covariants

Write $U=\mathbb C^2$ with its determinant pairing $[-,-]$. Suppose
$a,t\to\infty$, $t=o(a)$, $0\le v\le at/10$, $v\equiv at\bmod 2$.
There are $v+1$ equivariant polynomial maps
$$
      G_i:U^a\longrightarrow\operatorname{Sym}^v U
      \qquad (0\le i\le v)
$$
of degree $t$ at **each** input point, invariant under their permutations,
whose values span $\operatorname{Sym}^v U$ at a generic tuple. Equivariance
is for $\mathrm{SL}(U)$.

Indeed take five vectors $\ell_1,\ldots,\ell_5$ with distinct generic
projective directions. For each nonidentity $\pi\in\mathfrak S_5$ there
is an ordered quadruple $(i,j,k,l)$ on which the cross ratio
$$
             R_{ijkl}(y)=\frac{[y_i,y_j][y_k,y_l]}
                                     {[y_i,y_k][y_j,y_l]}
$$
differs on $\ell$ and on $(\ell_{\pi(1)},\ldots,\ell_{\pi(5)})$.
One can take the complementary quadruple to any index moved by $\pi$.
The two rational functions involve different sets of projective variables
and depend nontrivially on each of their four variables. Thus the
inequalities hold simultaneously on a nonempty open set. Use one such
quadruple for each $\pi$, and let $C(y)$ be the product of
$$
       [y_i,y_j][y_k,y_l]- R_{ijkl}(\ell_\pi)[y_i,y_k][y_j,y_l]
$$
over these $119$ permutations. This product is separately homogeneous,
has degree at most $119$ at each point, and is nonzero on the original
tuple while vanishing on every other permutation.

Take $t$ slots and split them as evenly as possible into five groups,
one reference slot per group. In polynomial expressions on the slot
vectors, use a bracket for each edge of a complete graph on the five
references, and join each other slot by brackets to all four references
outside its own group. Include the filter $C$ on the references.
On any substitution of the five vectors $\ell_i$ for the slot vectors,
a nonzero value forces each reference to have its designated vector
and all other slots to equal the reference in their own group.

For $0\le i\le v$ take $i$ free vector factors from slots of group one,
and $v-i$ from slots of group two, multiplying in the symmetric algebra.
Distribute each amount evenly among the nonreference slots of its group.
This costs at most $(at/10)/(t/5-2)+1<0.6a$ at each such slot eventually.
The references have used $O(t+1)=o(a)$ degrees apiece. Complete the
degree at every slot to $a$ by further brackets between different
groups. To see feasibility, the total remaining degree is even and
at least $at-v-O(t+1)\ge0.85at$, while each group requires at most
$a(t/5+1)$. List all remaining units consecutively by group and match
the first half of this list with the second half in order. No pair
is in the same group.

By polarization this expression gives a multilinear equivariant map
$(\operatorname{Sym}^a U)^{\otimes t}\to\operatorname{Sym}^v U$ on
interpreting each variable $y$ of degree $a$ as the pure power $y^a$.
Evaluate on $t$ copies of $F=\sum_{j=1}^5\ell_j^a$. Exactly one assignment
in the expansion survives and yields a nonzero multiple of
$\ell_1^i\ell_2^{v-i}$. As $i$ varies these are a basis. Finally
substitute the binary form $x_1\cdots x_a$ for $F$ on the diagonal.
Every binary form factors over $\mathbb C$, so the resulting polynomial
maps have the claimed generic spanning property, with symmetry and the
stated multidegrees. $\square$

## 2. A bound on the lengths of binary strings

Consider $(\operatorname{Sym}^m U)^{\otimes a}$. The scalar spaces
$P_j^{\le m}(a)$ are its weight spaces by homogenization at each
site. For a Specht type $\tau\vdash a$ of length at most $m+1$, the
weight dimensions of this multiplicity space are
$$
     w_j=[z^j]s_\tau(1,z,\ldots,z^m),\qquad
     H=\sum_j w_j=s_\tau(1^{m+1})
$$
by tensor Schur--Weyl. Its normalized distribution has mean $am/2$.
With $\tau$ padded to length $m+1$ its exact variance is
$$
 \frac1{12}\sum_{i<j}(\tau_i-\tau_j)
             (\tau_i-\tau_j+2(j-i))\ \le\ \frac{ma(a+2m)}{12}.       \tag{1}
$$
Indeed the principal Weyl formula is a monomial times
$\prod_{i<j}(1-z^{\tau_i-\tau_j+j-i})/(1-z^{j-i})$.
Apply two derivatives at zero to its logarithm at $z=e^t$ using
$\log((e^x-1)/x)=x/2+x^2/24+O(x^3)$.
The upper bound uses $\sum_{i<j}(\tau_i-\tau_j)\le ma$.
The degrees in a binary string $\operatorname{Sym}^s U$ are $s+1$
consecutive integers centered at $am/2$. Their uniform law has
variance $s(s+2)/12$. We will apply (1) to a mixture of such strings.

## 3. Simultaneous passage to primitive degree

Suppose $E\to\infty$, $E=o(a)$ and
$$
           0\le r=aE-2(K+1)\le a\lfloor E/8\rfloor/20 .
$$
Put $t=\lfloor E/8\rfloor$, $m=E-t$. For $0\le d_0\le m$ and any
representation $W$ of $\mathfrak S_a$ one has eventually
$$
 \sum_{j\ge0}\langle P_j^{\le d_0}(a),W\rangle_a
       \ \le\ 2(am+1)^2(at+1)\langle R_{K+1}^{\le E}(a),W\rangle_a. \tag{2}
$$
A homogeneous polynomial map
$U^a\to\operatorname{Sym}^s U$, equivariant for $\mathrm{SL}(U)$
with degree $m$ in each point, belongs to the multiplicity space
$$
      A_{m,s}
       =\operatorname{Hom}_{\mathrm{SL}(U)}
        \left(\operatorname{Sym}^s U,(\operatorname{Sym}^m U)^{\otimes a}\right)
       \simeq R_{(am-s)/2}^{\le m}(a),
$$
where $s\equiv am\bmod2$ and $0\le s\le am$. The identifications use
self-duality followed by reading off the highest vector on the affine
chart. Raising there is simultaneous translation differentiation.

For each $s\le at/20$ take the maps in Section 1 with $v=s+r$.
The hypotheses on parity and size hold. For $f\in A_{m,s}$ and
$0\le i\le v$ contract $f(x)$ against $G_i(x)$ in all $s$ slots of
$f(x)$, using the determinant form, to obtain a member of $A_{E,r}$.
These $v+1$ maps give a jointly injective $\mathfrak S_a$-map
$$
               A_{m,s}\longrightarrow A_{E,r}^{\oplus(v+1)} .
$$
Indeed a nonzero symmetric $s$-tensor pairs nontrivially against some
pure $s$-th power $y^s$. Its contraction with $y^{s+r}$ then gives a
nonzero multiple of $y^r$. At a generic tuple the $G_i(x)$ span all
such test tensors. Equivariance under permutations holds because each
$G_i$ is symmetric.

It remains to see that the small $s$ carry a sufficient fraction.
Fix a Specht type $\tau\vdash a$ with $\ell(\tau)\le d_0+1$, and write
$h_s$ for its multiplicity in $A_{m,s}$. Its total multiplicity with
scalar cap $m$, summed over all degrees, is
$H=\sum_s(s+1)h_s=s_\tau(1^{m+1})$. The distribution of the degrees in
each binary string is uniform on $s+1$ consecutive integers centered at
$am/2$, so its variance is $s(s+2)/12$. By the principal specialization
variance (1),
$$
        \sum_s (s+1)h_s s(s+2)\le m a(a+2m)H .
$$
Thus the fraction of $H$ at $s>at/20$ is
$O(ma(a+2m)/(at)^2)=O(1/E)$ uniformly. For each remaining $s$ use the
joint injection. There are at most $am+1$ choices, each with $s+1\le
am+1$ and $v+1\le at+1$. This bounds $H$ by the right side of (2) on
type $\tau$. The corresponding total multiplicity for $d_0$ is no larger,
by alphabet inclusion. Adding over types proves (2). $\square$

## 4. Choice of the cap

For $K/a\to\infty$ and $K=o(a^2)$ take the smallest integer
$e=\lceil 2(K+1)/a\rceil$ for which $K+1$ is on the lower half of the
strings at cap $e$. In (2) use $e$ for $E$, with
$t=\lfloor e/8\rfloor$, $m=e-t$. Now $0\le r=ae-2(K+1)<a\le at/20$
eventually, so (2) applies. Any larger cap on the right also suffices.
In particular the conclusion includes $r=0$, where all target
covariants have scalar values.

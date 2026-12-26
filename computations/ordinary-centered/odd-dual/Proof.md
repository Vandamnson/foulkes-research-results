# A comparison using both sides of an odd width

Research draft of 25 December 2026, developed with OpenAI Codex. The proposed argument and its project inputs await independent mathematical review and formal verification. Work over $\mathbb C$.

## 1. Statement

Fix $r\ge2$. Let $b>a$, $g=b-a$, $d=r+g\ge5$ and
$$
                          p=b+r=a+d\quad\text{odd}.
$$
For $\lambda\vdash ab$ with at most $a$ rows pad to $a$ and write
$$
 J=\sum_{i\le a-r}(\lambda_i-p)_+,\qquad
 E=\sum_{i\le a-r}(p-\lambda_i)_+,\qquad
 \Delta=\sum_{i>a-r}\lambda_i .
$$
Here $E$ is measured at $p$, two above the reference in [the preceding test](../odd-boundary/Proof.md). Write $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$.

**Theorem 1.** There are $\eta_r>0$ and $a_r$ such that, for all $a\ge a_r$ and every indicated gap,
$$
                 \boxed{\quad 2J+\Delta\le(1+\eta_r)a
                               \quad\Longrightarrow\quad S\le T .\quad}      \tag{1}
$$
One may equivalently use $J+E\le(1+\eta_r)a$ after adjusting the constants. The constants are nonexplicit. Longer partitions have $S=0$.

This removes the separate deficit condition in [the two-column comparison](../odd-boundary/Proof.md#1-statement). The earlier argument already handled $r=2$. At this width the sum of the absolute deviations in the counted rows is
$$
                          J+E=2J+\Delta-rd .                       \tag{2}
$$
At positive source it is bounded below by $a-O_r(1)$ if the first bottom row is below $p$, by [the finite inequality](../odd-boundary/Proof.md#2-a-finite-inequality-at-any-odd-width). Near this lower bound almost all sites use a single letter, from either the excess or the deficit alphabet. One of the two families can be small. We transpose the labels on both sides to make these families commute. Their contraction equations have a common commutator. The [fixed construction](Fixed.md) solves the resulting system by successive changes of coordinates. The [growing construction](Growing.md) deals with the commutator before using the last odd contractions.

The full ordinary conjecture remains open in this work.

## 2. Choosing the bottom rows

It suffices to exclude failures with $J+E\le a+o(a)$ by negating the constants along a sequence $a\to\infty$. This implies $E\le 2a$ eventually. The [large-gap argument](../wide-sites/Proof.md#2-reduction-to-several-long-rows-of-the-transpose) gives $g\le 2\mathrm e^{280}\log b$ as before. Indeed $\sum_i\min(b,\lambda_i)\ge(a-r)b-2a\ge ab/2$ eventually, and for $g<b/4$ the first $a-r$ rows must extend to at least $b/2$ through row $\lfloor b/2\rfloor+1$, since otherwise a linear number each lose at least $b/2$. Thus $d=O(\log a)$ and $b\sim a$. This also proves equivalence of the two sequence conditions by (2). Pass to fixed $d$ or $d\to\infty$. By [disjoint transfer](../disjoint-transfer/Surplus.md) we may take $\lambda_a<13g$.

By [the preceding comparison](../odd-boundary/Proof.md#1-statement), failures require, after passing to a subsequence,
$$
              \sum_{i\le a-r}(p-2-\lambda_i)_+\ge \kappa a         \tag{3}
$$
for some $\kappa>0$. In particular $\lambda_{a-r+1}<p$. Positive source forces $J+E=a+o(a)$ by the finite inequality. Thus $0\le\Delta\le a+o(a)$. Take limits after dividing these quantities and the bottom parts by $a$.

If $\lambda_{a-r+1}/a\to1$, move this single row into the counted rows. Write $e=1$ in this case, $e=0$ otherwise, and set
$$
       t_0=r-e,\qquad f=d-e,\qquad
       \delta=(\lambda_{a-t_0+1},\ldots,\lambda_a),\quad B=|\delta|.
$$
Then $t_0\ge2$ since $r=2$ is already treated. With $e=1$ we have $J=o(a)$, $B=o(a)$ and the moved row adds $o(a)$ deficit. Let $\alpha,\beta$ be the sorted positive excesses and deficits through the new row $a-t_0$ at the same $p$. Put $I=|\alpha|=J$, $D=|\beta|=E+o(a)$. Then
$$
           I+D=a+o(a),\qquad D=I+B+ea-t_0 d,\qquad
           d b+I-D+B=fp .                                          \tag{4}
$$
When $e=0$ we have $\delta_1\le(1-\kappa')a$ for some $\kappa'>0$.

Apply [the finite inequality (3)](../odd-boundary/Proof.md#2-a-finite-inequality-at-any-odd-width) with $t=t_0$ and $p=b+r$. The number of empty source coordinates there is fixed. Define
$$
  A_t=\dim\operatorname{Sym}^{t+e}\mathbb C^t,\quad
  P_t=\dim\operatorname{Sym}^{t+e-1}\mathbb C^t,\quad
  Q_t=\dim\operatorname{Sym}^{t+e+1}\mathbb C^t .
$$
Then $\sum_{i>Q_{t_0}}\alpha'_i+\sum_{i>P_{t_0}}\beta'_i=o(a)$. Pass to limits for these bounded initial segments after dividing by $a$. Split
$$
              \alpha'=(\nu,\sigma),\qquad \beta'=(\gamma,\omega')
$$
after the positive limits. Write $h=\ell(\nu)$, $k=\ell(\gamma)$, using the empty partition for zero length, and $H=|\sigma|$, $L=|\omega|$. Then
$$
     0\le h\le Q_{t_0},\quad 3\le k\le P_{t_0},\quad
        H+L=o(a),\quad \gamma_k\asymp a,\quad \nu_h\asymp a\ (h>0).
                                                                    \tag{5}
$$
The lower bound on $k$ follows from (3), since the sum after the first two parts of $\beta'$ is at least $\kappa a$. At $e=1$ we necessarily have $h=0$.

## 3. Two transpositions

Take $t=t_0,f$ in source and target, respectively, with $a,b$ sites. Use $F_t=\mathbb C^t$. Split the excess letters as $Y=U\oplus V$ with required types $\nu,\sigma$. Use $Z$ for the first deficit block with type $\gamma$, and $W$ for the other deficit letters with type $\omega$. Dimensions are the lengths of the prescribed labels. In particular $\dim Z=k$ and $\dim U=h$. Take the free supercommutative algebra with generators
$$
 [m\,;\,\eta]\ \in\
 \operatorname{Sym}^{t+e+i-j-q} F_t
       \otimes\operatorname{Sym}^q W
       \otimes\bigwedge^i Y\otimes\bigwedge^j Z,
      \qquad\text{parity }1+i+j\bmod2,                              \tag{6}
$$
using nonnegative degrees. In the notation $m$ uses core and $W$ letters and $\eta$ is the ordered exterior product of the odd letters. Use $Y$ before $Z$ for signs. A site has defect $i+j+q-1$.

Here are the equations, using all coordinates in the indicated directions. All act on products by the derivation rule with their parities.
* $A_Z,A_W$ replace one $Z,W$ letter respectively by a core letter. On a generator these use interior multiplication on $Z$ or differentiation in $W$. The first is odd, the second even.
* $B_Y$ contracts a core and a $Y$ letter, by core differentiation and interior multiplication on $Y$. It is odd.
* $C_{Z,Y},C_{W,Y}$ contract a $Z,W$ letter respectively against a $Y$ letter. Use the $Y$ interior multiplication first. The first contraction is even, the second odd.
* $D_V$ replaces $V$ by $U$. The odd $D_W$ replaces $W$ by $Z$, exterior multiplying by the new letter on the left.

For matching coordinate indices the superbrackets in this convention satisfy
$$
 [A_Z,B_Y]=-C_{Z,Y},\quad [A_W,B_Y]=-C_{W,Y},\quad
 [D_W,A_Z]=A_W,\quad [D_W,C_{Z,Y}]=C_{W,Y}.
$$
For general directions include evaluation of the corresponding covector on the inserted letter. For example writing $\iota$ for interior multiplication and $\varepsilon$ for exterior multiplication on the left, the last sign uses $[\varepsilon_z,\iota_{z^*}\iota_y]=\iota_y$ for $z^*(z)=1$. The $C$ operators are central among $A,B,C$ and all other brackets there are zero. Commuting $D_V$ past a contraction on $U$ gives minus the corresponding one on $V$. These identities follow by differentiation on a generator. Within each replacement family all superbrackets vanish.

**Why these dimensions give $S,T$.** Start with the untransposed [mixed exterior model](../odd-boundary/Proof.md#2-a-finite-inequality-at-any-odd-width) at $p$, retaining the full equations as in [the harmonic model](../linear-sites/Proof.md#2-the-transposed-model). The differences are $r=t_0+e$ and $d=f+e$. The length inequalities are $t+\ell(\alpha)+\ell(\beta)\le a$ or $b$ respectively. Tensor with $\mathbb S_\delta F_t$ and take core special linear invariants. The requisite determinant is forced by total degree $tp$, by (4) on the target and the source area equation. The row conditions are highest types on the two alphabets.

Transpose both alphabet labels, then split their highest conditions into block highest conditions and the replacements from the second to the first block. Finally transpose just the later deficit positions back. This gives exactly $(\nu,\sigma,\gamma,\omega)$ and the stated $D$ equations. For detail, on multilinear positions transposition tensors the action of their permutation group by sign. It preserves the multiplicity maps of the kernel equations if a removed letter is kept at the front of the output, by Schur–Weyl duality. A replacement between blocks is recorded with its removed letter and its free insertion direction, so transposing the removed block changes its derivative but leaves the insertion in the other block unchanged. Splitting either highest condition before the last transposition uses the usual block highest characterization. These operations can first be taken on arbitrarily large alphabets, then evaluated in the indicated dimensions where the requested types fit.

Here is a sign check. The final odd positions are those of $Y,Z$. Interleave their lists within each site in the stated order, using the signed permutation of odd positions. For ordered sites with $n_i$ odd letters at site $i$, include the sign $(-1)^{\sum_i(i-1)n_i}$ as in [the one-alphabet rule](../linear-sites/Proof.md#2-the-transposed-model). A transposition of neighboring sites then gives $(-1)^{(1+n_i)(1+n_{i+1})}$. Within a site the odd positions alternate. Removing an odd letter at site $i$ contributes the interior sign and the sign for crossing all earlier odd letters and $i-1$ site positions. Inserting an odd letter from the front gives the same crossing rule in reverse. This gives the odd derivations in the list. For two removals the crossing signs from earlier sites cancel, leaving the ordered pair of interior multiplications. Even $W$ positions contribute no crossings. This verifies (6) and the equations including the change of parity on $D_W$.

## 4. Free factors and the bottom

The pure empty variables are exterior of dimension $A_t$. Call the single $Z$ and single $U$ variables the two matrices. In the target put $F=F_f$ and $s=d-1$, so their polynomial rings are
$$
 R=\operatorname{Sym}(\operatorname{Sym}^s F\otimes Z),\qquad
 P=\operatorname{Sym}(\operatorname{Sym}^{s+2}F\otimes U).
$$
When $h=0$ omit the second matrix throughout. A pure pair below means a site of degree two in $U,Z$ with no other alphabet letters.

In the source every weight monomial has at most $A_{t_0}$ empty variables. The identity
$$
     \sum_{i+j+q\ge2}(i+j+q-1)n_{ijq}=I+D-a+n_{000}=o(a)
$$
bounds both count and total letter degree on higher sites by $o(a)$. Set aside the empty sites, the two matrices, and in growing dimension also all pure pairs. Write $p_0$ for the empty count and $p_2$ for the recorded pair count, putting $p_2=0$ if the pairs are left in the residual. Both are bounded in terms of $r$ because pure pairs are exterior on fixed source alphabets. Use residual products at a fixed site count $n$ and fixed total degrees on $Z,U$, keeping the $V,W$ highest types $\sigma,\omega$ and forgetting all other conditions. Their defect is
$$
                        \phi=I+D-a+p_0-p_2.
$$
Take the maximum dimension $N$ over the recorded data occurring in the source weight space **including this defect**. At those counts the site and total letter cost, including core degree, is $M=o(a)$ since the residual singles use $V,W$ and the higher degrees have the bound just given.

Using weight bases on $Z,U$ fixes the remaining degrees in each row of the two matrices, once the recorded exterior factors are specified. There are $O(a^3)$ choices of $n$ and the two total degrees, with boundedly many choices for the recorded exterior factors. Thus by Weyl dimension on the auxiliary
$$
              S\le C N a^{3+\binom{t_0}2+k(P_{t_0}-1)+h(Q_{t_0}-1)} .
                                                                    \tag{7}
$$

We next supply part of $\gamma$ on the first matrix to pair with most of the bottom. If $e=1$ take $\rho=0$, $\delta^0=0$, $\xi=\delta$, of size $o(a)$. If $e=0$ we use [the bottom choices](../odd-bottom/Proof.md#4-preparing-the-bottom) in $R$ since $s=f-1$, $k\le P_{t_0}=\binom{2r-2}{r-1}$. At each height $l\le k$ and each bottom difference $z_j=\delta_j-\delta_{j+1}$, $j<r$, use highest rectangles of width $w_{lj}$ supplying core difference $u_{lj}>0$ at index $f-j$, with
$$
           l w_{lj}/u_{lj}\le j,\qquad
           l w_{lj}/u_{lj}\le j-\epsilon_0\quad(j\ge2)             \tag{8}
$$
for some $\epsilon_0>0$ on the sequence. Use the [fixed plane lemma](../odd-bottom/Planes.md#1-the-assertion) or [interpolation on fewer letters](../odd-bottom/Interpolation.md#2-growing-dimensions). Distribute $z_j$ in the proportions $l(\gamma_l-\gamma_{l+1})/|\gamma|$ with last difference to zero, rounding down in multiples of $u_{lj}$.

The resulting row partition $\rho$ pairs with a subpartition $\delta^0$ and leaves $\xi=\delta-\delta^0$ of size polynomial in $d$ by the rounding bounds and $\delta_r<13g$. In the case $e=0$ with $I\asymp a$, $|\gamma|-B=I+o(a)$ gives linear room. When $e=0$ and $I=o(a)$, $|\gamma|=B+o(a)=a+o(a)$, and $B-\delta_1\ge\kappa' a-o(a)$ at $e=0$ ensures that $\sum_{j=2}^{r-1} z_j$ is linear. The strict part of (8) then saves a positive fraction of each row difference as in the cited distribution. In all cases
$$
             \chi=\gamma-\rho\text{ is a partition},\quad
             \chi_k\asymp a,\quad |\xi|=o(a),\quad
                            f\mid s|\rho|+|\delta^0| .              \tag{9}
$$
The paired multiplier restores the bottom injectively by [Cartan multiplication in matrix variables](../all-pairs/Bottom.md#2-carrying-a-subpartition-on-the-empty-sites).

At target defect $I+D-b$, with $Z,U$ degrees $x,y$ and auxiliary $\xi$, the site count and core degree are
$$
 \begin{aligned}
 n(x,y)&=b+x+y+H+L-I-D,\\
 e_F(x,y)&=d n(x,y)+y+H-x-L+|\xi|,\\
 e_F(x,y)+s(|\chi|-x)+(s+2)(|\nu|-y)
              &=fp-s|\rho|-|\delta^0|\equiv0\bmod f .              \tag{10}
 \end{aligned}
$$
Thus the exact two labels and the restored bottom give $b$ sites and the right core degree.

## 5. Completing the comparison

The [fixed-dimension proof](Fixed.md) excludes failures with bounded $d$, using (7) and (9)–(10). Now let $d\to\infty$. By [the growing construction](Growing.md) in defect $I+D-b$ we have a torsion-free leading module over $R\otimes P$ of solutions of all site equations with the two later types. Its components lift equivariantly. It has a subrepresentation $L_0$ of degrees $x_0,y_0=o(a)$ on $Z,U$ and core spread $o(a)$ containing $N$ vectors independent over the joint field. Include the remaining auxiliary $\mathbb S_\xi F$ in $L_0$, using one nonzero vector and taking the core span. This increases spread by $o(a)$.

Use the [growing interpolation estimate (I4)](../odd-bottom/Interpolation.md#2-growing-dimensions) in either matrix with form degree $q'=s$ or $s+2$, a fixed offset from $f$. We recall its use for a prescribed partition $\theta$ on $l$ rows with last part linear in $a$. Take common invariant widths $w$ divisible by $f$ at the proper heights, polynomially bounded in $f$ as supplied there. Write
$$
  \theta_i-\theta_{i+1}=w b_i+c_i\quad(i<l),\qquad
  0\le c_i<w,\qquad \mu_i=\sum_{j=i}^{l-1}c_j.
$$
For current row degree $u=o(a)$ tensor by the auxiliary $\det^{\mu_1}\otimes(\mathbb S_\mu)^*$ on these rows. Use (I4) in degree $t'=l\theta_l+|\mu|-u$. For $l=1$ there is no auxiliary. The combined row degree including that tensor and $t'$ is $l(\theta_l+\mu_1)$. The core congruence required for a current core degree $v$ is $f\mid v+q'(|\theta|-u)$ since the omitted widths are divisible by $f$. If the core spread is sufficiently small relative to $\theta_l$ the available degree suffices for (I4), since the remaining row and polynomial costs are $o(a)$. We obtain at least the input dimension divided by $a^{O_r(f^2)}$ in simultaneous invariants. Indeed both degrees in (I4) are $O_r(fa)$. These give highest type $(\theta_l+\mu_i)_i$ before the temporary tensor, and restoring the invariant powers supplies $\theta$. This argument also works with commuting polynomial group actions on the remaining factors.

Use a small fixed $\epsilon>0$ and start with $R_z L_0$ where $z=\epsilon a/f+O(f)$. This has dimension at least $N\dim R_z$ and core spread at most $o(a)+sz$. There are two possibilities.

* When $h=0$ impose $\chi$ directly on $Z$ with the first matrix. The congruence is (10). Take $\epsilon$ small in terms of the lower bound on $\chi_k/a$ and the interpolation constant.
* When $h>0$ we have $e=0$ and $s=f-1$. Choose $z$ in the indicated range with $f\mid e_F(x_0+z,|\nu|)$, possible by (10) since $s$ is invertible modulo $f$. First impose $\nu$ on $U$ using the second matrix, taking $\epsilon$ sufficiently small relative to $\nu_h/a$. This choice of $z$ gives the required core congruence. The resulting core invariants have $Z$ degree $x_0+z=o(a)$ and spread zero. They lie in the module of highest $U$ type $\nu$, which is torsion-free over $R$. Now impose $\chi$ there on $Z$, with congruence again from (10).

Restore the bottom using (9) and lift in the final degree. The block labels and addition equations give the full required types after undoing the transpositions. We get
$$
                           T\ge N\dim R_z/a^{O_r(f^2)} .
$$
At least $f^5$ variables are available in $R$ eventually, giving $\dim R_z\ge(z/f^5)^{f^5-1}\ge a^{(f^5-1)/2}$ since $f=O(\log a)$. This contradicts (7) and completes the proof of Theorem 1. $\square$

## 6. An adjacent family with a linear deficit at the previous width

For $n\ge2$ take
$$
  r=4,\quad a=20+36n,\quad b=a+1,\quad p=a+5,\quad l=1+12n,\qquad
     \lambda=(p^{a-4-l},(p-3)^l,8+18n,5+18n,5,5).
$$
Then $|\lambda|=ab$, $J=0$, $\Delta=a+3$ and $E=3l=a-17$. The deficit at $p-2$ is $l$, linear in $a$. We show $S>0$ for every $n$. Theorem 1 then gives $T\ge S>0$ for all sufficiently large $n$.

In (6) use the four-dimensional source core and only the three letters of $Z$, with required label $(l^3)$. There are no $Y,W$ letters. Take the exterior products of the $35$ empty degree-four entries and the $30$ pair entries on three rows of core quadrics. On the three rows of commuting cubic singles multiply by the following highest polynomials.

* Use the cube of the determinant on three vector slots on the first three core letters. This gives row weight $(1^3)$ and core weight $(3,3,3,0)$ as in [the ternary determinant construction](../odd-triples/Proof.md#7-an-adjacent-family-with-nine-bottom-boxes).
* Use a rectangular invariant of width four on three binary cubics to power $n$, on the first two core letters. It contributes core weight $(18n,18n,0,0)$.
* With $x=8(n-2)$ use a rectangular invariant of width four on three quaternary cubics to power $x/4$. It contributes constant core weight $9x/4$.

For the last two choices the multiplicities are respectively $1,14$. To verify them in dimension $v=2,4$, put $H_j=[t^j]\prod_{|\alpha|=3,\ \alpha\in\mathbb N^v}(1-t X^\alpha)^{-1}$. The [integer calculation](family.py) evaluates Jacobi–Trudi and Weyl alternation
$$
       \sum_{\pi\in S_v}\operatorname{sgn}(\pi)
         [X^{(36/v-i+\pi(i))_{i=1}^v}]\,
                     \det(H_{4-i+j})_{1\le i,j\le3} .
$$

Apply the twelve $A_Z$ replacements in fixed order. Further replacements vanish by anticommutation. The component with exactly eighteen pairs uses every replacement on the pair product. Its coefficient vector over the commuting singles is nonzero if (F1) in [the fixed argument](Fixed.md#1-free-coordinates-on-a-chart) has rank twelve at some cubics. Here use a Fermat first cubic and the sum of the four squarefree cubic monomials for the second. The derivatives of the former span the pure squares. Those of the latter are independent on the mixed monomials, since vanishing on every pair forces every sum of two of the four direction entries to vanish. Thus the first two directions are forced to zero, and the third is then zero from its pair with the first form. Multiplication by the chosen commuting factors preserves nonvanishing of this component.

The volumes and replacement product have constant core weight $35+15+3=53$ and constant row weight $20-4=16$. Hence the final row entries are $16+1+4n+x=l$ and the site count is $65+3+12n+3x=a$. The core entries are
$$
         (53+9x/4)^4+(3+18n,3+18n,3,0)
                    =(p-5,p-5,p-5-18n,p-8-18n),
$$
where the exponent four denotes repeated parts. This pairs with the indicated bottom, proving the claim.

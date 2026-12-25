# One column lower in the ordinary Foulkes comparison

Research draft of 25 December 2026, developed with OpenAI Codex. The proposed proofs here and the earlier arguments they use await independent mathematical review and formal verification. Work over $\mathbb C$.

## 1. Two criteria

Fix $r\ge2$. Let $b>a$, $g=b-a$, and put
$$
            d=r+g\ge5,\qquad s=d-2,\qquad c=b+r-2=a+s .
$$
Assume $c$ is **even**. For $\lambda\vdash ab$ put
$$
           S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a] .
$$
As usual $S=0$ at lengths above $a$. Otherwise use zero padding. Let $\delta$ be the last $r$ rows, $\Delta=|\delta|$, and take all the following sums and counts through row $a-r$.
$$
 \begin{aligned}
 E&=\sum (c-\lambda_i)_+,&
 J&=\sum(\lambda_i-c)_+,& h&=\#\{i:\lambda_i>c\},\\
 H&=\sum(\lambda_i-c-3)_+,&
 U&=\max(0,\min(J-2h,H)).
 \end{aligned}
$$
The [previous one-sided comparison](../rotation-sites/Proof.md#1-a-one-sided-bound-for-every-gap) measures deficits at $c+1$. Lowering the reference width to $c$ permits many more rows at length $c$.

**Theorem 1.** For every fixed $\kappa>0$ there are $\eta>0$ and an onset depending only on $r,\kappa$ such that for all sufficiently large $a$ and every indicated gap, either of the following conditions implies $S\le T$.
$$
   E\le\eta a,\qquad
       U+\frac{3d}{d-2}(\Delta-2\delta_1)\ \ge\ \kappa a.           \tag{1}
$$
$$
  E+\Delta\le\eta a,\qquad H\ge\kappa a.                           \tag{2}
$$

In particular, **when the last $r$ rows are empty**, it suffices that the deficit through row $a-r$ be sufficiently small and that there be at least $\kappa a$ boxes above width $c+3$. No bound on the number of long rows or on individual excesses is required in (2). The first criterion also applies when $\Delta-2\delta_1$ is sufficiently positive, even with $H=0$. The constants and onset are nonexplicit.

The obstruction addressed here is the number of available sites. With $r$ empty rows, $b\sim a$ and sublinear deficit at the chosen width, the area equation gives excess about $a$ for the previous choice of width and about $2a$ for the present choice. Even after grouping letters in pairs, there might be no sites left to impose the equations. A filtration using exterior fourth powers [replaces two pairs by one site](Pairs.md) while keeping multiplicities. The two exceptions in its quotient correspond to a common factor and a three-dimensional support. They produce the two quantities $J-2h$ and $H$. The unrestricted conjecture remains open in this work.

## 2. Reduction and model

It suffices to rule out sequences of failures with $a\to\infty$, $E=o(a)$ in (1), or $E+\Delta=o(a)$ in (2), keeping the same lower bound with $\kappa$. Indeed otherwise choose allowances $1/j$ and onsets $j$. We may take $g\le2\mathrm e^{280}\log b$ by [the large-gap reduction](../uniform-pairs/Proof.md#2-reductions). It uses only $\sum_i\min(\lambda_i,b)\ge(a-r)b-E$ and, for $g<b/4$, $\lambda_{\lfloor b/2\rfloor+1}\ge b/2$ eventually, both valid here. Thus $b\sim a$ and $d=O(\log a)$. Pass to $d$ fixed or tending to infinity. The area equation is
$$
                       J+\Delta=2a+rs+E=2a+o(a).                   \tag{3}
$$

For (2), if $a-h=o(a)$ then at width $c+1$ the new deficit is $E+(a-r-h)=o(a)$ and the [previous result](../wide-sites/Proof.md#1-results) applies. Otherwise pass to a subsequence with $a-h\asymp a$. Now $J=2a+o(a)$, so both $J-2h$ and $H$ are bounded below by positive multiples of $a$. Since $\Delta=o(a)$, condition (1) holds with some smaller positive constant. It remains to exclude failures under (1).

We have $\delta_1<c$ eventually. Otherwise $\Delta-2\delta_1\le-J+o(a)$ by (3) and $U\le J$, contradicting (1). Let $\alpha,\beta$ be the positive excesses and deficits from $c$ through row $a-r$, in decreasing order. Put $\tau=\alpha'$, $L=\ell(\tau)$, so $\tau_1=h$ (zero for the empty label) and $\sum_{i>3}\tau_i=H$.

Use the [two-alphabet identity](../mixed-center/Mixed.md) with the site label dualized after the shift by $c$, and [the harmonic realization](../harmonic-products/Algebra.md#1-harmonic-realization). In core dimension $t=r,d$ take respectively $a,b$ sites. Use alphabets $F_t=\mathbb C^t$, $Y=\mathbb C^L$, $W=\mathbb C^{\ell(\beta)}$. The free supercommutative generators are
$$
       \operatorname{Sym}^{t-2+i-j}F_t
            \otimes\operatorname{Sym}^j W\otimes\bigwedge^iY,       \tag{4}
$$
in nonnegative degrees and of parity $i\bmod2$. Use highest types $\tau,\beta$ on $Y,W$. Impose replacements $A$ from deficits to the core and odd contractions $B,C$ against $Y$ of core and deficit letters, respectively. Tensor with $\mathbb S_\delta F_t$, untouched by the site operations, and take core special linear invariants. The dimensions are $S,T$.

Indeed the shift gives positive highest label $(c-\delta_t,\ldots,c-\delta_1,\beta)$, with $\delta$ padded to $t$, and negative label $\alpha$. The length condition on the original alphabets is $t+\ell(\alpha)+\ell(\beta)\le a+t-r$. The site differences are $r-2,d-2$. Taking the initial $t$ letters highest relative to $W$ imposes $A$, and their required label is the complement of $\delta$ in the $t$ by $c$ rectangle. Core degree including the auxiliary is $tc$. As in [the even transposition argument](../paired-sites/Proof.md#2-the-two-families), twisting the excess slots by sign changes the type to $\tau$ and symmetric powers there to exterior ones. The site swap sign is $(-1)^{ii'}$ since the width $c$ is even.

Write $G_t=\binom{2t-3}{t-1}$ for the number of empty variables, those with $i=j=0$. Let $N$ be the dimension of the free remaining algebra in source dimension at the prescribed highest types, summed over site counts up to $a$, omitting the auxiliary. With $j_r=r(r-1)/2$ we have
$$
        S\le C_r a^{G_r-1+j_r}N,\qquad
                   S\le C_r a^{j_r}N\quad (r\le4).                \tag{5}
$$
The auxiliary has dimension $O_r(a^{j_r})$ by Weyl dimension. Each residual count specifies the empty degree. In dimensions two and three the empty power is irreducible. In dimension four it is multiplicity free, since the variables form a symmetric matrix. Indeed the triangular group has a dense orbit on symmetric matrices by elimination on nonzero leading minors, so two semi-invariants of the same weight are proportional. At fixed size distinct polynomial labels remain distinct on restriction to the special linear group. Pairing these empty types with the remaining module gives the sharper bound.

## 3. The available degree

In the target put $F=F_d$ and write $p$ for the empty variables. Round the successive differences of $\delta$ down to multiples of $2s$, obtaining $\delta^0$ with $\delta^1=\delta-\delta^0$ of size $O_r(d)$. The [bottom construction](../all-pairs/Bottom.md#2-carrying-a-subpartition-on-the-empty-sites) gives a core invariant on $X_\delta$ empty sites with auxiliary $\mathbb S_{\delta^0} F$, where
$$
                 s X_\delta=d\delta_1^0-|\delta^0|,\qquad
                 X_\delta=(d\delta_1-\Delta)/s+O_r(d).             \tag{6}
$$
For each difference at $i$ it uses a highest vector of weight $((2s)^{d-i})$ on $2(d-i)$ empty sites. The same two blocks of $d-i$ sites work since $s=d-2\ge1+\lceil\log_2(d-1)\rceil$ for $d\ge5$. Exchange positions for each binary digit and leave one column intact. Evaluation on the sum of powers forces equal permutations in both blocks and gives $(d-i)!$. Cartan multiplication on the auxiliary after the other steps is injective by the polynomial domain argument there. We may use $b-X_\delta$ sites, auxiliary $\mathbb S_{\delta^1} F$ and total core degree $dc'$ with $c'=c-\delta_1^0$.

The [counting lemma](Counts.md) supplies at least a fixed positive multiple of $N$ independent free residual inputs at the target core, still independent on the prescribed restriction, with counts
$$
                        n\le J/2-U/6+O_r(E+1).
$$
They have arbitrarily small fixed spread bound $\epsilon a$ for fixed $d$, or spread $o(a)$ for growing $d$. Spread bounds the difference of largest and smallest parts on every core type in the group span. Tensor with one fixed nonzero small auxiliary vector, at cost $O_r(d)$ spread.

By [the lift and interpolation argument](Lift.md#1-imposing-the-three-equations), these give solutions to the site equations on $n'=n+o(a)$ sites, of spread increased by $o(a)$. The restricted evaluations are the same inputs times a common nonzero scalar. These evaluations are independent over all counts since each recovered input has residual degree $n$. The number of available empty sites is now
$$
 \begin{aligned}
       X=b-X_\delta-n'
          &\ge \Delta/2-(d\delta_1-\Delta)/s+U/6-o(a)\\
          &=\tfrac16\left(U+\frac{3d}{d-2}(\Delta-2\delta_1)\right)-o(a)
                     \ \ge\ \kappa a/7                             \tag{7}
 \end{aligned}
$$
eventually by (1), (3), (6). This estimate allows $\epsilon$ to be chosen after the positive margin is known. The core degree of a solution is $e=sn'+J-E+|\delta^1|$, so $e+sX=dc'$.

## 4. Completing the core

For fixed $d$ reserve the largest multiple $y$ of $d$ at most $\kappa a/20$. The [fixed-dimensional interpolation](Lift.md#2-a-single-form-of-degree-two-below-dimension) in empty degree $X-y$ preserves the evaluations under projection to core invariants, since $e+s(X-y)$ is divisible by $d$ and $\epsilon$ can be chosen sufficiently small. All counts now have the same size and the recovered evaluations are independent. A nonzero coefficient minor therefore gives independence over the field of the polynomial algebra in $p$. Multiplying by the independent empty invariants of degree $y$ and restoring the bottom gives
$$
                         T\ge C N a^{G_d-d^2}.                    \tag{8}
$$
The constant $C>0$ is fixed along the sequence. At $d=5$ the exponent is 10, exceeding $j_r$ for $r\le4$. For $d\ge6$ we have $G_d=(4-2/(d-1))G_{d-1}$ and $2G_{d-1}>d^2+(d-1)(d-2)/2$, starting with $G_5=35$. Thus (8) contradicts (5) and $S>T$.

For growing $d$ select a count retaining at least $C N/a$ independent solutions, by (3) and the count bound. The [growing interpolation estimate](Lift.md#3-growing-dimension) with (7) yields
$$
       T\ge \frac{C' N}{a(dc+1)^{d^2}}
                     \binom{\lfloor X/2\rfloor+G_d-1}{G_d-1}.
$$
As $G_d-1\ge d^5$ eventually and $d=O(\log a)$, the binomial is at least $a^{d^5/2}$ eventually. This again contradicts (5) and $S>T$. This proves both criteria. $\square$

## 5. A positive source at gap one

Let $n\ge316$ be divisible by four. Set
$$
   r=4,\qquad a=2n-5,\qquad b=a+1,\qquad c=a+3,\qquad
   \lambda=((c+4)^n,c^{a-4-n},2,0,0,0).
$$
Then $d=5$, $c$ is even and $\lambda\vdash ab$. Here $E=0$, $U=H=n$, $\Delta=\delta_1=2$, so the expression in (1) is $n-10$. The deficit through row $a-4$ at width $c+1$ is $n-9$.

In the source take $n$ pure sites of row degree four carrying the top wedge of the four row letters. Their core degree is six. On each group of four use the determinant of the four vector slots raised to its sixth power, nonzero and symmetric. Multiply the corresponding polynomials. This gives a core special linear invariant of row type $(n^4)$. On three empty sites take the complementary weight $(2,2,2)$ from a leading minor of the symmetric matrix, pairing with the auxiliary of type $(2)$. Fill the remaining $n-8$ empty sites by powers of the determinant of that matrix. The product is nonzero since all these variables commute and the auxiliary pairing was nonzero. The empty degree is $n-5\ge311$. Use [the projection from commuting sites](../beyond-pairs/Proof.md#3-passing-from-even-coordinates-to-solutions) with empty degree per site two, core dimension four and four row letters. The general proof there uses just the empty dimension times $2\cdot4\cdot4-1$ plus one, giving $10\cdot31+1=311$. Indeed for a direction $z$ the fraction $[z^3\,;\,y_j]/(3p(z^2))$ contracts to $\phi(z)$ for a core covector $\phi$. Its directional derivatives supply the odd slice variables with squared denominators. Thus the commuting product has a harmonic preimage preserving its types. This proves $S>0$.

The auxiliary has bounded dimension here, so $S\le 10N$ by the multiplicity-free empty power. Equation (8) applied directly gives $T\ge C a^{10} S$ for a fixed $C>0$ and all sufficiently large such $n$.

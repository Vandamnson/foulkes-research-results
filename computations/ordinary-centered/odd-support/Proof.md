# Any fixed interval at the lower odd width

Research draft of 25 December 2026, developed with OpenAI Codex. This argument and the project results it uses await independent mathematical review and formal verification. Work over $\mathbb C$.

## 1. Statement

Fix integers $r\ge2$ and $K\ge0$. For $b>a$ set $g=b-a$, $d=r+g$, $c=b+r-2$. Let $\lambda\vdash ab$ with at most $a$ rows, padding by zeros. Put
$$
  S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a],\qquad
  E=\sum_{i\le a-r}(c-\lambda_i)_+,\quad
  H_K=\sum_{i\le a-r}(\lambda_i-c-K)_+ .
$$

**Theorem 1.** There are $\eta_{r,K}>0$ and $a_{r,K}$ such that for every $a\ge a_{r,K}$, $d\ge5$ and $c$ odd,
$$
                         \boxed{\quad E+H_K\le\eta_{r,K}a
                                     \ \Longrightarrow\ S\le T .\quad}     \tag{1}
$$
Longer partitions have $S=0$. The constants are nonexplicit and may depend on the fixed interval length $K$. No uniform bound as $K\to\infty$ follows. The unrestricted ordinary Foulkes conjecture remains open in this work.

The [preceding interval theorem](../odd-interval/Proof.md#1-statement) had the additional condition $K\le\binom{2d-4}{d-2}$. At $r=4$, $b=a+1$ this permitted $K=20$. The example in [Section 5](#5-an-adjacent-family-with-168-columns) has $168$ columns and positive source. At even $c$ the [earlier comparison](../bottom-weights/Proof.md#1-a-one-sided-bound) already gives the conclusion using $E$ alone.

Here we keep the polynomial representation of **all** odd degrees on the long columns. Its moments in the target can be varied in all directions. We use the same representation both to lift the residual terms and to interpolate. Individual columns need not be independent in the single-site matrix.

## 2. A fixed-dimensional statement

We state the part of the proof that applies at more general widths. Fix $t\ge2$, $m\ge0$, $g\ge1$ with $f=t+g\ge5$ and $s=m+g\ge3$. Along a sequence $a\to\infty$ let $b=a+g$, $p=b+m$ odd, $\delta$ be the bottom $t$ rows, and $\Delta=|\delta|$. For this section measure the excess and deficit at $p$ through row $a-t$, calling their decreasing lists $\alpha,\beta$ and their sizes $J,E$. Write $\alpha'$ for the transpose. Assume
$$
 \begin{gathered}
       \delta/a\to\bar\delta,\quad \bar\delta_1<1,\qquad
       \alpha'=(\gamma,\sigma),\quad \ell(\gamma)=k\ge3\text{ fixed},\\
        \gamma/a\to\tau,\qquad 1>\tau_1\ge\cdots\ge\tau_k>0,\qquad
                            E+H=o(a),\quad H=|\sigma| .
 \end{gathered}
$$

**Proposition 2.** If for every even set $A\subseteq\{1,\ldots,k\}$
$$
             \sum_{i\in A}(1-\tau_i)+\sum_{i\notin A}\tau_i>1,                \tag{2}
$$
then eventually $S\le T$.

Use the [transposed harmonic model](../linear-sites/Proof.md#2-the-transposed-model), with shift $p$ and [the block highest conditions](../odd-interval/Proof.md#2-a-constraint-on-the-first-two-rows). The generator spaces are
$$
        \operatorname{Sym}^{n+i-j}\mathbb C^v\otimes
          \bigwedge^i(U\oplus V)\otimes\operatorname{Sym}^j W',
                              \qquad\text{parity }1+i\bmod 2,                \tag{3}
$$
with nonnegative degrees and $(v,n)=(t,m),(f,s)$ at $a,b$ sites respectively. Here $U,V,W'$ have dimensions the lengths of $\gamma,\sigma,\beta$ and required highest types those same labels. In the [lift](Lift.md) the last space is called $W$. Use the replacements of deficit letters by core letters, core and deficit contractions with row letters and additions from $V$ to $U$. Tensor with $\mathbb S_\delta\mathbb C^v$ and take core special linear invariants. Indeed $\delta_1<p$ eventually, the two length conditions follow from the counted rows, $p-b=m$, $p-a=s$, and the determinant degrees follow from
$$
                     ma+J-E+\Delta=tp,\qquad sb+J-E+\Delta=fp .           \tag{4}
$$
Equivalently we seek the core highest type $(p-\delta_v,\ldots,p-\delta_1)$ before inserting the auxiliary, padding $\delta$ to length $v$.

Call a site initial if it uses no $V,W'$ letters, and residual otherwise. The initial sites of odd row degree generate the polynomial algebra of [the geometric lemma](Geometry.md#1-statement), with row space $U$ and core $\mathbb C^t$ or $\mathbb C^f$. Write $W_0,W$ for the two generating representations there. The other initial sites are exterior of bounded total dimension. All residual costs in site count and core and row degrees are $O_{t,m,k}(E+H)$ in the source, since each residual site uses at least one later or deficit letter and at most $k$ initial letters.

On residual source products at fixed count and defect (total row degree minus count), keep the two later highest types $\sigma,\beta$ and forget all other constraints. Take the maximum dimension $N$ over occurring counts and defects. As in [the interval estimate](../odd-interval/Proof.md#4-residual-products-and-the-leading-module), counting the powers of each commuting variable separately and allowing the Weyl dimension of the auxiliary gives
$$
                         S\le C N a^{2+\binom t2+\dim W_0}.                   \tag{5}
$$
There are at most $O(a^2)$ count and defect choices by (4).

## 3. Proof of Proposition 2

Take a subsequence with $S>T$ so the source is positive. Before dropping the core label, project a positive source onto a nonzero choice of initial and residual site counts in the free algebra. Littlewood–Richardson containment shows that some simultaneous constituent of $\operatorname{Sym}^{a+o(a)}W_0$ differs in each of the two labels by $o(a)$ boxes from the required core type and $\gamma$. Indeed all other factors have total degrees $o(a)$. By [the moment correspondence](../moment-padding/Padding.md#5-passage-to-highest-weights) and compactness there is a unit vector in $W_0$ with diagonal moments
$$
                  (1-\bar\delta_t,\ldots,1-\bar\delta_1),\qquad \tau .
$$
Both are positive definite. The hypotheses of [Lemma 1](Geometry.md#1-statement) hold by (2), $s+1\ge4$ and $P_i-P_{0i}\ge 2P_i/3\ge8$ by the [binomial ratio](../moment-padding/Matrices.md#1-the-first-frame). It follows that
$$
             \Lambda_a=((p-\delta_f,\ldots,p-\delta_1),\gamma)
$$
divided by $a$ tends to a regular pair of moments for $W$, after reordering the new core positions.

Take the [leading module](Lift.md#1-the-leading-space) over $\mathcal P=\operatorname{Sym} W$ constructed there for the maximizing residual products. It contains a homogeneous subrepresentation $L_0$ of combined degree $o(a)$ with $N$ vectors independent over the field of $\mathcal P$. Prescribe the output defect congruent to $J-b$ modulo two. This is exactly the condition for the central action in [the interpolation lemma](Interpolation.md#1-a-statement-for-modules). Indeed, at site count $n$ and $U$ degree $x$ the core degree is $e=sn+x+H-E$. By (4),
$$
        (fp-\Delta-e)-(s+1)(|\gamma|-x)
                             =s\big((b-n)-(|\gamma|-x)\big).
$$
The expression on the right is divisible by $2s$ by the parity prescription, since the defect is $x+H-n$. Now use (I2). Multiplication by any piece of $\mathcal P$ preserves this character.

For each allowed odd $i$ multiply $L_0$ by the full component of polynomial degree $l=\lfloor\epsilon a\rfloor$ in the corresponding sector, taking the product over all sectors. The resulting space $L_a$ is homogeneous in the two scalar degrees. For sufficiently small fixed $\epsilon$ the combined degree lies in the range of (I1), and
$$
             \dim L_a\ge N\prod_{i\ {\rm odd}}\binom{l+P_i\binom ki-1}
                                                          {P_i\binom ki-1}.
$$
This uses the field independence on $L_0$. Formula (I1) thus gives at least
$$
                 c' N a^{\dim W-\lceil k/2\rceil-f^2-k^2}                    \tag{6}
$$
copies of $\Lambda_a$. They lift equivariantly to solutions by the leading module construction. The additions give the required full highest type $\alpha'$ and (4) forces exactly $b$ sites since $s>0$. Consequently (6) bounds $T$ below.

The exponent in (6) exceeds that of (5). For instance the triple gain alone is at least
$$
                 \frac23\binom{f+5}6\binom k3
                >f^2+k^2+\lceil k/2\rceil+2+\binom t2
$$
for $f\ge5,k\ge3$, by the first values $f=5,k=3$ and the binomial ratios. Here $s+3\ge6$. This excludes the subsequence and proves Proposition 2. $\square$

## 4. Removing the interval restriction

Suppose (1) fails with $a\to\infty$ and $E+H_K=o(a)$, as would occur by negating the uniform constants. We may enlarge $K$ to at least three. If $d\to\infty$ the [preceding interval theorem](../odd-interval/Proof.md#1-statement) applies eventually for this fixed $K$. Thus take fixed $d$ and $g$. Use $p=c$, $t=r$, $m=r-2$, $s=d-2$ in Sections 2 and 3. Write $\delta$ for the bottom $r$ rows. By (4)
$$
                        J+\Delta=2a+r(d-2)+E.
$$
Pass to limits after division by $a$ for the bottom, the first $K$ parts of $\alpha'$ and the totals $J,\Delta$. The tail beyond $K$ has size $H_K=o(a)$. By [the large-bottom argument](../odd-bottom/Proof.md#1-statement) we can take $\lim\Delta/a<1$. By [the higher-width comparison](../rotation-sites/Proof.md#1-a-one-sided-bound-for-every-gap) we have $\lim\alpha'_1/a<1$, since the deficit at $c+1$ is $E+a-r-\alpha'_1$. Take $k$ to count the strictly positive limits, denoted by $\tau_i$. By [the three-column theorem](../odd-triples/Proof.md#1-statement) we can take $k\ge4$.

Set $j=\sum_i\tau_i=\lim J/a$. Then $1<j\le2$. The empty set satisfies (2). Sets of size at least four have left side at least $|A|-j\ge2$. For size two the smallest left side occurs for $\{1,2\}$. At the next odd width $c+2$ the total absolute deviation in the counted rows is exactly
$$
                E+J+2(a-r)-2(\alpha'_1+\alpha'_2).
$$
Divided by $a$ this tends to $2+j-2(\tau_1+\tau_2)$. If this were at most one, [the two-sided comparison](../odd-dual/Proof.md#1-statement) would apply at $c+2=b+r$. Thus (2) holds also on pairs. Proposition 2 now gives the contradiction. This proves Theorem 1. $\square$

## 5. An adjacent family with 168 columns

Put $r=4$, $k=168$, $g=1$ and for each $n\ge1$ define
$$
 \begin{gathered}
    B=35\binom k2,\quad C=35(k-1)-4,\quad z=4k+32,\qquad
    a=10+B+z+336n,\quad b=a+1,\quad c=a+3,\\
    h=C+3n,\qquad l=56n+z,\qquad
            \lambda=((c+k)^h,(c+3)^l,c^{a-4-h-l},0^4).
 \end{gathered}
$$
Here $a$ is even, $|\lambda|=ab$, $E=H_k=0$ and $H_{k-1}=h$ is linear in $a$. We prove $S>0$ for every $n$. Theorem 1 then gives $T\ge S>0$ for all sufficiently large members.

Use (3) on the four-letter source with no later or deficit letters. Take the full exterior products of the ten empty sites and all $B$ pair sites. Multiply by the following highest polynomials on commuting sites.

* Use a rectangle of row width four on the first three rows of cubic singles, with core type $(9^4)$, to power $14n$. This has multiplicity $14$ by [the earlier character calculation](../odd-dual/Proof.md#6-an-adjacent-family-with-a-linear-deficit-at-the-previous-width).
* Use a degree-eight invariant on the first triple of quintic forms to power $z/8$, by [the quintic calculation](../odd-triples/Proof.md#7-an-adjacent-family-with-nine-bottom-boxes).
* On the full triple space use a polynomial of degree $56$ with row weight $(1^{168})$ and core weight $(70^4)$ to power $3n$.

For the last factor, $\operatorname{Sym}^5\mathbb C^4$ has dimension $56$. In matrix Cauchy on $\operatorname{Sym}^5\mathbb C^4\otimes\bigwedge^3 U$ take the column of height $56$. This gives its core determinant times $\bigwedge^{56}(\bigwedge^3 U)$. The exterior product of $56$ triples is alternating in the triples because three is odd. It gives a nonzero map onto $\bigwedge^{168}U$ by using disjoint consecutive triples. Complete reducibility yields the required polynomial.

Apply the ordered product of all $4k$ core contractions. They anticommute so the result solves the equations. The component with $B-4k$ pairs uses all derivatives on the pair volume. The minor there is nonzero by the two coprime cubic rows in [the rank argument](Lift.md#2-the-translation-systems). The polynomial multipliers preserve nonvanishing over the commuting variables.

The volumes and contraction product contribute constant row weight $C$ and constant core weight $5+B-k$. The three multipliers add respectively $56n$ on the first three rows, $z$ on those rows and $3n$ on every row. This is the required transposed label $((h+l)^3,h^{k-3})$. The final constant core weight is
$$
                     5+B-k+126n+5z/4+210n=c
$$
and the count is $10+B+168n+z+168n=a$. This proves source positivity.

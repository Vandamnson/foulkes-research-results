# A one-sided linear bound uniform in the gap for ordinary Foulkes multiplicities

Research draft of 25 December 2026, developed with OpenAI Codex. This proposed proof, including the two companion arguments and earlier project inputs, awaits independent mathematical review and formal verification. We work over $\mathbb C$.

## 1. Results

Fix an integer $r\ge2$. Let $b>a$, $g=b-a$, $d=r+g$ and
$$
                    c=b+r-1=a+d-1 .
$$
Suppose $c$ is odd. For $\lambda\vdash ab$ with at most $a$ parts pad to $a$ rows. Put
$$
 E=\sum_{i=1}^{a-r}(c-\lambda_i)_+,\qquad
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
A longer partition already has $S=0$ by Pieri.

**Theorem 1.** There are $\eta_r>0$ and $a_r$ depending only on $r$ such that for all $a\ge a_r$ and **every** $g\ge1$ with the indicated parity,
$$
 \boxed{\qquad E\le\eta_r a
      \quad\Longrightarrow\quad
      T\ge \left(1+\left\lfloor\frac{b}{16d^3}\right\rfloor\right)S .
          \qquad}                                                   \tag{1}
$$
The last $r$ parts can all be zero. The condition imposes no separate upper bound on the number or sizes of long rows. There is no numerical value of $\eta_r$ or $a_r$ in the proof.

In fact we may choose these constants and $g_r$ so that under the same deficit condition
$$
 \begin{array}{ll}
 g_r\le g\le 2e^{280}\log b &\Longrightarrow\quad T\ge a^{d^3} S,\\
 g>2e^{280}\log b,\quad b\le a^2 &\Longrightarrow\quad T\ge e^{ga/8} S.
 \end{array}                                                       \tag{2}
$$
Here logarithms are natural. The second assertion is an application of the [orders of minors bound](../orbit-orders/Orders.md#1-two-bounds). The [fixed-gap argument](../linear-sites/Proof.md#1-statement) already gave (1) with a deficit constant and onset allowed to depend on $g$. The new step is the first line of (2). It makes the allowance uniform. For example when $b$ is even one can use the same positive fraction at width $b+1$ through row $a-2$ for all gaps. For odd $b$ one can use $b+2$ through row $a-3$.

The unrestricted ordinary conjecture remains open in this work. In particular (1) does not treat arbitrary deficits through row $a-r$. The argument concerns multiplicities and makes no new assertion on the canonical map.

**Mechanism.** At the odd reference width transposing the partition of excesses produces a polynomial ring on several rows of linear sites. In the variable-gap range, inserting the entire exterior product of sites of degree zero could exceed the site budget. We reserve only polynomially many exterior variables, then apply a product of odd contractions. The lowest retained exterior component becomes a module over the linear variables. Two additional issues are addressed separately.

* [The lift](Lift.md) preserves a full space of residual coefficients inside bounded core types. To justify the projection to these types we track a nonzero scalar on the output of the lift.
* [Interpolation on tuples of forms](Frames.md) imposes both the core and first-row types at a cost linear in their weight bounds plus a polynomial in $d$. The linear coefficient is independent of $d$.

## 2. Reduction to several long rows of the transpose

First consider the second line of (2), allowing $E\le a$. Put $N=\sum_i\min(\lambda_i,b)$. Then $N\ge(a-r)b-E\ge ab/2$ for large $a$. If $g\ge b/4$ and $b\le a^2$, we have $gN\ge b^2\sqrt b/8\ge e^{280}b^2\log^2 b$ eventually. If $g<b/4$, then $\lfloor b/2\rfloor+1\le a-r$ and the deficit through row $a-r$ forces $\lambda_{\lfloor b/2\rfloor+1}\ge b/2$ eventually. Indeed otherwise at least $b/4-O_r(1)$ of the counted rows would each lose over $b/2$ boxes. The two order criteria now give $T\ge e^{gN/(4b)}S$ as claimed. For $b>a^2$ the floor in (1) vanishes for large $a$ and [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex#L77-L98) gives the comparison.

To prove the first line of (2) it suffices to exclude a sequence of failures with
$$
         a\longrightarrow\infty,\quad g\longrightarrow\infty,\quad
         g\le2e^{280}\log b,\quad E=o(a),\quad S>0 .                \tag{3}
$$
If the proposed uniform constants did not exist, one could choose failures with $a,g\ge j$ and $E/a\le1/j$ for every $j$. In (3) we have $b\sim a$ and $d=O(\log a)$. Every fixed polynomial in $d$ is $o(a)$.

Use the [transposed model and source estimate](../linear-sites/Proof.md#2-the-transposed-model). We detail the dependence on $d$. The bottom $r$ parts are all below $c$ eventually. If $\lambda_{a-r+1}\ge c$, the total excess is at most $ab-(a-r+1)c=(r-1)(d-1)$. The alternating model at width $c$ would have at most $r-1$ deficit letters and only a bounded number of distinct degree-zero sites in the source. All other sites use excess letters, impossible with $a$ sites.

Let $\delta$ consist of the last $r$ rows and write $\Delta=|\delta|$. Let $\alpha,\beta$ list the positive excesses and positive deficits through row $a-r$, respectively, in decreasing order. Set
$$
           \tau=\alpha',\qquad J=|\tau|=a+r(d-1)+E-\Delta .
$$
For source and target respectively take core dimensions $r,d$ and site counts $a,b$. In core dimension $t$ the generators have the form
$$
  \operatorname{Sym}^{t-1+i-j} F\otimes
       \operatorname{Sym}^j W\otimes\bigwedge^i Y,\qquad i,j\ge0 ,
                                                                        \tag{4}
$$
with negative symmetric degrees omitted. They have parity $i+1$ modulo two. The site algebra is free supercommutative, with an auxiliary tensor $\mathbb S_\delta F$. For $W,Y$ take dimensions $\ell(\beta),\ell(\tau)$ and highest types $\beta,\tau$. Impose the replacements $W\to F$ and the odd contractions of $F,W$ with $Y$ as in [the lifting lemma](Lift.md#1-the-algebra-and-the-assertion). Finally take core special linear invariants. This computes $S,T$ by the cited model. The row-count hypothesis before transposition is valid since $\ell(\alpha)+\ell(\beta)\le a-r=b-d$.

Write $G_r=\binom{2r-2}{r-1}$ and $D_t=\binom{2t-1}t$. For source site counts $n_i$ by $Y$ degree, $n_0\le G_r+E$ since the pure degree-zero variables are exterior. Therefore
$$
           \Delta+\sum_{i\ge2}(i-1)n_i\le r(d-1)+G_r+2E .            \tag{5}
$$
Outside the pure linear sites (those with $i=1,j=0$), total $Y$ degree is $O_r(E+d)$. By Cauchy on the pure linear sites, followed by Pieri on the remaining letters,
$$
                           \sum_{i>D_r}\tau_i=O_r(E+d) .
$$
Pass to a subsequence with all $\tau_i/a$ for $1\le i\le D_r$ convergent. Their limits sum to one. Let $k$ be the last index with positive limit. Then
$$
          \tau_k\asymp a,\qquad
          H=\sum_{i>k}\tau_i=o(a),\qquad E+H+d=o(a).                 \tag{6}
$$
If $k=1$, the total absolute deviation through row $a-r$ at even width $c+1=b+r$ is $a-r-\tau_1+E+H=o(a)$. Apply [the single-form estimate](../fermat-lifts/Fermat.md#1-a-fixed-fraction-independent-of-the-number-of-short-rows), Theorem 1, with $s=r$. Its size requirements follow from (3), fixed $r$ and $d\to\infty$. The logarithm of the gain is at least
$$
      \tfrac14 D_d\log(1+b/D_d)
            \ge \tfrac18\min(D_d,\sqrt b)\log b
            \ge d^3\log a
$$
eventually by monotonicity and exponential growth of $D_d$. Hence $2\le k\le D_r$ in a sequence of failures.

## 3. Keeping the residual multiplicities

Split $Y=U\oplus V$ into its first $k$ and remaining rows. Put $\sigma=(\tau_{k+1},\ldots)$. In the source set aside the pure degree-zero variables and the pure linear variables on $U$. For the other, residual, generators consider the spaces defined in the lifting lemma. More explicitly, for $0\le p\le G_r$ and $0\le n_0\le a$, keep $n_0$ residual factors with defect $\sum(i-1)=J-a+p$, together with the auxiliary tensor. Take highest types $\sigma,\beta$ for $V,W$, with no core or $U$ conditions or contraction equations. Let $N_0$ be the largest dimension over all choices of $p,n_0$.

The size parameter of the lifting lemma can be taken to be $M=O_r(1+E+H+d)=o(a)$. Indeed each degree-zero residual factor uses a deficit letter, each linear residual factor uses a deficit or later letter, and higher degrees are bounded in total by twice the sum of their positive defects, at most $2(r(d-1)+2E+G_r)$. The old core dimension is fixed and (5) bounds the auxiliary degree. We have
$$
                          S\le C_r a^{k(D_r-1)+1} N_0 .             \tag{7}
$$
For a fixed choice of pure degree-zero factors and residual weight on $U$, the remaining pure linear counts are specified per row. Each uses $D_r$ variables and degree at most $J=O(a)$, giving $O_r(a^{D_r-1})$ monomials per row. The residual weight spaces have already been summed in their dimension. The pure degree-zero choices are bounded by $2^{G_r}$ and there are at most $a+1$ site counts.

Choose $p,n_0$ attaining the maximum. Apply the [lifting lemma](Lift.md#1-the-algebra-and-the-assertion) to obtain a torsion-free module $\mathcal H$ over
$$
                    R=\operatorname{Sym}(\operatorname{Sym}^d F\otimes U)
$$
of leading components of target solutions of defect $J-b$. It has $N_0$ field-independent vectors inside a core and first-row submodule $L_0$ of common first-row degree $m_0=o(a)$ and core spread $D_0=o(a)$, since $M=o(a)$ and every fixed power of $d$ is $o(a)$. For first-row degree $m'$ the $Y$ degree is $J'=m'+H$ and the site count is $b+J'-J$. In particular the total core degree including the auxiliary tensor is
$$
          (d-1)(b+J'-J)+J'-E+\Delta=dc+d(J'-J).                     \tag{8}
$$
It is divisible by $d$ throughout. At the final $Y$ degree $J$ the site count and determinant exponent will be exactly $b,c$.

## 4. Imposing the two remaining types

Take a positive integer $w$ bounded by a fixed polynomial in $d$ such that for each $1\le i<k$ there is a nonzero core special linear invariant of highest row weight $(w^i)$ in the first $i$ pure linear rows. This follows from [the last assertion of the interpolation argument](Frames.md#7-a-consequence-for-modules). Define
$$
     \tau_i-\tau_{i+1}=w l_i+e_i,\quad 0\le e_i<w\quad(1\le i<k),
   \qquad \mu_k=0,\qquad \mu_i=\sum_{j=i}^{k-1}e_j .
$$
First seek highest weight $(\tau_k+\mu_i)_{i=1}^k$. To do so take the auxiliary first-row representation
$$
        Z=\mathbb S_\nu U,\qquad \nu_i=\mu_1-\mu_{k+1-i}.
$$
This is $\det_U^{\mu_1}\otimes(\mathbb S_\mu U)^*$. Its degree is polynomially bounded in $d$.

Use the constants of [Proposition 1](Frames.md#1-statement) and put
$$
 n=\left\lfloor\frac{\tau_k}{10(C_k+1)d}\right\rfloor,\qquad
 L=(R_n L_0)\otimes Z,\qquad t=k\tau_k+|\mu|-m_0-n .
$$
The module containing $L$ is $\mathcal H\otimes Z$. We have
$$
 \begin{aligned}
     \dim L&\ge N_0\dim R_n,\\
     \operatorname{spread}_F L&\le D=D_0+dn,\\
     \deg_U L&=m=m_0+n+|\nu|,\qquad t+m=k(\tau_k+\mu_1).
 \end{aligned}                                                       \tag{9}
$$
The first inequality uses field independence. The second follows by adding weight spreads in a tensor product. In (8) the corresponding degree is $d\rho=O(da)$ and $m=o(a)$. In particular
$$
                 t\ge C_k(D+m)+P_k(d)
$$
eventually, since $C_kdn\le\tau_k/10$ and the remaining costs are $o(a)$.

Apply [the module estimate (F7)](Frames.md#7-a-consequence-for-modules). The space of simultaneous special linear invariants in $R_t L$ has dimension at least
$$
                  \frac{N_0\dim R_n}{(d\rho+1)^{d^2}(m+1)^{k^2}} .  \tag{10}
$$
By the duality defining $Z$ and the scalar degree, this bounds below the multiplicity of the desired row type $(\tau_k+\mu_i)_i$ in the core invariants of $R_{t+n}L_0$. Equivalently it gives that many independent highest vectors. Multiply them in $\mathcal H$ by the nonzero first-$i$-row invariants above to powers $l_i$. The resulting map is injective by torsion-freeness and gives exactly the first $k$ parts of $\tau$. The later rows have type $\sigma$ and the replacements from later to first rows vanish. This gives highest weight $\tau$ on the union. The leading component construction lifts these vectors with all types and equations intact, by [Section 2 of the lift](Lift.md#2-one-last-family-of-contractions). Thus (10) also bounds $T$ below.

## 5. The gain and the uniform quantifiers

Eventually $D_d\ge d^5$. Just the monomials on $d^5$ variables give
$$
          \dim R_n\ge\binom{n+d^5-1}{d^5-1}
                    \ge (n/d^5)^{d^5-1}
                    \ge a^{(d^5-1)/2}.
$$
Here $n\asymp a/d$ along the chosen subsequence and $d=O(\log a)$. The losses in (7) and (10) together are at most $a^{O_r(1+d^2)}$. Hence $T\ge a^{d^3}S$ eventually, contradicting (3) for failures of the first line of (2). This proves the existence of its uniform constants.

Increase the onset so that the gains in (2) imply (1) wherever they apply. Only the finitely many $1\le g<g_r$ remain for $b\le a^2$. Take a common onset and a positive minimum of the deficit allowances in the [fixed-gap theorem](../linear-sites/Proof.md#1-statement) for these gaps and in (2), also ensuring $\eta_r\le1$. The large-$b$ comparison in Section 2 completes the proof. $\square$

## 6. A family with nonzero source and increasing gap

For $r=2$ let $a$ grow and take $g$ equal to $\lfloor\log a\rfloor$ or that integer plus one, so that $b=a+g$ is even. Put $d=g+2$ and $c=b+1$. Fix $0<\rho<\min(\eta_2,1/10)$ and choose a positive multiple $E$ of four within twelve of $\rho a$ such that $a+2d-2+E$ is divisible by three. Put
$$
 m=(a+2d-2+E)/3,\qquad
              \lambda=((c+3)^m,c^{a-3-m},c-E,0,0).
$$
The total size is $ab$ and the deficit in (1) is exactly $E$. We have $a\ge d+7E/2+56$ eventually. The [finite source construction](../linear-sites/Proof.md#8-a-finite-nonvanishing-statement-for-two-missing-rows) therefore gives $S>0$. The first line of (2) applies eventually, with $E/a\to\rho$ and $g\to\infty$. The family requires no numerical estimate of $\eta_2$ to establish existence. It does not specify how large $a$ must be for the comparison.

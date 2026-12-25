# The half-height boundary at an even reference width

Research draft of 25 December 2026, developed with OpenAI Codex. This proposed proof and its project inputs await independent review and formal verification. We work over $\mathbb C$.

## 1. Statement

Fix $r\ge2$ and $g\ge1$. Put
$$
        b=a+g,\qquad d=r+g,\qquad c=b+r-1 .
$$
Take $c$ **even**. For $\lambda\vdash ab$ with at most $a$ rows pad to length $a$ and set
$$
   E=\sum_{i\le a-r}(c-\lambda_i)_+,\qquad
   h=\#\{i\le a-r:\lambda_i>c\},\qquad
   S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Write $D_t=\binom{2t-1}t$.

**Theorem 1.** For sufficiently large $a$, if $S>0$ then
$$
                     2h\le a+r(d-1)+D_r+2E .                       \tag{1}
$$
There are constants $\eta,C>0$ depending only on $r,g$ such that for all sufficiently large $a$ of the indicated parity,
$$
           \boxed{\qquad E+(a-2h)_+\le\eta a
                          \quad\Longrightarrow\quad
                          T\ge C a^5 S .\qquad}                    \tag{2}
$$
The last $r$ rows can all be empty. Neither the deficit allowance nor the onset has a numerical value here. The proof needs $g$ fixed. This treats an even-width range near the upper bound (1). The [odd-width comparison](../wide-sites/Proof.md#1-results) uses only the deficit condition and allows varying $g$. The unrestricted ordinary conjecture remains open in this work.

At even width the zero-degree sites may repeat arbitrarily. After transposing the excess diagram, the sites carrying just a single specified letter anticommute instead. Near equality in (1), two families therefore account for all but a small fraction of the sites. One consists of empty sites and the other of pairs involving the first letter. We use their two degrees separately to impose the remaining representation conditions. [Section 6](#6-positive-sources) supplies positive sources at this boundary.

## 2. The two families

If $\lambda_{a-r+1}\ge c$, the total excess over $c$ is at most $ab-(a-r+1)c=(r-1)(d-1)$. Thus $h$ is bounded and (1) follows eventually. We may assume the last $r$ parts $\delta$ are below $c$. Write $\Delta=|\delta|$ and let $\alpha,\beta$ list the positive excesses and deficits from $c$ through row $a-r$, in decreasing order. Put
$$
               J=|\alpha|=a+r(d-1)+E-\Delta,\qquad
               \tau=\alpha',\qquad \tau_1=h .
$$

In core dimension $t=r$ or $d$, on $n=a$ or $b$ sites respectively, use the free supercommutative algebra with generators
$$
         \operatorname{Sym}^{t-1+i-j}F\otimes
            \operatorname{Sym}^j W\otimes\bigwedge^i Y,
          \qquad 0\le j\le t-1+i                                   \tag{3}
$$
of parity **$i$** modulo two. Take highest types $\beta,\tau$ on $W,Y$ of dimensions $\ell(\beta),\ell(\tau)$. Impose the replacements $W\to F$ and contractions with $Y$ in the joint kernel, as in the [transposed model](../linear-sites/Proof.md#2-the-transposed-model). Tensor with $\mathbb S_\delta F$ and take core special linear invariants. This gives $S,T$ by the same mixed character and harmonic realization. Indeed $t+\ell(\alpha)+\ell(\beta)\le n$ on the original alphabets. Even $c$ gives symmetric site powers. Tensoring the permutation action on the excess letters by sign then gives the interchange sign $(-1)^{ii'}$ for degrees $i,i'$, with no further sign adjustment. A removed letter crosses precisely the preceding excess letters, giving the odd derivation rule. The total core degree including the auxiliary factor is $tc$.

Call a site pure when $j=0$. Use
$$
      G_t=\binom{2t-2}{t-1},\qquad B_t=\binom{2t}{t+1}.
$$
These are the dimensions of the core factors on pure empty sites ($i=0$) and pure pair sites ($i=2$). In a source monomial of weight $\tau$, exactly $h$ sites contain the first letter $y$ of $Y$. Let $s_1$ be the number with just this row letter and no other row letter. Then $s_1\le D_r+E$ by exterior multiplication on the pure ones. Counting the remaining letters gives
$$
 \Delta+\sum_{y\text{ absent}}i+
       \sum_{y\text{ present},\,i\ge3}(i-2)
                =a-2h+r(d-1)+E+s_1 .                               \tag{4}
$$
This proves (1), with $h=0$ immediate if there are no excess letters.

To prove (2), suppose it fails for every choice of constants and onset. Take a sequence with
$$
      S>0,\qquad E+(a-2h)_+=o(a),\qquad T/(a^5S)\to0 .
$$
By (1) and (4), $h\sim a/2$, $\Delta=o(a)$ and $J\sim a$. In particular the last $r$ rows are below $c$ eventually. The number of sites and total row degree outside pure empty sites and pure pairs containing $y$ are $O_{r,g}(1+E+(a-2h)_+)$. Indeed a nonpure site uses $W$ and for $i\ge3$ we have $i\le3(i-2)$.

The pure pairs containing $y$ are commuting variables on the remaining rows with $B_r$ core coordinates. Cauchy and Pieri on these rows imply that the sum of the parts of $\tau$ past index $1+B_r$ is $o(a)$. Pass to a subsequence with limits of $\tau_i/a$ through that index. Write $l$ for the number of positive limits after the first. Then
$$
    1\le l\le B_r,\qquad \tau_{l+1}\asymp a,\qquad
          \sigma=(\tau_{l+2},\ldots),\qquad H=|\sigma|=o(a).
$$
Split $Y=\langle y\rangle\oplus Z\oplus V$ with $\dim Z=l$ and $V$ for the tail $\sigma$. Use $U=\langle y\rangle\oplus Z$. Set aside the pure empty variables $p$ and the pure pairs $q$ on $y\wedge Z$. Call all other sites residual. Their number and total row, core and deficit degrees, including the auxiliary tensor, are bounded by a constant times
$$
                     M=1+E+(a-2h)_++H=o(a).                       \tag{5}
$$

## 3. A bound on the source

For $r=2$ first restrict the source by setting every empty site with one $W$ letter to zero. This restriction is injective on the solution space. Such sites are the entries $[w]$ and translate under replacements by $[x]$ for $x$ in the core. After inverting one nonzero pure empty coordinate $[x]$, simultaneous substitutions $w\mapsto w-([w]/[x])x$ set all these entries to zero. Solutions are invariant under the substitutions, first for arbitrary scalar parameters and hence on inserting these coefficients. There is no torsion in the inverted variable by the free monomial basis. Restriction preserves all row and deficit weights and highest types. In defining the residual spaces below omit these coordinates when $r=2$.

Fix counts $n_p,n_q$ for the two set-aside families and a count $u$ of pure linear sites with a letter in $U$. This last count is bounded by $(l+1)D_r$. Consider the free space of the $a-n_p-n_q$ residual sites including the auxiliary tensor, with these conditions.

* Keep highest types $\sigma,\beta$ on $V,W$, the count $u$, and total $U$ degree $J-H-2n_q$.
* For $l\ge2$ prescribe $y$ degree $h-n_q$ and allow the entire remaining $Z$ degree. For $l=1$ keep highest type $(h-n_q,\tau_2-n_q)$ for $\mathrm{GL}(U)$, interpreting a negative part as an empty space.

Take only counts for which a monomial of the required source weights can occur in the free product with $p,q$. The size bound (5) holds on these residual spaces, since (4) uses just the total row degree and the number of first letters, and the number of pairs containing $y$ and a later letter is at most $H$. Let $N$ be the largest of the indicated dimensions. Then
$$
                 S\le C_1 a^{G_r-1+l(B_r-1)+2} N .                  \tag{6}
$$
Indeed ignoring the other equations, there are $O(a^2)$ choices of counts. For each residual row weight the missing degrees among the $l$ rows of $q$ are specified separately. Hence at most $O(a^{B_r-1})$ monomials per row and $O(a^{G_r-1})$ in $p$ are available. For $l=1$ the $q$ variables all transform by the determinant of $U$, so we may retain the stated two-row highest type throughout. All the decompositions used in that case commute with $\mathrm{GL}(U)$.

Choose counts attaining $N$. Both $n_p,n_q$ are asymptotic to $a/2$, by (5) and $J\sim a$.

## 4. Filling the two degrees

Use the [normalization lemma](Slice.md#1-the-leading-space) in core dimension $d$. Its ring $R$ is polynomial in the target $p,q$ variables. Its module $\mathcal H$ retains the part of exact order $u$ in the pure linear variables on $U$ of certain solutions. Every component can be lifted back preserving types. All statements about multiplication until that last step take place in $\mathcal H$.

At the form and ordered basis supplied by [the simultaneous orbit argument](Pairs.md#1-a-balanced-choice), the lemma gives $N$ independent specialized outputs, with core degree, row degrees and site count $O(M)$. Write $L_p,L_q$ for the denominator contributions in that lemma. Define
$$
          z_0=J-H-h-n_q\ \text{ if } l\ge2,\qquad
          z_0=0\ \text{ if } l=1 .
$$
Their site count is $a-n_p-n_q-z_0+L_p+lL_q$. We describe the polynomial multipliers needed to fill the target.

* For $l=1$ the outputs are highest for $U$ of type $(h-n_q+L_q,\tau_2-n_q+L_q)$. They need $n_q-L_q$ more $q$ entries, each carrying a determinant.
* For $l\ge2$ their character on $Z$ is $\det^{L_q}$, and their $y$ weight is $\chi+lL_q$ with $\chi=h-\sum_{i=2}^{l+1}\tau_i$. Adding one entry from a $q$ row adds one to that row and one to $y$. Thus filling the row type $(\tau_2,\ldots,\tau_{l+1})$ fills $y$ exactly and uses $n_q+z_0-lL_q$ entries.

In both cases we have to add exactly
$$
                           X=n_p+g-L_p                              \tag{7}
$$
empty sites, since the site count after the pair multipliers is $a-n_p+L_p$. This accounts for the inverse row change in [Section 4 of the normalization](Slice.md#4-embedding-and-returning-to-polynomial-solutions). We have $X\sim a/2$.

For $l\ge2$ fix a common positive step $w$ for core invariants on the first $i$ rows of $q$ of rectangular row type $(w^i)$ for each $1\le i<l$. Existence follows from [the balanced planes](Pairs.md#2-bidegrees-and-evaluation). Write
$$
         \tau_{i+1}-\tau_{i+2}=w m_i+e_i,\qquad 0\le e_i<w .
$$
First multiply by the $e_i$ powers of first-$i$-row minors nonzero at the chosen tuple. This leaves the specializations independent. Reserve the powers $m_i$ of the corresponding invariant multipliers until after projection. These operations and those for $l=1$ require no later letters and preserve the applicable row additions.

It remains to fill the core type with the two bidegrees of [the form and plane argument](Pairs.md), with $X$ as above and plane degree
$$
                  Z_*=\begin{cases}
                         n_q-L_q & l=1,\\
                         \tau_{l+1}-L_q & l\ge2 .
                        \end{cases}                                \tag{8}
$$
Both $X,Z_*$ are of order $a$. Write $m$ for the common core degree of the current outputs including the small minors. Since $m=O(M)=o(a)$, there is ample room in each degree. We have
$$
                             X-l Z_*\equiv m\pmod d .               \tag{9}
$$
Indeed the final degree including the auxiliary factor is $(d-1)b+J-E+\Delta=dc$. Each reserved invariant has core degree divisible by $d$. The remaining multipliers add $(d-1)X+(d+1)l Z_*$.

Choose $x,z$ of size $O(m+1)$ satisfying (P1) of [the evaluation argument](Pairs.md#2-bidegrees-and-evaluation), by increasing $x$ by fewer than $d$ after taking the lower bounds. Multiply the current outputs by its common polynomial of bidegree $(x,z)$ and project to core special linear invariants. They retain the same independent values at the chosen $p^0,q^0$. They are consequently independent over the fraction field of $R$ by a nonvanishing coefficient minor in a monomial basis of the other variables. The projection commutes with the row conditions and keeps us inside $\mathcal H$.

Now apply the previously reserved powers $m_i$, if present. The remaining degrees $(X-x,Z_*-z)$ lie in the invariant lattice by (9) and (P1), and are of order $a$. Hence [the count (P2)](Pairs.md#3-counting-independent-multipliers) and field independence give at least
$$
                 C_2 a^{G_d-1+l(B_d-l)-(d^2-1)}N                  \tag{10}
$$
independent highest vectors with the prescribed weights. Indeed a relation among products would give a relation over $R$ among the $N$ vectors, and the scalar polynomial multipliers are independent. The highest conditions on each block together with the row additions give the highest condition on $Y$. Equivariant lifting from the component now gives genuine solutions on $b$ sites and proves the lower bound (10) for $T$.

## 5. Comparing exponents

Subtract the exponent in (6) from that in (10), obtaining
$$
          G_d-G_r+l(B_d-l-B_r+1)-(d^2-1)-2 .
$$
Since $1\le l\le B_r$ and $B_d\ge2B_r$, the term involving $l$ is at least $B_d-B_r$. The difference from that value is $(l-1)(B_d-B_r-l)$. At $d=3,r=2$ we get $6-2+15-4-8-2=5$. For $d\ge4$ use $G_d\ge3G_{d-1}$ and $B_d-B_{d-1}\ge2G_d$, by the binomial formulas. Then $2G_d-d^2-1\ge5$ at four and increases thereafter.

It follows that $T/(a^5 S)$ is bounded below by a positive constant on the extracted subsequence. This contradicts the choice in Section 2, proving Theorem 1. $\square$

## 6. Positive sources

Take $r=3$, any fixed $g\ge1$, $b=a+g$ even and $c=b+2$. For sufficiently small fixed $\rho>0$ take an even positive $E$ within two of $\rho a$. Define
$$
           h=(a+3(d-1)+E)/2,\qquad
           \lambda=((c+2)^h,c^{a-4-h},c-E,0,0,0) .
$$
Here $h$ is integral since $a+g$ is even. For large $a$ this is a partition of $ab$ with the stated $E$ and $h$. In particular $(a-2h)_+=0$. Choose $\rho$ small enough for (2).

To see $S>0$ use the normalization and projection on the source itself in core dimension three. There is one deficit letter $w$, the two rows of $U$, and no later letters. The excess transpose is $(h,h)$. In the free normalized coordinates choose $(E/2)$ copies of the empty site with positive monomial $w^2$. This is an even coordinate untouched by the pivot subtractions in the normalization lemma. It has no core letters and is independent on the normalized locus. Its power has the required deficit weight and uses zero pure linear factors. Pull it back and clear denominators as in that lemma, reserving the bounded cost for further pair multipliers. The cost in empty degree is $O(E+1)$, and no initial pairs are needed.

There remain $a-h-E/2-O(E+1)$ empty degrees and $h$ pair degrees. Apply Section 4 with core dimension three and $l=1$. The required residue follows from the final core degree $2a+2h-E=3c$. The evaluation cost in each degree is at most a constant times $E+1$. For sufficiently small fixed $\rho$ both remaining degrees after evaluation are therefore of order $a$. The component is nonzero and the invariant multipliers exist by (9) with $d$ there replaced by three. Lifting gives $S>0$ as claimed. No explicit choice of $\rho$ is asserted.

## 7. Two finite computations

For a check on the family with three missing rows, consider the cases $E=0$ and $E=2$ below. The size assumptions for the asymptotic proof are not needed for the computation. Let $n=a$ or $b$, $t=3$ or $4$ respectively and $j=t-1$. Use positive letters $X$ for the $t$ core entries and a further deficit letter if $E>0$. Set $\gamma=(c^t,E)$, dropping the trailing zero if needed. The original excess label is $(2^h)$, so after transposition two row letters suffice.

For $m\ge0$ let $\mathcal M_m$ be the monomials of degree $m$ in $X$. Use the formal series
$$
  \mathcal F=
    \frac{\prod_{u\in\mathcal M_{j+1}}(1+v y_1 u)(1+v y_2 u)}
    {\prod_{u\in\mathcal M_j}(1-vu)
     \prod_{u\in\mathcal M_{j+2}}(1-v y_1y_2 u)
     \prod_{x\in X}(1+x y_1)(1+x y_2)} .
$$
The multiplicity is the coefficient of $v^n s_\gamma(X)s_{(h,h)}(y_1,y_2)$. Indeed the first three kinds of factors enumerate (3). The mixed relation product becomes the reciprocal of $\prod(1+x y_i)$ under sign transposition of the excess alphabet, by the elementary and complete symmetric function identity. Here we use the [mixed character formula](../mixed-center/Mixed.md#1-rational-cauchy-identity) before specialization, with $\ell(\gamma)+h\le n$. The expression on the two row variables is therefore valid even when other excess types would have more than two columns.

[Direct series multiplication](source.py) groups empty factors with first-row factors and pair factors with second-row factors. It imposes the two Weyl alternations, in particular subtracting row weight $(h+1,h-1)$ from weight $(h,h)$. A [separate cycle recurrence](newton.py) takes the logarithmic derivative in $v$. For $A_n=[v^n]\mathcal F$ it gives
$$
 n A_n=\sum_{s=1}^n \left(
      h_j(X^s)+(-1)^{s-1}(y_1^s+y_2^s)h_{j+1}(X^s)
                +(y_1y_2)^s h_{j+2}(X^s)\right) A_{n-s} ,
$$
with $X^s$ denoting the variablewise powers and $A_0=\prod_{x\in X}((1+x y_1)(1+x y_2))^{-1}$.

The following values agree under both calculations, using the [five-positive-letter multiplication](target.py) and [checked-integer recurrence](cycles.cpp) for the larger target.

| $a$ | $b$ | $\lambda$ before padding | $E$ | $h$ | $S$ | $T$ |
|---:|---:|---|---:|---:|---:|---:|
| 15 | 16 | $(20^{12})$ | 0 | 12 | 11 | 1,431 |
| 19 | 20 | $(24^{15},20)$ | 2 | 15 | 569 | 14,413,839 |

For instance at $a=19$, $c=22$ and $\gamma=(22,22,22,2)$ on the source and $(22,22,22,22,2)$ on the target. The original length sums $4+15=19$ and $5+15=20$ are exactly the available site counts. The second row of the table has one deficit above the three zeros and realizes the form of Section 6. The table does not provide an onset for (2).

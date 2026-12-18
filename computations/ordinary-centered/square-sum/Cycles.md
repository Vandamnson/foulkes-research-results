# Joint estimates for permutation cycles and degree caps

Use [Concentration, (1)](Concentration.md), $G\le\log n$, and the notation of [the linear-tail cycle argument](../linear-tails/Cycles.md). All constants can depend on $r,C_0$ and on the fixed real tilt ball. This note gives the needed quantitative changes to that argument.

Write $B=D^{r-1}/(r-1)!$, $X=e^{w/D}$, $\sum_i w_i=0$ and $J=s_\beta(1^N)$. For the ordinary lower extraction
\[
       R(X)=[s_\beta(Y)]\prod_{i,j}(1-Y_j/X_i)\ h_n[h_d(X,Y)]
\]
write
\[
                  R(X)=\frac{(B g(w))^n J}{n!}\mathcal H_n(w)
\]
where $g(w)=\mathbb E e^{\langle w,U\rangle}$ on the uniform $r$-simplex of parts. We show on a fixed complex neighborhood of the real ball that for sufficiently small $c_0>0$
\[
    G\le c_0\log n\quad\Longrightarrow\quad
    |\mathcal H_n(w)|\le e^{C G},\qquad
                          \mathcal H_n(h)\ge e^{-C G}\quad(h\text{ real}).
                                                                    \tag{1}
\]
We derive a formula before imposing the smaller constant, with an explicit power saving against the losses $e^{C G}$.

## 1. Size of the ingredients

The exact cycle expansion uses, for each permutation, $s_\beta(Z_\pi-X^{-1})$ with $l$ roots of a variable $z$ in $Z_\pi$ on a length-$l$ cycle. The rule is $z^k\mapsto h_{d-k}(X^l)$ independently on each cycle. The sum over permutations equals $n!R$. As in [the contour formula](../linear-tails/Cycles.md), put
\[
   \mathcal D(f)=\frac1{2\pi i}\oint_{|u-1|=C_1/D}
                 \frac{u^{D+r-1} f(-\log u)}{\prod_i(u-X_i)}\,du,
     \quad H=\mathcal D(1),\quad L=\mathcal D/H,\quad
                 a_0=L(y),\quad V=L((y-a_0)^2),
\]
with $y=-\log u$ on the local branch and fixed $C_1$ large enough. On the stated neighborhood $H/B=g(w)+O(1/D)$, by scaling the circle as in the earlier argument, so $|H|\asymp B$. The total variation of $L$ is bounded and its support has $|y|\le C/D$. In particular $|a_0|\le C/D$, $|V|\le C/D^2$. These conclusions use only $D\to\infty$. Also $n/D\le\sqrt G$.

The extended fixed-point rule $\mathcal D(e^{(k-\mu)y})$ agrees with the actual one through $k=d$ since $D+\mu=d$. Because $k$ can now be large, keep the bound
\[
    |\text{error on }z^k|\le C B e^{C k/D}\mathbf1_{k>d}.          \tag{2}
\]
For a moved cycle of length $l$, the ordinary rule is bounded by $C^l B$ by $d\le C_0 D$, including beyond the cap. For $l=2$ it differs from $H_2$ by at most $C B|k-\mu|/D$, using the same contour up to $k=d$ and the trivial bound afterwards. Here $H_2$ is $H$ with $X$ replaced by $X^2$.

## 2. Through the rank

Let $f$ points move in $j$ cycles, and choose $s$ error letters among the fixed points. Put $p=f+s$, $F=n-p$, $M=N-p$. First take $F\ge n/2$. Use (5) of [Cycles](../linear-tails/Cycles.md) after extracting $H^F$ for the extended fixed points, and normalize the result after the other rules by $B^{j+s}J$. Concretely, split off the remaining $p$ letters $A$. For each intermediate $\rho\subseteq\beta$ the summand before the other rules is
\[
    e^{a_0(|\rho|-\mu M)}s_{\beta/\rho}(A)\,
           L^{\otimes F}\!\left[
             e^{-\mu x p_1(Y_0)}s_\rho(e^{xY_0})\right]_{x=1},
\]
where $Y_0$ consists of the $F$ logs $y_i-a_0$ minus the $r$ logs $-w_i/D-a_0$. The signs refer to the alphabet. The centering twist on the original $F$ logs uses $\sum w_i=0$.

In the terms of degree at most $M$ in $x$ use [Moments](Moments.md). Terms with $\ell(\rho)>M$ vanish. After multiplying by the skew monomials and dividing by $J$, the positive comparison measure is precisely that of the **full** rank-$N$ tableau $K$ of $\beta$, with first $M$ letters of shape $\rho$. The actual factors for the roots of unity have modulus one. Grouping by rotations of each root alphabet cancels noninteger powers. In absolute estimates only integer powers need to be evaluated. The prefactor satisfies
\[
      |\rho|-\mu M=r\mu-\sum_{i>M}(K_i-\mu).
\]
Use $S=S(K)$ and $u_i$ from Concentration. The normalized absolute bound for these degrees therefore is
\[
   C^{1+p}\mathbb E\left[
       e^{C S+C\sum_{i>M}u_i}
                  \mathbf1_{\{K_i>d\text{ on all error letters}\}}\right]
                \le e^{C G} C^{1+p} e^{-c s\sqrt{n/G}}.            \tag{3}
\]
Here (2) is absorbed by the same exponential since $\mu=O(D)$. Use $\sum_{i>M}u_i\le p+S$ and Cauchy–Schwarz with (3)–(4) of Concentration. This estimate needs no size bound on the individual intermediate $\rho$ other than the algebraic rank cutoff.

## 3. Above the rank

For any fixed $A_0>0$, the higher-degree cost in the same normalization is at most $e^{-A_0 n}$ for all sufficiently large $n$, **uniformly in $p$** with $F\ge n/2$. It is important to recombine the skew expansion for this estimate.

For $|x|=R_0>1$ define positive logs $y_i'=a_0+x(y_i-a_0)$ on the $F$ contours and subtracted logs $b_i'=a_0+x(-w_i/D-a_0)$. The function being estimated before evaluation on $A$ is
\[
     e^{-\mu(\sum y_i'-\sum b_i')}\,
                     s_\beta(e^{y'}+A-e^{b'}).                    \tag{4}
\]
This equality follows by homogeneity of each $\rho$ and gives the entire Taylor series of Section 2 in $x$. Expand by removing the subtracted alphabet last. The signed sum is over $\nu\subseteq\beta$ of $s_\nu(e^{y'}+A)$ times the skew transpose factor at $e^{b'}$, with sign $(-1)^{m-|\nu|}$. The latter removes at most $r$ boxes in each row, so $m-|\nu|\le rn$. Its absolute value is bounded by
$s_{\beta'/\nu'}(1^r)\exp(C R_0 n/D)$. The part of the twist from the $r$ subtracted logs costs $e^{O(R_0)}$.

For the other $p$ positive letters drop root phases. After division by $B^{j+s}$ the actual moved rules and error bounds cost at most $e^{C n}$ since the total available degree $m\le C nD$. This bound is independent of $R_0$. Evaluate the remaining positive character in rank $n$ using the real log tilt $v_i=D\operatorname{Re} y_i'$ on the first $F$ letters and zero on all others. The bound $\|v\|_\infty\le C R_0$ is allowed in (2) of Concentration for all sufficiently large $n$ at this fixed radius. The mean $|\nu|/n$ differs from $\mu$ by at most $r$, so, retaining the positive-log twist, the resulting bound is
\[
          J_n(\nu)\exp(C+C G R_0^2+C R_0 n/D).
\]
In particular there is no factor $e^{C R_0 n}$.

As in [the dual Pieri estimate](../virtual-tails/Translation.md),
\[
             \sum_\nu J_n(\nu)s_{\beta'/\nu'}(1^r)
                           \le2^{nr}J_n(\beta)\le e^{C n} J .
\]
For the last inequality at each of $r$ rank increases from $i$ to $i+1$, the numerator of the Weyl product is $\prod_{k=1}^i(i+1-k+\beta_k)\le ((i+1)/2+m/i)^i$ by AM–GM, and the denominator is $i!$. Since $m=O(n^2)$ this costs $e^{O(n)}$.

The $F$ contour variations cost another $e^{C n}$ independently of $R_0$. Summing the Cauchy bound above $M$ gives
\[
      \frac{R_0^{-M}}{R_0-1}
          \exp(C_2 n+C_3 G R_0^2+C_3 R_0 n/D).
\]
First choose $\log R_0$ large compared with $C_2+A_0$, since $M\ge n/3$, then use $G\le\log n$ and $n/D\le\sqrt G$. This proves the asserted estimate.


## 4. Summing the profiles

From now on normalize by $H^n J$. For $F\ge n/2$ this multiplies the preceding absolute bounds by at most $C^p B^{j-f}$. Choose $A_0$ larger than the logarithms needed to sum the $2^n$ choices of error letters and the fixed exponential $C^p$ in the higher-degree bound. In (3) the sum over all error subsets with $s\ge1$ costs at most
\[
      \sum_{s\ge1}\binom ns C^s e^{-c s\sqrt{n/G}}
                          \le e^{-c'\sqrt{n/G}}                    \tag{5}
\]
for sufficiently large $n$. For a profile $(c_l)_{l\ge2}$ with $f=\sum l c_l$ and $j=\sum c_l$, the count of permutations times $C^f B^{j-f}$ is at most
\[
       \prod_{l\ge2}\frac{1}{c_l!}
                          \left(\frac{C^l n^l}{l B^{l-1}}\right)^{c_l}. \tag{6}
\]
Since $n^2/B=O(G)$, the sum is at most $e^{C G}$. Its part with at least one cycle of length three or more is $O(e^{C G}G^2/n)$ by the geometric series over $l\ge3$. Inserting $n^{f/64}$ yields total at most $\exp(C G n^{1/32})$, so the cost of $f>n^{1/16}$ is at most $\exp(-c n^{1/16}\log n)$ and of $f\ge n/4$ at most $\exp(-c n\log n)$.

If $F<n/2$ work directly with the $n$ positive letters and the subtracted letters at $X^{-1}$ as in Section 3. The extended fixed-point rules and the errors cost at most $C B e^{C k/D}$ on a monomial, with all such exponential factors together at most $e^{C n}$. The $s$ error letters must each exceed $d$ in the rank-$n$ tableau of $\nu\subseteq\beta$. Its mean is at most $\mu$, so (4) of Concentration applies. Thus the normalized bound for the individual term is
\[
                         B^{j-f}e^{C n-c s\sqrt{n/G}} .
\]
If $s\ge n/4$ this pays even $2^n$ subset choices and the full sum in (6). Otherwise $f\ge n/4$ pays these costs by the stronger tail estimate. This completes the bounds for all terms except $s=0$, $j$ disjoint transpositions with $f=2j\le n^{1/16}$.

## 5. Quantitative main term

Let $A_\beta$ be the average of the matrices for transpositions on the $N$ coordinate letters in $\mathbf S_\beta(\mathbb C^N)$ with a unitary form. Let $W$ be the operator on the same representation acting on each weight $K$ by $e^{D^2 V S(K)/2}$. Here $S$ uses the truncated square in Concentration, including on atypical weights. Put $\Omega=n^2 H_2/(2H^2)$. We claim
\[
       \frac{n!R}{H^n J}
          = e^{a_0 r\mu}\frac{\operatorname{Tr}(W e^{\Omega A_\beta})}{J}
                             +O(n^{-1/8}e^{C G}).                 \tag{7}
\]
The normalized trace norm of $W$ is at most $e^{C G}$ by (3) of Concentration. In what follows all errors have uniform constants for the complex neighborhood in Section 1.

For the remaining $j$-transposition term, temporarily divide by $H^{n-f}B^j J$. Use the full rank-$N$ tableau law as in Section 2. The exceptional probability in (5) of Concentration pays for the factors $e^{C(1+S)}$ by Cauchy–Schwarz and (3) there. More explicitly, absorbing $\sum_{i>M}u_i\le f+S$ gives exceptional absolute cost at most $C^{1+f}e^{C G}e^{-n^{1/20}/2}$ in this normalization, which is summed with the profile weights in (6). We list the replacements on the complementary event.

* Use [Moments, (1)](Moments.md) on the first $M$ entries. This costs $n^{-1/8} e^{C(1+S)}$ before the other factors. Its leading weight uses only the first $M$ entries.
* Replace $e^{a_0(|\rho|-\mu M)}$ by $e^{a_0 r\mu}$. The exponent changes by $O(f n^{-1/4})$ since $|\rho|-\mu M=r\mu-\sum_{i>M}(K_i-\mu)$ and $|a_0|D=O(1)$.
* Replace the moved rules by evaluation at the two roots of $1$ times $H_2$ per pair. For an even pair total the exponent $k$ is the average of the two contents. By Section 1 the difference per pair after division by $B$ is $O(n^{-1/4})$. For an odd total the root phases cancel identically before either evaluation. Telescoping gives absolute error $C^{1+f} f n^{-1/4}$ before the other factors. Absolute bounds on monomials may be taken before imposing the good event, so no cancellation on a truncated signed sum is needed.

Thus the error per profile representative is bounded by $C^{1+f} n^{-1/8} e^{C G}$ in the temporary normalization, since $f n^{-1/4}\le n^{-3/16}$. The resulting weighted trace uses the first $M$ coordinates for its weight and the eigenvalues $(1,-1)$ on each remaining pair. This is the trace with the corresponding permutation matrix by first taking the fixed-coordinate torus weights, as in [the linear case, Section 5](../linear-tails/Cycles.md). Now replace the first-block weight by $W$ in the original coordinate basis. The difference in the normalized traces is bounded by the normalized trace norm of the difference of the weight operators. This is controlled by the same tableau expectation. On the good event the missing exponent is $O(f n^{-1/2})$, and off that event the same exponential moment bound applies. This gives the same claimed error with room to spare. In particular we do not use invariance of individual weights when rotating the moved pair to an eigenbasis.

The disjoint trace differs from $\operatorname{Tr}(W A_\beta^j)/J$ by $O(e^{C G} j^2/N)$ since independent transpositions overlap with probability $O(j^2/N)$, and $W$ commutes with all coordinate permutations. The count of permutations is $n^{\underline{2j}}/(2^j j!)$, with $n^{\underline{2j}}/n^{2j}=1+O(j^2/n)$. Restore the normalization and sum errors by (6), absorbing fixed exponentials in $f$ by increasing its constant. The resulting main series is that of (7), with the omitted tail negligible since $|\Omega|\le C G$ and $j>n^{1/16}/2$ there. This proves (7), using Section 4 for the discarded profiles.

On the real ball $W$ is positive definite. Its normalized trace is at least $e^{-C G}$ by Jensen and $\mathbb E S\le C G$ from Concentration. Since $A_\beta$ is self-adjoint of norm at most one and $\Omega$ is real, the normalized trace in (7) is at least $e^{-C G}$, after increasing $C$. Also $a_0 r\mu=O(1)$. On the complex neighborhood the normalized trace norm bound gives an upper bound $e^{C G}$ on the main term. Choose $c_0$ so small that $n^{-1/8}e^{C'G}=o(1)$ for the sum of the constants in the error and lower bound. This makes the error relative $o(1)$ at real tilts. Finally $(H/(B g))^n$ has modulus between $e^{-C\sqrt G}$ and $e^{C\sqrt G}$, and is positive on the real ball. This proves (1).


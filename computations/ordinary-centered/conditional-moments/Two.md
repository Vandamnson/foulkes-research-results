# One more coordinate in the transfer

Local research draft. For a partition of rank $n$ and mean $d$ write $X,X_2$ for two distinct centered weight coordinates, with $X$ removed first in forming the child $\mu$. Use the variables $D,c$ of [Radial](Radial.md), and $Z(z,t)=\mathbb E e^{zX+tX_2}$. We first give an exact identity, then the estimates on single-coordinate tilts needed for a transfer of moments.

## 1. A second distinguished site

Number the angles by $z,t$ and a remaining block of size $l=n-2$. Put $h(z)=\coth(z/2)$ and
\[
\begin{split}
 A&=\partial_z^2+((n-1)h(z)+h(z-t))\partial_z+
                                    (h(z)-h(z-t))\partial_t,\\
 B&=\partial_t^2+h(t)((n-1)\partial_t+\partial_z).
\end{split}
\]
Then
\[
\begin{split}
 \mathbb E[D e^{zX+tX_2}]&=A Z,\\
 \mathbb E[D^2 e^{zX+tX_2}]
   &=(A^2+[A,B])Z\\
   &\quad-2 h'(z)\big(Z_{zz}+Z_{zt}+(c-A-B)Z\big)
              -l h''(z)\big((l+1)Z_z+Z_t\big).                    \tag{1}
\end{split}
\]
Here $Z_t$ as a subscript means differentiation and $[A,B]=AB-BA$.

To verify this, repeat Radial with the $t$ variable held apart. Write $C_0$ for the Casimir on the remaining $l$ variables before their angles are set to zero. The full operator is $C_0+L_t+L_z$, where $L_z$ contains the second derivative and all interactions involving $z$ and $L_t$ contains the second derivative and the interactions of $t$ with the last $l$ variables. On any simultaneously translation-invariant function their restrictions at zero are $A$ for $L_z$ and $B$ for $L_t$. In particular $C_0 f$ restricts to $(c-A-B)Z$ for the full normalized character $f$ with twist $-d$. Subtracting the child operator $C_0+L_t$ from $c$ gives the first identity. For the square, apply $c-C_0-L_t$ to $L_z f$. In $C_0L_z f$, the constant coefficients in the remaining variables give $A(c-A-B)Z$. Their linear terms give $2h'(z)(Z_{zz}+Z_{zt}+(c-A-B)Z)$ by the computation in Radial with $\sum_i\partial_i=-\partial_z-\partial_t$ on the last block. Their quadratic terms give $l h''(z)((l+1)Z_z+Z_t)$. The term $L_tL_z f$ restricts to $BAZ$. Subtracting proves (1). All evaluations are away from poles, or interpreted by continuity.

## 2. A tilt close to the width threshold

Let $x=v_n(\lambda)$ and let $F\ge1$ be a reference width such that the actual normalized width is at most $(1+\eta)F$ for $0<\eta\le1/5$. In this note use $w=x/F^2$, with $w$ large and $n\eta^3\ge w$. Take
\[
                 e^t-1=(1-\eta/4)/F,\qquad M=\mathbb E e^{t X_2}.
\]
Thus $t\asymp1/F$. Give the ordinary weight law density $e^{tX_2}/M$ and denote expectations by $\mathbb E_t$. For a rank-$n-1$ label $\nu$ write $M_\nu$ for its one-coordinate moment at $t$ centered at the original $d$. We will use
\[
             \sup_{\mu\prec\lambda} M_\mu/M\le C,\qquad
                    \mathbb E_t|X_2|\le C n F\eta .                \tag{2}
\]
The same arguments work for testing a negative extreme by reversing and negating the original list, then using a determinant twist.

For the first estimate use the coupling of [Marked, Section 2](../logarithmic-traces/Marked.md) with the largest interlacing child after subtracting the smallest part from all parts. The parent's degree is at least the largest child's degree minus an independent variable of mean at most the spread divided by $n$, which is $O(F)$. By Jensen at $-t$ this gives the claim for that child. Every other child has a stochastically smaller coordinate at the same rank. Centering at $d$ on both sides cancels, with the corresponding determinant shift.

For the second estimate we need an upper moment slightly across the threshold that appears in [Chain, (2)](../balanced-flags/Chain.md). Put $s=t+\eta/F$ and write the coefficients of Section 1 there as
\[
          c_i=(e^s-1)(\lambda_i-d)_+-(1-e^{-s})(d-\lambda_i)_+ .
\]
The flag bound before normalizing exponentials gives $\mathbb E e^{s X_2}\le\mathbb E \exp(\sum c_i u_i)$ for uniform Dirichlet proportions $u_i$. We have
\[
    \max c_i/n\le1+C\eta,\quad
       0\le\sum c_i/n\le C w,\qquad \sum c_i^2/n^2\le C w,
\]
using the centered linear and quadratic sums as in Chain. Subtract $\alpha n$ from every coefficient with $\alpha=C_1\eta$ for a large enough absolute $C_1$. Jensen on the independent sum of the underlying exponentials gives
\[
       \mathbb E e^{s X_2}\le
          e^{\alpha n}\prod_i(1+\alpha-c_i/n)^{-1}.
\]
Expanding $-\log(1-v)$ at $v=c_i/(n(1+\alpha))$ with the upper bound $v\le1-c\eta$ gives
\[
       \log\mathbb E e^{s X_2}\le C(n\eta^2+w/\eta)\le C' n\eta^2 .
\]
Since $M\ge1$, convexity gives $\mathbb E_t X_2\le C nF\eta$. The negative part under the positive tilt has expectation at most $\mathbb E|X_2|\le\sqrt x\le nF\eta$. This proves (2).

## 3. Branching away the tilted coordinate first

Write $\omega$ for the interlacing label obtained when $X_2$ is removed first, and $x_\omega,c_{3,\omega},c_{4,\omega}$ for its variance parameter and one-coordinate cumulants centered at its own mean. Put
\[
   R_0=\frac{X_2}{n\sqrt x},\qquad
   v=\frac{x_\omega}{x},\qquad
   b_3=\frac{c_{3,\omega}}{x^{3/2}},\qquad b_4=\frac{c_{4,\omega}}{x^2}.
\]
Use $\beta,\gamma$ from [Correction](Correction.md), and $\mathcal E=w^{-3/2}+1/n+\eta/w$. We claim
\[
 \begin{gathered}
   |R_0|\le C/\sqrt w,\qquad \mathbb E_t|R_0|\le C\eta/\sqrt w,\\
   |v-1|\le C/w,\quad |b_3|\le C/\sqrt w,\quad |b_4|\le C/w,\\
   \mathbb E_t\big(|v-1|+|b_3-\beta|+|b_4-\gamma|\big)
                                                    \le C\mathcal E . \tag{3}
 \end{gathered}
\]
The first two lines follow from (2), interlacing and Contour. For the last line, if a statistic $f$ on children has one-box Lipschitz constant $L$, then
\[
         \mathbb E_t|f-f_0|\le\mathbb E |f-f_0|+L\mathbb E_t X_2
\]
for every constant $f_0$. Indeed $L X_2-|f-f_0|$ is increasing in the removal coordinates and is positively correlated with $e^{tX_2}$ by the association argument of Chain. For the three normalized statistics the Lipschitz constants from [Potential, Section 1](Potential.md) are at most $C/(n F w)$, $C/(n F w^{3/2})$ and $C/(n F w^2)$ respectively. Their ordinary mean absolute deviations from $1,\beta,\gamma$ are at most $C/n$ by the same section. Apply (2) to prove (3).

These estimates hold uniformly with the assumed width at most $(1+\eta)F$, even when the test moment has already grown exponentially with the rank.


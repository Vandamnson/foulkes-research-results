# Mixed characters with two sets of exceptional rows

Local research draft, 14 December 2026. Let $r+s\le n$, $\ell(\alpha)\le r$, $\ell(\beta)\le s$. Use nonnegative integer base $c\ge\beta_1$ (zero if the list is empty) and write
\[
   \lambda=(c+\alpha_1,\ldots,c+\alpha_r,c^{n-r-s},
                               c-\beta_s,\ldots,c-\beta_1)
                                  \vdash n(d+c),\quad d\ge0 .
\]
Put $\epsilon=(-1)^c$, and let $F_n^\epsilon$ mean the character of symmetric power $n$ if $\epsilon=1$ and exterior power $n$ if $\epsilon=-1$. For alphabets $X,Y$ of lengths $r,s$, put
\[
    P(X,Y)=\prod_{i,j}(1-x_i y_j),\qquad
    W_d(X,Y)=\sum_{j\ge0}h_{d+j}(X)h_j(Y).
\]

**Identity.**
\[
           [s_\lambda]h_n[h_{d+c}]
          =[s_\alpha(X)s_\beta(Y)]\,P(X,Y) F_n^\epsilon[W_d].       \tag{1}
\]
At each $Y$-degree only finitely many terms are involved. The sign in $\epsilon$ refers to the determinant on the sites. The polynomial $P$ removes contractions between the two sets of auxiliary letters.

## 1. Rational Cauchy identity

We include a proof of the mixed version of the Cauchy identity used here. Write $Z=(z_1,\ldots,z_n)$ for the site torus, and $s_{[\alpha,\beta]}(Z)$ for the rational character of highest weight
$(\alpha,0^{n-r-s},-\beta_s,\ldots,-\beta_1)$. Then
\[
 \sum_{\alpha,\beta} s_\alpha(X)s_\beta(Y) s_{[\alpha,\beta]}(Z)
   = P(X,Y)\prod_{i,j}(1-z_i x_j)^{-1}
                    \prod_{i,j}(1-y_j/z_i)^{-1}.                  \tag{2}
\]
To verify (2), expand the rational Weyl numerator in column groups of sizes $r,n-r-s,s$, with rows split correspondingly as $U,W,V$ in the inherited order. With $\Delta(Z)=\prod_{i<j}(z_i-z_j)$, the three alternants are
\[
  \Delta(U)s_\alpha(U)\prod_{u\in U}u^{n-r},\qquad
  \Delta(W)\prod_{w\in W}w^s,\qquad \Delta(V)s_\beta(V^{-1}),
\]
respectively. Sum on $\alpha,\beta$ by ordinary Cauchy. Each signed term gains the two reciprocal products in (2) on $U$ and $V$, respectively, with the Schur factors removed.

Clear the two reciprocal products on the **whole** alphabet $Z$. The resulting alternating numerator is polynomial in each $z_i$ of degree at most $n-1$. For an index in $U$ its lowest possible exponent is $n-r-s$ and its highest is $n-1$. On $V$ the corresponding bounds are zero and $s-1+r$, and on $W$ they are zero and $n-1$. Thus dividing by $\Delta(Z)$ gives a constant with respect to $Z$. Evaluate at
$Z=(1/x_1,\ldots,1/x_r,W_0,y_1,\ldots,y_s)$ with $W_0$ generic. Only the term with $U=X^{-1}$, $W=W_0$, $V=Y$ survives. Its row factors remaining after clearing are
\[
   \prod_{u,v}(1-v/u)^2\prod_{w,u}(1-w/u)\prod_{w,v}(1-v/w).
\]
The cross Vandermondes divided by $\prod_u u^{n-r}\prod_w w^s$ cancel all but one factor for each $u,v$, giving $P(X,Y)$. This proves (2).

## 2. Balanced weight and permutations

Twisting the rational representation by $\det^c$ gives the polynomial label $\lambda$. The weight $((d+c)^n)$ then corresponds to $(d^n)$ in the rational representation, and its invariant multiplicity is the multiplicity of the character $\operatorname{sgn}^c$ on that latter weight. As usual this invariant multiplicity in the polynomial representation is $[s_\lambda]h_n[h_{d+c}]$ by matrix Cauchy.

The product of reciprocal factors on the right of (2) is the character of the symmetric algebra on $X\otimes\mathbb C^n\oplus Y\otimes(\mathbb C^n)^*$, now using letters also for the auxiliary spaces. The identity of characters is an identity in the representation ring in each bidegree, so one may take the specified site weight and then its permutation character, even though the two actions need not commute on the entire algebra. The indicated weight space is stable under permutations. At a single site of weight $d$ the positive degree is the negative degree plus $d$, yielding $W_d$. At all sites the space is its $n$-fold tensor product, with the usual permutation of factors. Extracting the trivial or sign character gives exactly $F_n^\epsilon[W_d]$. The polynomial $P$ is a virtual character of the auxiliary spaces alone. This proves (1).

In the usual cycle expansion a cycle of length $l$ has sign factor $\epsilon^{l-1}$ and contributes $W_d(X^l,Y^l)$ with each letter raised to that power. In particular $c$ odd does not give a global minus sign.


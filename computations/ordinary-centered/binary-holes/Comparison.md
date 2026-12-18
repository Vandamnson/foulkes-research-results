# Odd common lengths with bounded changes outside the first two rows

Local research draft, 15 December 2026. This is an algebraic treatment of part of the exterior boundary left by [the repeated even row argument](../critical-count/Comparison.md). The two large rows need not be equal. No limit of the site count is used.

## 1. Statement

Fix $q\ge1$, an odd $c\ge1$ and two fixed partitions $\rho,\beta$ of lengths $r,l$, with $\beta_1\le c$ if present. Put $b=a+q$ and
\[
   \lambda=(c+A,c+B,c+\rho_1,\ldots,c+\rho_r,
                       c^{a-2-r-l},c-\beta_l,\ldots,c-\beta_1)
                                       \vdash ab
\]
with $A\ge B\ge \rho_1$ (use zero if empty). Write $p=|\rho|$, $e=|\beta|$, $k=A-B$, $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$.

**Proposition.** For all sufficiently large $a$, uniformly in $A,B$, we have $S\le T$. In fact if $c\ge3$ and $S>0$, then $T>S$ eventually. For $c=1,p=0$ there is equality. Thus one may fix a bound on $c$ and on the total absolute changes from $c$ outside the first two rows and take a finite union. For even $c$ use [the preceding result](../critical-count/Comparison.md).

## 2. Binary characters

Denote by $U_j=\operatorname{Sym}^j\mathbb C^2$ the binary $SL_2$ module with weights $z^{j},z^{j-2},\ldots,z^{-j}$. Use a small positive alphabet $P$ of length $r$, a deficit alphabet $Y$, and set $X=(z,z^{-1})$. Use the notation $\eta$ for the requested deficit label and $(n,f)$ for the number of sites and the degree. The two cases are
\[
 \begin{array}{c|ccc}
        & n& f& \eta\\ \hline
     S  &a&b-c&\beta\\
     T  &b&a-c&(c^q,\beta).
 \end{array}
\]
After the binary separation, the multiplicity is the $U_k$ coefficient of the following virtual $SL_2$ character, with the indicated two Schur extractions:
\[
 \begin{split}
 [s_\rho(P)s_\eta(Y)]\quad
 &\prod_{x\in X,i}(1-P_i/x)
       \prod_{x\in X,j}(1-xY_j)\prod_{i,j}(1-P_iY_j)\\
 &\qquad \cdot
 \bigwedge^n\!\left(
     \bigoplus_{i,j\ge0}
       U_{f-i+j}\otimes\operatorname{Sym}^i P\otimes
                                \operatorname{Sym}^j Y\right).       \tag{1}
 \end{split}
\]
A summand with $f-i+j<0$ is omitted. Indeed the odd sign in [the mixed character identity](../mixed-center/Mixed.md) gives the exterior power. The first product is the positive Weyl factor crossing the two binary letters and the smaller positive ones. The other products remove contractions. Before specializing to $SL_2$ the binary degree is always $nf+|\eta|-p=A+B$, so extraction at the difference $k$ identifies the desired pair. The parity of every binary weight in (1) is that of $k$. The hypotheses for the mixed identity hold whenever the displayed partition is defined and $c\le a$.

## 3. Complementary exterior powers

Call a site colored if $i+j>0$ in (1). Put
\[
              E=p+|\eta|,\qquad h=f+1-n+E,\qquad D=E+h .
\]
At most $E$ sites can be colored. At $s$ colored sites the uncolored factor is $\bigwedge^{n-s}U_f$, zero unless $f+1-n+s\ge0$. In particular the coefficient vanishes if $h<0$. Otherwise this factor is isomorphic to $\bigwedge^{h-E+s}U_f$ by the exterior complement, since $U_f$ is self-dual with trivial determinant on $SL_2$.

At the maximum $s=E$ each colored site uses exactly one letter, and the prefactor of (1) contributes only its constant. Exterior Cauchy gives the corresponding binary character
\[
           L_{n,f,\eta}=\bigwedge^h U_f\ \otimes\
                  \mathbf S_{\rho'}U_{f-1}\ \otimes\
                  \mathbf S_{\eta'}U_{f+1}.                         \tag{2}
\]
Here primes mean transpose partitions. Formula (2) holds for large $a$ with $h\ge0$, taking $f\ge1$. It is genuine. All other terms in (1) are signed combinations with at most
\[
                         (h-E+s)+s\le D-2
\]
binary factors $U_{a+O(1)}$ in tensor degree, together with factors of bounded weight. More precisely, expand the fixed exterior powers and the Schur functors by the permutation formula. A cycle of length $j$ on equal factors gives the character $U_{a+t}(z^j)$ and consumes tensor degree $j$. The number of terms, dimensions of the extra bounded factors, absolute scalar coefficients and shifts $t$ are bounded independently of $a$. This follows because $E,h$ are fixed, the relevant alphabets have fixed lengths and only $i+j\le E$ occurs. The prefactor uses a bounded number of binary defining characters. Each term is symmetric in $z,z^{-1}$ and all weights have the required parity, by homogeneity or the action of the central element $-1$.

Use subscripts $S,T$ on $E,h,D$. They satisfy
\[
 \begin{split}
 E_S&=p+e,& h_S&=p+e+q-c+1,\\
 E_T&=p+e+qc,& h_T&=p+e+(q-1)(c-1),\\
 D_T-D_S&=2q(c-1).
 \end{split}                                                       \tag{3}
\]
In particular $k\le D_S a+O(1)$ whenever $S>0$, and $S=O(a^{D_S})$ if $h_S\ge0$. The crude dimension bound follows directly from the bounded expansion. For (2) the identity-permutation contribution is
\[
       C_{n,f,\eta}\, U_f^{\otimes h}\otimes
              U_{f-1}^{\otimes p}\otimes U_{f+1}^{\otimes|\eta|},
   \qquad C_{n,f,\eta}=\frac{f^{\rho'} f^{\eta'}}{h!\,p!\,|\eta|!},  \tag{4}
\]
where $f^\nu$ counts standard tableaux, distinguished from the degree parameter $f$. This is the identity term of the permutation character formula for Schur functors, taking $f^\varnothing=1$.

## 4. Applying the binary estimates

At $c\ge3$ we can assume $h_S\ge0$. Then $D_T\ge5$. Indeed $D_T-D_S\ge4$, and $D_S=0$ would require $p=e=0$ and $q=c-1$, in which case the difference is at least eight. The support of $S$ is separated from $D_T a$ by order $a$. By [the bulk estimate](Bulk.md), at every sequence with $S>0$ and $k/a$ convergent the target is bounded below by a positive constant times $(k+1)a^{D_T-3}$. This exceeds $O(a^{D_S})$. The conclusion holds uniformly by passing to subsequences.

At $c=1$ the list $\beta$ is a column of length $l=e$. Now $D_S=D_T=D=2(p+l)+q$. For $p=0$ use the exact equality in [Edge](Edge.md). When $p>0$ the identity constants have ratio
\[
                       C_T/C_S=\prod_{i=1}^q\frac{p+l+i}{l+i}>1.   \tag{5}
\]
If $D=3$ use [Edge, Section 3](Edge.md). If $D=4$ then $p=1,l=0,q=2$. In each of the two leading terms there is the single factor $U_{f-1}$ from $\rho'=(1)$, so no nonidentity permutation term has two even cycles. Thus [Bulk](Bulk.md) applies for $D=4$ as well as for $D\ge5$. On any subsequence where $k/a$ tends to a point of $[0,D)$, both leading constants multiply the same strictly positive limiting factor after normalization. Equation (5) gives strict comparison. If a sequence of failures remains, $S>0$ and after passage to a subsequence $k/a\to D$. The exact edge argument of [Edge, Section 2](Edge.md) gives weak comparison there. This proves the proposition.


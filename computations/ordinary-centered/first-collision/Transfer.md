# A kernel formula for any number of free donor slots

Research note in characteristic zero. We give a description by divisibility at one site in all degrees, and a closed character formula in the first possible transverse degree. This includes a failure of the proposed low-degree derivative formula if that formula is extended past its stated range. It does not disprove the ordinary Foulkes comparison.

## 1. The transfer and the first possible loss

Let $p\ge3$ and $k\ge0$, put $n=p+k$, and polarize a donor of degree $n$ once into each of $p$ centered vector positions. Equivalently apply
\[
              \mathcal T_{p,k}=\prod_{i=1}^p(z_i\cdot\partial_x),
              \qquad \sum_i z_i=0 ,
\]
leaving $k$ slots of the donor unfilled. Use arbitrary site degree $D\ge0$ and coefficients invariant under permutation of the positions. Write $V$ for the letter space and $R_p(D)$ for that degree of the centered ring. The domain is $\operatorname{Sym}^n V\otimes R_p(D)$.

Split off the first letter, writing $x=(x_0,X)$ and $z_i=(u_i,v_i)$. The transverse degree $t$ is the total number of letters in $X$ and all $v_i$. For a highest weight $\lambda$ this is $|\lambda|-\lambda_1$. Both the number of sites and the number of letters can vary. Put
\[
       r=k+1,\qquad
       m_p(e)=[q^e]\prod_{i=2}^p(1-q^i)^{-1}
\]
with value zero in negative degree.

**Claim.** The kernel is zero for $t<r$. Among the irreducible constituents of the kernel with exactly $r$ boxes below the first row, the entire answer is
\[
                 m_p(D-pr)\ \mathbf S_{(n+D-r,r)}V.                \tag{1}
\]
Interpret the right side as zero if the coefficient is zero or the alphabet is too small. The first possible site degree is $D=p(k+1)$. At that degree there is one copy on any alphabet of at least two letters.

In particular, at $k=1$ the derivative calculation in [the comparison at three times the smaller degree](../triple-degree/Derivative.md) ends at $D=2p-1$. At $D=2p$ there is a new copy of $(3p-1,2)$. All terms in the former formula contain a rectangle with second part $p+1$. They cannot account for this copy. In arbitrary later degrees the whole multiplicity at second weight two is $m_p(D-2p)$.

## 2. A triangular system over the fraction field

Use the polynomial ring of the centered positions, eliminating one position by their sum, and initially invert all $u_i$. Put $s_i=v_i/u_i$. For any list $s$, denote by $e_j(s)$ the sum of the symmetric products of $j$ distinct entries, and by $h_j(s)$ the sum of the symmetric products with repetition. Both take the value 1 for $j=0$. A product of vectors acts on the slots of a symmetric form by contraction, denoted by $\lrcorner$. No factorial is included. Thus
\[
      \bigg(\sum_{j\ge0}e_j(s)q^j\bigg)
      \bigg(\sum_{j\ge0}(-1)^j h_j(s)q^j\bigg)=1
\]
in the completed symmetric algebra on the transverse vectors.

Write the donor polynomial uniquely as
\[
     F(x;z)=\sum_{j=0}^n\binom nj x_0^{n-j} f_j(X,\ldots,X;z) ,
\]
where $f_j$ is symmetric multilinear in the $j$ indicated slots. Its coefficient has degree $D$ in the positions and transverse degree $t-j$ there. Take $f_j=0$ if $j>t$. After polarization on the positions, evaluate the remaining $k$ slots at $(1,w_1),\ldots,(1,w_k)$ with independent $w_i$. Divide by the common nonzero factor $\prod_i u_i$ and ignore the overall transfer normalization. The expansion is the sum over subsets of all $n$ slots, feeding their transverse components into the form with that many slots. The binomial coefficients have exactly canceled the averaging denominators.

The coefficient using a given subset of $h$ free arguments is therefore the evaluation of
\[
                  \sum_{j=h}^n e_{j-h}(s)\lrcorner f_j .             \tag{2}
\]
The transfer vanishes precisely when (2) is zero for $0\le h\le k$. Testing only at first coordinate one loses nothing by multihomogeneity. The coefficient of $f_h$ is the identity. For $t\le k$ descending induction gives zero. For $t=r$ the unique solution below the top term is
\[
                  f_{r-l}=(-1)^l h_l(s)\lrcorner f_r
                      \qquad(0\le l\le r).                       \tag{3}
\]

## 3. Returning to polynomials

At $t=r$, $f_r$ depends only on the scalar coordinates $u_i$ besides its donor slots. The $u_i$ are pairwise nonassociate linear primes in the centered polynomial ring since $p\ge3$. At the divisor $u_i=0$ every other denominator is invertible in the localization. Among the terms of $h_r(s)$ the only term with denominator $u_i^r$ is $s_i^r$.

More precisely suppose the minimum order of the coefficients of $f_r$ along $u_i=0$ is $c<r$. After factoring out $u_i^c$, the leading form evaluated on $r$ copies of $v_i$ is nonzero modulo $u_i$. Indeed eliminate a different position and use independence of $v_i$ from the scalar coordinates. Thus $f_0$ in (3) has order $c-r<0$. This is impossible for a polynomial. The converse is immediate from (3). Consequently the allowed top terms are exactly
\[
               f_r=\bigg(\prod_i u_i\bigg)^r A(u_1,\ldots,u_p)
\]
with $A$ an arbitrary symmetric degree-$r$ donor form whose coefficients are symmetric scalar polynomials in the $u_i$ of degree $D-pr$ on their sum-zero hyperplane. Formula (3) recovers all their polynomial lifts. By elementary symmetric polynomials, the scalar coefficient ring is polynomial with generator degrees $2,\ldots,p$.

The kernel is invariant under all letter changes. In transverse degree $r$ the raising operations into the first letter must vanish since the lower degrees are zero. Under the transverse general linear group, (3) realizes only the symmetric degree-$r$ representation with the multiplicity just computed. Its transverse highest vectors are thus full highest vectors of weight $(n+D-r,r)$, and all highest vectors of that transverse size occur this way. This proves (1).

For example with two letters, $k=1$ and $D=2p$, write $x=(x_0,x_1)$, $z_i=(u_i,v_i)$ and $[x,z_i]=x_0v_i-x_1u_i$. The element is
\[
 x_0^{p-1}\bigg(\prod_i u_i^2\bigg)
                 \sum_{i\le j}\frac{[x,z_i][x,z_j]}{u_i u_j} .
\]
It is polynomial term by term. At $x=(1,0)$, take scalar coordinates $(1,\ldots,1,-(p-1))$ and second coordinates $(1,-1,0,\ldots,0)$. Its value is $(p-1)^2$.

## 4. A single divisibility test in all remaining weights

For arbitrary $t$ prescribe the polynomial forms $f_j$ for $j\ge r$, with the indicated degrees and symmetry. The unique rational solution in Section 2 has poles only at the $u_i$. Fix one index $i$ and work in the localization at the prime $(u_i)$. Define
\[
    g_h=\sum_{j\ge h}e_{j-h}(s_{\ne i})\lrcorner f_j
                \qquad(0\le h\le n).
\]
The entries with $h\ge r$ are already known and regular there. The change from $f$ to $g$ is unit triangular with regular inverse in this localization. Splitting off the entry $s_i$ in (2) gives the exact recursion
\[
                 g_h=-s_i\lrcorner g_{h+1}\qquad (0\le h<r).
\]
It follows that a polynomial lift exists precisely when
\[
                 v_i^{\,l}\lrcorner g_r\ \in\ (u_i^l)
                   \qquad (1\le l\le r)                            \tag{4}
\]
in the localization, componentwise in the remaining slots. Symmetry makes one choice of $i$ sufficient. Necessity follows from the recursion. For sufficiency all $g_h$ and hence all $f_h$ are regular along the selected divisor and by symmetry along every possible pole. Since the denominators are products of these linear primes, the coefficients are polynomials. Their prescribed total degrees and invariance follow from uniqueness. To use ordinary polynomial arithmetic in (4), one can multiply $g_r$ by the product of all $u_j$ with $j\ne i$, a unit at this divisor.

Thus (4) avoids assuming that the kernel stays within any fixed list of two-row shapes. Above the first transverse degree its contractions can cancel between several top coefficients. A closed multiplicity formula in those degrees and an ordinary comparison using this description remain open.

[Integer polarizations and binary ranks](witness.txt) and [checks across numbers of donor slots](slots.txt) accompany this argument.

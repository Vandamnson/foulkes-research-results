# One determinant for several symmetric groups of letters

This lemma is used in the [ordinary comparison](Proof.md). Work over $\mathbb C$, at site difference $d\ge2$ with core $H$ of dimension $d$, and negative letters in a space $X$ of dimension $r$. A one-site bracket $[f]$ is linear in its argument. Brackets of monomials of positive degree minus negative degree $d$ freely generate a polynomial algebra. Site degree counts brackets. We use the [raising and contraction operators](../pencil-lift/Proof.md#2-the-spaces-and-the-counts), which act as derivations, applying their one-site operators inside each bracket.

## 1. The map to be lifted

Take a positive multiple $m$ of $4d$. On $2m$ labelled positions use one alternating column of positive letters $z$, with the first $m$ positions also carrying an extra positive letter $y$ each. On the first $m$ positions take one negative letter $x$ each, and on the last $m$ a symmetric pair $x,x'$ each. The formal product is the alternation in $z$ of
$$
                \prod_{\rm first} Y_{zy,x}
                           \prod_{\rm last}Y_{z,xx'} .                            \tag{1}
$$
The $Y$ are formal generators, symmetric within each set of positive and negative letters in one factor. We allow arbitrary tensors in the extra letters and in the negative letters.

For reading, measure bidegree $(s,t)$ by the number of positive letters outside $H$ and the number of negative letters. Kill brackets with $s>0,t=0$ or $(s,t)=(1,1)$. On the surviving brackets of this construction use
$$
 [A]\mapsto G(A),\qquad [Bzyx]\mapsto P(B)Y_{zy,x},\qquad
                 [Czxx']\mapsto J(C)Y_{z,xx'} ,                                \tag{2}
$$
where $G,P,J$ are independent arbitrary functionals on the symmetric powers of $H$ of degrees $d,d-1,d+1$ respectively.

**Lemma.** There is a lift killed by all positive-negative contractions and by raising every extra positive letter and every first-column letter to $H$. It uses an even number $n_0$ of sites and transforms on $H$ by $\det^{n_0}$, where
$$
            n_0\le 2m+\max(r,m)+7d+2\lceil\sqrt m\rceil+5 .                       \tag{3}
$$
After killing the indicated brackets only the bidegrees in (2) occur. There is a spanning family of tensor spaces of extra letters on each of which the lift reads as (1) times a common nonzero polynomial in $G,P,J$. Within each such space the site count and the polynomial are fixed. The construction intertwines the smaller letter groups. The statement allows maps that send (1) to zero when its own alternation or site symmetries make it zero.

## 2. Dividing the extra positions

Put $u=\lceil\sqrt m\rceil$ and $U=4d+u$. The extra positions are spanned by tensors with the following symmetries, allowing all permutations of positions.

* There are $j\le u$ disjoint symmetric groups of lengths $m_i$ divisible by $4d$, with sum $s$. We call their positions marked.
* The remaining $t=m-s$ positions are alternating in at most $U$ columns. In particular $t$ is divisible by $4d$.

To see this, take a partition of $m$. While its first part $a$ is at least $U$, remove a horizontal strip of length $4d\lfloor a/(4d)\rfloor$ by taking the bottom boxes in that many rightmost columns. The remaining heights are still decreasing weakly. Each removal costs at least $u$ boxes, so at most $u$ are needed. By horizontal Pieri the module for the original partition occurs in the tensor product of these symmetric powers and the module of the remainder. The latter embeds in the tensor product of exterior powers for its columns, by its alternating highest tensor. Place permutations of any embedded copy span the isotypic part in the labelled tensor power by Schur–Weyl duality. This proves the spanning claim.

First put one repeated letter $w_i$ on all positions of the $i$th marked group. Use unmarked letters $y$ in another alphabet and keep the first-column letters separate. Write $K=H\oplus\langle w_1,\ldots,w_j\rangle$. Polarization in each $w_i$ and identification of the smaller positive alphabets will be done at the end.

## 3. The common correction vectors

Choose the following forms, where the subspace conditions can be imposed after writing the equivariant formula with coefficients in symmetric powers of $K$.
$$
 F\in\operatorname{Sym}^d K,\qquad
 f_i\in\operatorname{Sym}^d(H\oplus\mathbb Cw_i),\qquad
 f\in\operatorname{Sym}^{d-1}H,\qquad h\in\operatorname{Sym}^{d+1}H .
$$
Put
$$
           R=2\left\lceil\frac{\max(r,s+d)}2\right\rceil,\qquad
                         Q=[F],\qquad V_x(z)=[Fzx].
$$
Use the following columns in the determinant on the $2m$ first-column letters, keeping the order of (1).
$$
 \begin{array}{ll}
  Q[f_i z x]-[f_i]V_x(z) &\text{marked, group }i,\\
  Q[f y z x]-[f y]V_x(z) &\text{unmarked},\\
  Q[h z x x']-[h x]V_{x'}(z)-[h x']V_x(z)&\text{last }m .
 \end{array}                                                                    \tag{4}
$$
Multiply the determinant by $Q^{R-2m}$. As in the [hook construction](../hook-rank/Proof.md#the-common-correction-vectors) the result is polynomial. Indeed every correction belongs to the span of $r$ columns $V_x$ for basis letters $x$. Terms taking corrections in more than $r$ columns are zero. Expand before dividing. The site count is $2m+R$ and the degrees in $F,f_i,f,h$ are $R,m_i,t,m$ respectively. Contractions against first-column letters vanish by cancellation within each column.

There is an additional rank constraint. **Every pair of contractions against the unmarked $y$ letters kills this determinant.** A derivative of the second line that is not zero replaces the column by a scalar times $Q[fz]$. Two such replacements give proportional columns. The same column cannot be differentiated twice. These identities hold before polarization and persist after division because the operators kill $Q$.

### Coefficients

Polarize the result in the forms. Describe the coefficient tensor by its polynomial in functionals $D,E_i,B,J$ for $F,f_i,f,h$. Insert
$$
        I_{R-s}(D|_H)\ \prod_{i=1}^j L_{m_i}(D|_{H+\mathbb Cw_i},E_i)
                            \ \Phi_t(B,J)\ I^+_s(J).                            \tag{5}
$$
Here $I_{R-s}$ is a nonzero [ground invariant](../unequal-rows/Ground.md) at $R-s\ge d$ even sites of degree $d$. Each $L_{m_i}$ is the [pencil polynomial](../pencil-lift/Pencil.md#2-a-polynomial-on-a-pencil). It has degree $m_i$ in each argument, transforms by the $m_i$th determinant power under changes of the two arguments, and is killed by raising $w_i$ to $H$. Its $w_i$ degree is $m_i$ and its $H$ exponent is $2m_i-m_i/d$. On arguments $G,\widehat P_i$, with $\widehat P_i$ reading exactly one $w_i$ and then applying $P$, its value is a nonzero polynomial. We extend $G$ by zero on terms containing any $w_i$.

For $I^+_s$ take a power of the [degree $2d$ invariant](../even-quarter/Core.md#2-a-supply-of-invariant-factors) on forms of degree $d+1$ in dimension $d$, of total exponent $(d+1)s/d$. For $\Phi_t$ we need a polynomial of degree $t$ in each argument with exponent $2t$. At $d\ge3$ use the product of the same constructions for degrees $d-1,d+1$. The binary words fit because $2^{d-2}\ge d$ for $d\ge4$, and at $d=3$ the degree-two case uses two squared determinants. At $d=2$ the words still work for degree three. For $\Phi_t$ in this dimension use the $t/2$ power of the following polynomial. In a basis let $B=(b_1,b_2)$, put $v=(-b_2,b_1)$ and take the determinant of the symmetric bilinear form $J(v,\cdot,\cdot)$. This has degrees $(2,2)$ and exponent four since under a change $M$ of the letters, $v$ changes by $\det(M)M^{-1}$. It is nonzero for the sum of the two cubes and $v=(1,1)$. Zero powers are interpreted as one.

Thus (5) is killed by raising every $w_i$ to $H$, has total marked degree $s$ and has $H$ exponent
$$
             (R-s)+(2s-s/d)+2t+(d+1)s/d=R+2m .
$$
The identity with two unmarked contractions still holds. The same $f$ in every unmarked position was used **before** polarization.

## 4. Imposing the remaining equations

Take $n_C=2\lceil d/2\rceil$ extra sites with a ground polynomial of character $\det^{n_C}$ on $H$. For contractions $C_{av}$ of $y_a$ against $x_v$, use the [polarization formula](../staged-lift/Proof.md#4-using-the-existing-ground-factors) only through order one. Explicitly, if the input is $T$ and the ground polynomial is $D_C$, take
$$
               D_C T-\sum_{a,v}D_{C,av}C_{av}T ,
$$
where $D_{C,av}$ replaces one argument of the symmetric polarization of $D_C$ by $[\,\cdot\, y_a x_v]$. The two-derivative identity and $C_{bj}D_{C,av}=\delta_{ba}\delta_{jv}D_C$ give the required cancellation. No first-column letter occurs in $D_{C,av}$.

For the contractions of $K$ against $X$ use $n_B=2\lceil(d+j)/2\rceil$ sites with the [dual construction on the entire orbit span](../pencil-lift/Pencil.md#the-core-contractions-with-a-nontrivial-coefficient-space). In that proof the required rank is $\dim K$, and $n_B\ge d+j$ gives the same independence by varying the negative array. The initial coefficient is a ground invariant on $H$ alone. Equivariance preserves the $w_i$ raising conditions.

Finally use the [dummy shear](../staged-lift/Proof.md#5-imposing-the-remaining-equations) from $z,y$ to $H$ on $n_A=2\lceil(U+1)/2\rceil$ sites. There is one alternating column of $z$ and at most $U$ of $y$. Equivalently the first part is at most $U+1$ by vertical Pieri, a condition preserved by the preceding equivariant operations. The shear commutes with raising $w_i$ to $H$. The three ground choices add the same number to the character exponent and site count. Since $R\le\max(r,m)+d+1$, $n_C\le d+1$, $n_B\le d+j+1$ and $n_A\le4d+u+2$, the total is at most $2m+\max(r,m)+7d+2u+5$.

## 5. The exchange operator

Apply the reading rule. Every positive-order dummy term has a bracket containing a smaller positive letter and no negative letter. The $C$ correction has an inserted bracket of bidegree $(1,1)$ or its derivative of bidegree $(1,0)$. All these terms disappear. In the remaining terms of (4), unmarked corrections contain $[f y]$ and disappear. Every bracket carrying a first-column letter in the marked positions must have a negative letter and at least one marked letter. This accounts for all $s$ copies of the $w_i$. No last column can have just one negative letter in its first-column bracket. Thus the last columns keep both negative letters and all $2m$ first-column brackets must retain their full negative degrees. This removes all positive orders of the $B$ correction as well. The argument uses the expansion after deletion of the dependent terms, so it applies to the divided polynomial.

If every marked column uses the first term of (4), (2) gives (1) times
$$
      I_{R-s}(G)\prod_i L_{m_i}(G,\widehat P_i)\ \Phi_t(P,J)\ I^+_s(J)           \tag{6}
$$
and the three nonzero ground factors. This is a nonzero polynomial. If a subset $A$ of the marked columns uses the second term, its extra letters may be permuted. We compute the entire operation on the $s$ marked positions before identifying the alphabets. Let $k_i$ be the number of exchanges in group $i$ and $k=|A|$. Write $\operatorname{Sym}_A$ for the average of all permutations of the positions in $A$, with the identity on other positions.

**Claim.** Relative to (6), the contribution of this subset, including its sign, is
$$
                         \binom Rk^{-1}\operatorname{Sym}_A .                    \tag{7}
$$
To see this, use in (5)
$$
       D=G+\sum_i b_i\widehat P_i,\qquad E_i=\widehat P_i+a_i G .
$$
Group $i$ sees only $G+b_i\widehat P_i$ in the first argument. Its multiplier is $(1-a_i b_i)^{m_i}$. Each unexchanged marked position must thus keep its group letter, and the $k$ exchanged positions must together have $k_i$ copies of $w_i$. For any prescribed ordering of these letters, take the coefficient of $\prod_i(a_i b_i)^{k_i}$ and divide by the polarization counts
$$
                    \prod_i\binom{m_i}{k_i}\quad\text{and}\quad
                    \binom Rk\frac{k!}{\prod_i k_i!} .
$$
The first count cancels, and the sign $(-1)^k$ cancels that in the determinant. Each ordering therefore has coefficient $\binom Rk^{-1}\prod_i k_i!/k!$. This is exactly (7) on tensors with a repeated letter per group. By polarizing, it holds on the product of the symmetric powers. Equivalently one can apply the identity in independent letters $w_i$ and then substitute arbitrary vectors for those letters. The first-column alternation is unchanged in this computation.

Summing gives
$$
                    E_R=\sum_{A\subseteq\{1,\ldots,s\}}
                                  \binom R{|A|}^{-1}\operatorname{Sym}_A .         \tag{8}
$$
For every Hermitian metric on the letter space the subset averages are orthogonal projections in the product metric. The empty subset gives the identity, so $E_R\ge I$. Moreover $E_R$ commutes with all place permutations since its coefficients depend only on subset size. Its inverse preserves the indicated row symmetries and is equivariant for letter substitutions. Precompose the construction with $E_R^{-1}$ on the marked extra positions only. This recovers exactly (1) times (6) and the common ground factors. No linear independence of distinct determinant splittings was used. This proves the lemma. $\square$

# Two families of horizontal strips in a square plethysm

Research draft of 26 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. This proof and the project inputs await independent review and formal verification.

## 1. Statement

Let $b\ge4$ be even, put $n=b-1$ and take $\lambda\vdash nb$ of length at most $n-1$. Write $\lambda^+$ for the partition obtained by inserting one row of length $b$. Set
$$
                 g=\sum_{i=1}^{n-1}(b-\lambda_i)_+ .
$$

**Theorem.** Suppose $g\le b-1$. Let $\mathcal H$ consist of all partitions obtained from $\lambda^+$ by deleting a horizontal strip of $b$ boxes **entirely in columns strictly greater than $b$**. Then
$$
 \boxed{\displaystyle
   [s_{\lambda^+}]h_b[h_b]\ \ge\
   [s_\lambda]h_n[h_b]+\sum_{\mu\in\mathcal H}[s_\mu]h_n[h_b].}       \tag{1}
$$

The first term uses the unique horizontal deletion of one box in each of columns $1,\ldots,b$. All the other deletions avoid these columns. They preserve the full length $n$ of $\lambda^+$, since $g<b$. Thus the two sets of predecessors are disjoint. We make no assertion for a sum including arbitrary strips that cross the boundary.

For the ordinary Foulkes comparison the intermediate square has multiplicity $C$ on the left, the source has multiplicity $S$ in the first term on the right and the target has multiplicity $T=[s_\lambda]h_b[h_n]$. The sum in (1) is exactly the character $L_{\alpha,\gamma}$ used in the [square argument](../square-increment/Proof.md#3-two-calculations-of-characters). This proves the compensation inequality $C-S\ge L_{\alpha,\gamma}$ all the way through $g=b-1$. The bound on the kernel from $C$ to $T$ in that argument has separate hypotheses. We do not extend that bound here. The unrestricted comparison remains open in this work.

## 2. Two subspaces

Record the positive excesses over $b$ in $\lambda$ as $\alpha$ and the positive deficits from $b$ in the first $n-1$ rows as $\gamma$, in decreasing order. Put
$$
 r=\ell(\alpha),\qquad p=\ell(\gamma),\qquad \beta=(b,\gamma).
$$
Then $|\alpha|=b+g$, $|\gamma|=g$, $r+p\le b-2$. Removing the strips for $\mathcal H$ amounts to replacing $\alpha$ by $\nu$ with $\alpha/\nu$ a horizontal $b$-strip and keeping $\gamma$. In particular $|\nu|=g$.

Use the [balanced quotient](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices) on $q$ sites. It has an array $X$ with $r$ rows and an array $B$ with as many rows as a given partition $\rho$ has parts. Take polynomials modulo $BX^{\mathsf T}=0$. Require equal degrees in $B_i$ and $X_i$ for each site $i$, invariance under simultaneous permutations of sites and highest type $\rho$ in the rows of $B$. Denote the resulting representation on the excess letters $V=\mathbb C^r$ by $E_q(\rho)$. The site character is trivial because $b$ is even. The mixed formula gives
$$
 S=[s_\alpha] E_n(\beta),\qquad C=[s_\alpha] E_b(\beta),\qquad
 \sum_{\mu\in\mathcal H}[s_\mu]h_n[h_b]
       =[s_\alpha]\big(\operatorname{Sym}^b V\otimes E_n(\gamma)\big)
       =L_{\alpha,\gamma}.                                      \tag{2}
$$
The last line uses Pieri. Indeed $n\ge g$, so the number of nonempty sites before imposing the relations is unrestricted in degree $g$. The relation character cancels the degree-one generators. Thus with $W=\mathbb C^p$,
$$
 E_n(\gamma)=[s_\gamma(W)]
     \operatorname{Sym}\left[\sum_{l\ge2}h_l(V)h_l(W)\right].
$$
If $L_{\alpha,\gamma}>0$, Pieri applied to the individual symmetric powers in any contributing profile gives
$$
             p\le\lfloor g/2\rfloor,\qquad
             r\le1+\lfloor g/2\rfloor,\qquad \alpha_1\ge b .          \tag{3}
$$

In the [harmonic model](../harmonic-products/Algebra.md#1-harmonic-realization) use orthogonal monomials with squared norms the products of exponent factorials. Represent each class by the polynomial orthogonal to the ideal. From $n$ to $b$ sites let $J$ average the placements of this polynomial with one constant site. Each placement stays harmonic because the extra column contributes zero to all the contraction derivatives. In the symmetric algebra on one-site monomials $J$ is multiplication by the generator corresponding to the constant monomial. It is injective. This gives the first subspace $J E_n(\beta)$.

Let $R$ set the last site to zero on the quotient. This is well defined since the defining relations restrict to the smaller relations. The composite $RJ$ is injective. Indeed, if $F$ is harmonic at $n$ sites, the pairing of $RJF$ with $F$ is the pairing of $JF$ with the placement of $F$ omitting the last site, hence equals $\|JF\|^2$ by symmetry. This reasoning uses a representative of the restriction and does not require it to be harmonic.

For the second subspace, write $B=(Y,Z)$ with first row $Y$ and $p$ subsequent rows $Z$. Start with a polynomial $H(u;X,Z)$ representing $\operatorname{Sym}^b V\otimes E_n(\gamma)$, of degree $b$ in an auxiliary column $u$. Let $\operatorname{Pol}$ denote symmetric multilinear polarization in $u$, normalized to recover the polynomial on the diagonal. Form
$$
    \mathcal I(H)=\operatorname{pr}_{(b,\gamma)}
          \left(\left(\prod_{i=1}^b Y_i\right)
              \operatorname{Pol}_{X_1,\ldots,X_b}(JH)\right)
                       \quad\text{in }E_b(\beta).                   \tag{4}
$$
Here $J$ acts on the sites of $X,Z$. The projection acts on the rows of $Y,Z$ and takes the highest space of the indicated weight. It is the orthogonal projection in those row degrees, equivalently the isotypic projection at the highest weight. Matrix Cauchy shows it commutes with simultaneous substitutions on columns. The ideal is stable under the row action. Site symmetry and balance follow directly, and the construction commutes with the excess row action.

Before projection every monomial has positive $X$ degree at **every** site. It is therefore orthogonal to the harmonic representatives in $J E_n(\beta)$. Both highest projection and passage to the harmonic representative preserve this orthogonality, since the subspace being tested already lies in both images. Thus (1) follows once (4) is proved injective under (3). If the second sum vanishes, $J$ alone suffices.

## 3. A free last column

Assume (3) and $b\ge12$. Suppose (4) vanishes. Take $X'$ general of size $r\times n$, fix any column $w$ and put
$$
                     X=(X',\varepsilon w).
$$
On the incidence variety the rows $Y,Z$ lie in $\ker X$. Trivialize this kernel using coordinates $(v,t)$ with $v\in\ker X'$, by mapping them to $(v-\varepsilon t\,c,t)$ for any $c$ with $X'c=w$. The polarization already contains a factor $\varepsilon$. The coefficient of $\varepsilon$ thus uses the frame at zero, and the last site in $JH$ has disappeared by balance. Put $U=(\ker X')^*$ of dimension $M=n-r$, and denote the $n$ coordinate restrictions by $\ell_i$. The resulting identity is
$$
 \operatorname{pr}_{(b,\gamma)}
  \left(Y_0\prod_{i=1}^n\ell_i(Y)\ f_{X',w}(Z)\right)=0,\qquad
 f_{X',w}=\operatorname{Pol}_{X'_1,\ldots,X'_n,w}(RJH)
                           \big|_{ZX'^{\mathsf T}=0}.                 \tag{5}
$$
The additional letter indexed by $0$ is the $t$ coordinate. Only the first factor uses it. The tuple of forms on $U$ is general up to choice of basis, since every full-rank quotient of the coordinate space occurs this way.

When $p\ge2$, the [projection lemma](Projection.md#1-the-projection-with-one-more-letter) implies $f_{X',w}=0$. Indeed $M\ge b/2-1$, $p\le M-1$ and $p\le\lfloor g/2\rfloor$. When $p=0$ the conclusion is immediate. When $p=1$, apply [the even product theorem](../one-deficit/Comparison.md#3-a-projection-for-a-product-of-linear-forms) **before** taking the coefficient of $\varepsilon$. For general $X$ the dimension is $b-r\ge b/2$, and $g<b$, so the polarization before multiplication by $\prod Y_i$ vanishes on this fiber. By density it also vanishes in the chosen frame, and taking the same coefficient proves $f_{X',w}=0$.

Consequently the polarized class vanishes on all of $ZX'^{\mathsf T}=0$. Indeed full rank of $X'$ is dense by perturbing its rows in $\ker Z$ with $Z$ fixed, and the full-rank locus is a vector bundle over full-rank $X'$. The quotient is reduced by the [incidence calculation](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices). We may now fix general $Z$ instead. The rows of $X'$ lie in $\ker Z$, of dimension $m=n-p\ge b/2$, with general coordinate restrictions. The next lemma undoes the polarization on this fiber. Applying density in the other direction gives $RJH=0$, whence $H=0$. This proves (1) for $b\ge12$.

## 4. Undoing the polarization

**Lemma.** Take $b\ge12$ even, $n=b-1$, $b/2\le m\le n$, $0\le g\le n$. Let $x_1,\ldots,x_m$ be vector variables in the same letters as $u,w$. Let $L_1,\ldots,L_n$ be general linear combinations of the $x_i$, with scalar coefficients. The map
$$
       F(u;x)\longmapsto\operatorname{Pol}_{L_1,\ldots,L_n,w}F
$$
is injective in degrees $(b,g)$ in $u$ and the combined $x$ variables.

First specialize the list to $d_i$ copies of $x_i$, with $d_i\in\{1,2\}$ and $\sum d_i=n$. On multidegree $h$ in the $x_i$ the output has multidegree $h+d$, so these tests separate. Order positions by decreasing $h_i$. The specialization applies the commuting operators $(x_i\cdot\partial_u)^{d_i}$ up to nonzero normalization, then renames the remaining $u$ as $w$. At step $k$ the two-variable $\mathfrak{sl}_2$ string gives injectivity if
$$
                      h_k\le b-\sum_{i\le k}d_i .
$$
Indeed the initial degree difference must be at least the transfer length. This condition holds for $k\ge b/2$, since $kh_k\le b-1$ and at least one donor letter remains. For $2\le k<b/2$ it follows from $k(b+1-2k)>b-1$, by concavity and the two endpoints. At $k=1$ the only exception is $g=h_1=b-1$ and $d_1=2$. On that multidegree Pieri gives the types $(2b-1-t,t)$ with $0\le t\le b-1$. Only $t=b-1$ is killed by the first transfer, as the smaller final degree of the two columns is $b-2$. All subsequent transfers are injective.

Hence only the letter type $(b,b-1)$ at $g=b-1$ needs another specialization. In that type highest vectors have the form
$$
                   u_1\,f([u,x_1],\ldots,[u,x_m]),\qquad
                   f\in\operatorname{Sym}^{b-1}\mathbb C^m,
$$
where brackets are two-row determinants. Indeed highest products have $b-1$ brackets and one singleton. Degree $b$ in $u$ forces every factor to use $u$, and the displayed brackets have no polynomial relation, by setting $u=(1,0)$. With $w$ the extra column, polarization here is precisely the Pieri projection with first input $Y_0\prod_i\ell_i(Y)$ and second input $f$, where $\ell_i$ are the coefficient lists of the $L_i$. To see this, pair each of the $b-1$ second letters with a distinct first letter by a bracket, use the first coordinate of the unmatched first letter and sum over matchings. This is the polarization above. It is equivariant in the $m+1$ column labels, of highest row type $(b,b-1)$ and nonzero on unrestricted inputs by using two distinct basis letters repeated on the two sides. Pieri gives the identification up to a nonzero scalar.

The [one-row case of the projection lemma](Projection.md#1-the-projection-with-one-more-letter) applies since $m\ge b/2$. Thus this type is also injective for a general tuple. All required open rank conditions hold simultaneously, proving the lemma. $\square$

## 5. Small widths

For $b=4,6,8,10$ the [finite check](comparison.py) computes (2) by the [two-alphabet Schur recursion](../hook-projection/Endpoints.md#3-remaining-small-even-widths). For each $0\le g<b$ it uses all partitions $\gamma$ of length at most $\lfloor g/2\rfloor$ and all $\alpha=(b+g-k,\kappa)$ with $0\le k\le g$, $\kappa\vdash k$, $\ell(\kappa)\le\min(\lfloor g/2\rfloor,b-3-p)$. These cover every possibility under (3). The [output](comparison.txt) gives no failure of (1). Cases outside (3) follow from $J$ alone. This finishes the theorem. $\square$

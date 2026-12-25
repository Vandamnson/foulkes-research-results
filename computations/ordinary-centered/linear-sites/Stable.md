# An exact stable multiplicity at a rectangular excess

Companion to [Linear sites](Proof.md). This draft gives a separate evaluation of the source, using only mixed characters and Cauchy identities. It does not assume the normalization or averaging arguments. Independent review is pending.

## 1. The identity

Use $r,g,d,c=b+r-1=a+d-1$ from [Section 1](Proof.md#1-statement), with $c$ odd. Write $F=\mathbb C^r$ and $H=\operatorname{Sym}^r F$ of dimension $D=D_r$. Set $G=G_r=\dim\operatorname{Sym}^{r-1}F$. Suppose the excess through row $a-r$ is
$$
                  \alpha=(D^m),\qquad \tau=\alpha'=(m^D).
$$
Let the deficits in those rows form $\beta$ of size $E$, and let the final $r$ parts be $\delta$ of size $\Delta$ with $\delta_1<c$. Assume first that $m\ge1$ and that these data give a partition of $ab$. Then
$$
                    L=mD-a=r(d-1)+E-\Delta .                       \tag{1}
$$
Take $W$ of dimension $\ell(\beta)$.

Form the following graded $\mathrm{GL}(F)\times\mathrm{GL}(W)$ representation $\mathcal P$. Start with generators
$$
             A_{ij}=\operatorname{Sym}^{r-1+i-j} F
              \otimes \operatorname{Sym}^j W\otimes
                            \bigwedge^i H^*,
               \quad 0\le i\le D,\quad 0\le j\le r-1+i .
$$
Omit $A_{10}$. Assign defect $i-1$ and $W$ degree $j$. Make three further changes.

* In $A_{11}$ quotient out a copy of $F^*\otimes W$.
* In $A_{20}$ quotient out a copy of $H^*\otimes F$.
* In $A_{21}$ quotient out a copy of $H^*\otimes W$.

Use symmetric powers on the remaining generators of odd $i$, exterior powers on those of even $i$, and tensor all the resulting algebras together. Write $\mathcal P_{L,E}$ for the component of defect $L$ and $W$ degree $E$. Each such component is finite by the finite number of exterior generators and the positive defect or positive $W$ degree of every symmetric generator.

**Proposition.** If $m\ge L+G+E$,
$$
 S=\dim\operatorname{Hom}_{\mathrm{GL}(F)\times\mathrm{GL}(W)}
       \left(\det_F^{\,d-1-L}\otimes\mathbb S_\beta W,\
                    \mathcal P_{L,E}\otimes\mathbb S_\delta F\right).
                                                                    \tag{2}
$$
Negative powers of the determinant are permitted. In particular $S$ is constant for fixed $r,g,\beta,\delta$ as $a$ and $m$ grow subject to (1), the odd reference condition and this bound.

## 2. Complementing the pure linear sites

Use variables $Z$ for $F\oplus W$. Apply the [mixed formula](../mixed-center/Mixed.md#1-rational-cauchy-identity) with reference $c$, subtracting $c$ then dualizing. Work first in symmetric functions on the excess alphabet. The site power is exterior, and the relation factor is $\prod_{z,x}(1-zx)$. Use the involution $\omega$ on that alphabet alone, then specialize the new alphabet $Y$ to $D$ letters. This takes the desired label to $(m^D)$. It takes the relation factor to $\prod_{z,y}(1+zy)^{-1}$. In the site power a generator of excess degree $i$ acquires $\bigwedge^i Y$ in place of the symmetric power and has symmetric site powers for $i$ odd, exterior for $i$ even. For example on a cycle of length $l$ the involution sends $h_i[p_l]$ to $(-1)^{(l-1)i}e_i[p_l]$ by the signs on power sums. Combining with the exterior cycle sign gives precisely these powers.

Grade by excess degree minus site count. This gives the defect $L$, with each letter from the relation product contributing one to defect and zero to site count. Take the pure linear factor $\operatorname{Sym}(Y\otimes H)$ out of the full character, retaining the rest as a virtual character. The latter has bounded degree in $Y$ at fixed $L,E$. To see the relevant width bound, consider any contributing monomial of the remainder. If $n_0$ is its number of degree zero sites and $e_0$ their total $W$ degree, then $n_0\le G+e_0$. Thus
$$
 \#\{\text{sites of degree at least two}\}
       +\#\{\text{relation letters}\}\le L+G+e_0 .
$$
Every remaining linear site uses $W$, giving at most $E-e_0$ more. A single $Y$ letter occurs at most once per site because the site uses an exterior power of $Y$. Hence each $Y$ exponent is at most $L+G+E$. No Schur label in this virtual character can have greater width, by triangularity.

For a remaining Schur term $\mathbb S_\mu Y$, Cauchy and pairing to $\det_Y^m$ now give
$$
 [\det_Y^m]\left(\operatorname{Sym}(Y\otimes H)
                         \otimes\mathbb S_\mu Y\right)
            =\det_H^m\otimes\mathbb S_\mu H^* .
$$
Indeed the complementary partition $(m-\mu_D,\ldots,m-\mu_1)$ is available by the width bound. This is the substitution $Y=H^*$ in the remainder with the common factor $\det_H^m=\det_F^{mD}$. The resulting total $Y$ degree before pairing was $mD$, so imposing defect $L$ has also imposed $a$ sites.

Extraction of the highest label of the combined $F,W$ alphabet uses the Weyl alternant. After taking out the two internal Weyl factors the cross factor is $\prod_{f,w}(1-w/f)$, with $f,w$ denoting individual weights. Thus it remains to pair with $\det_F^c$ after tensoring by $\mathbb S_\delta F$, and with $\mathbb S_\beta W$. The common determinant already supplied reduces the required exponent to $c-mD=d-1-L$.

The cross factor cancels the symmetric algebra on $F^*\otimes W$ inside $A_{11}$. The copy is the map sending a direction of differentiation to its action from $\operatorname{Sym}^r F$ to $\operatorname{Sym}^{r-1} F$, tensored with $W$. The two groups of relation denominators cancel the exterior algebras on the indicated submodules of $A_{20},A_{21}$. For $A_{20}$, write an element of $H^*\otimes F$ as a linear map $l:H\to F$. Its image is the alternating map
$$
                (p,q)\longmapsto p\,l(q)-q\,l(p)
                        \quad\text{in }\operatorname{Sym}^{r+1}F .
$$
This is injective since two relatively prime $r$th powers force both linear values to vanish, then pairing with one of them forces every value to vanish. For $A_{21}$ use the same formula with values in $W$ and ordinary tensor products. Two independent $p,q$ force both values to vanish. All three inclusions are equivariant and split by complete reducibility. The signs in a relation denominator give exactly the inverse of the exterior character in the corresponding degrees. These cancellations prove (2). $\square$

## 3. A finite example

Use $\lambda=(106^{39},103^{59},91)$ padded with two zeros at $(a,b)=(101,102)$. Here $r=2$, $g=1$, $D=3$, $m=39$, $E=12$, $L=16$, $\Delta=0$. The required inequality is $39\ge30$. With a single $W$ letter keep only its degree and use the binary special linear weights $(x,x^{-1})$ on $F$. The scalar degree on $F$ is already prescribed. The multiplicity of the trivial binary type is the difference between exponents zero and two. We obtain
$$
                   [s_\lambda]h_{101}[h_{102}]
                                =199\,064\,406 .
$$
[The direct product calculation](stable.py) uses the 22 commuting and 24 exterior generators left after cancellation. [The logarithmic derivative calculation](newton.py) instead uses cycle expansions of the original exterior power and relations, with $p_l(X)$ evaluated at $(-1)^{l-1}p_l(H^*)$. It keeps the relation and cross factors separate. The crossing from $m$ to a bounded calculation in both programs uses the same Cauchy complement. At small sizes [32 checks](stable.txt) compare the first method with the original finite mixed character on the untransposed alphabet.

The shape also satisfies the [finite nonvanishing condition](Proof.md#8-a-finite-nonvanishing-statement-for-two-missing-rows). This computation is of the source only. It does not supply an onset for the comparison theorem.

## 4. Why the width check is needed

The threshold in (2) cannot in general be reduced by one. Take $r=2$, $g=1$, $\beta=(2)$, $\delta=(5,3)$. Thus $L=-2$ and $L+G+E=2$. At $a=5$, $m=1$ we have $\lambda=(10,7,5,5,3)$. The [direct ordinary computation](ordinary.py) gives $S=0$, $T=2$. The right side of (2) is four. At $a=11$, $m=3$ the ordinary source computed by the mixed character indeed has multiplicity four. Dropping the width condition would have kept a contribution that cannot fit in the small rectangle.

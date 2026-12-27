# A rank saving for a hook in the ordinary Foulkes comparison

Research draft of 27 December 2026, developed with OpenAI Codex. We work over $\mathbb C$. The argument and the earlier project drafts it uses await independent review and formal verification.

## 1. The statement

Let $1\le a<b$, $b$ odd, $\lambda\vdash ab$ of length at most $a$. Pad by zeros. Write
$$
   S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
   \qquad c=b+1,\quad d=b-a+1,\quad e=\lambda_a,\quad
   g=\sum_{i<a}(b-\lambda_i)_+ .
$$
Use the decreasing lists $\sigma,\theta$ of the strictly positive deficits and excesses from $c$ in the first $a-1$ rows. We study the following hook, taking $g\ge1$ and $p=g+d-e\ge0$.
$$
       \ell=g+p,\qquad \sigma=(g+1,1^{\ell-1}),\qquad
       |\theta|=g+2p,\qquad r=\ell(\theta).                                    \tag{1}
$$
The size of $\theta$ follows from the other assumptions. The lengths require $a\ge\ell+r+1$.

**Theorem 1.** At every legal width with (1), the ordinary source multiplicity is
$$
          \boxed{\quad S=[\mathbf S_\theta X]\,
                  \bigwedge^g X\otimes\bigwedge^p(\operatorname{Sym}^2 X),
                    \qquad \dim X=r .\quad}                                    \tag{2}
$$
Here the brackets mean multiplicity in the entire tensor product. In addition
$$
                    \boxed{\quad b\ge\ell+r+64d
                                     \quad\Longrightarrow\quad S\le T .\quad}   \tag{3}
$$
For example the sharper estimate $b\ge3g+12d+6$ suffices if $e=0$, $4d\mid g$ and
$$
                      \theta=(g+d+2,2^{g-1},1^d).
$$
Here $S=1$. The moved mass is $M=b+g$, so these examples approach $M/b=4/3$ as $d=o(g)$ at the indicated width. This uses the special label (1). The [general bound](../pencil-lift/Proof.md) approaches $5/4$ for arbitrary labels. The unrestricted conjecture remains open in this work.

**Reason for the saving.** The longest positive column forces one alternating determinant. The corrections for its columns are all combinations of the same $r$ vectors. A determinant term using more than $r$ corrections vanishes. In the source the resulting degree is exactly the number of sites required by the row lengths. In the target one has to preserve the core character after division. We use a pencil of forms there.

## 2. The exact source

We use [the source bound and the two bracket models](../pencil-lift/Proof.md#2-the-spaces-and-the-counts). Brackets generate a commutative polynomial algebra, linear in the argument at each site. The positive letters beside the core are $z_1,\ldots,z_\ell$ and the negative letters belong to $X$. Contractions are derivations applying one positive and one negative partial derivative inside a single bracket. Highest vectors require raising from the $z_i$ to the core as well. The source has a single core letter $u$, site difference one and $a$ sites, and needs degree $c-e$ in $u$.

The one-letter upper bound uses the formal bidegrees $(2,1)$ or $(s,t)$ with $t\ge2$ and $0\le s\le t+1$. By (5) of the cited proof the length $\ell=2g+d-e$ forces exactly $\ell$ mixed sites, $g$ of type $(2,1)$ and $p$ of type $(1,2)$. Each meets the first positive column, and the remaining $g$ positions are all first letters. Before symmetrizing equal sites the positive highest tensor is unique, a determinant times those first letters. Indeed every alternating column of height $\ell$ must use all sites once. It alternates within each group. Thus taking the required simultaneous symmetry amounts to taking the two exterior powers on the right of (2). This proves the upper bound.

### A determinant on the original sites

Put $G=[u]$, $Z(y)=[y]$ and let $y$ range over the rows $u,z_1,\dots,z_\ell$. For negative letters $x,x'$ set
$$
 R_x(y)=[u y x],\qquad B_x=[u^2x],\qquad
 L_x(y)=[y z_1 x],\qquad H_{xx'}(y)=[u^2 y x x'] .
$$
Take the determinant of $\ell+1$ columns in these rows, in the displayed order.
$$
     Z,\qquad G L_x-Z(z_1)R_x\ \ (g\text{ columns}),\qquad
     G H_{xx'}-B_x R_{x'}-B_{x'}R_x\ \ (p\text{ columns}).                      \tag{4}
$$
The negative letters are independent inputs, with a symmetric pair in each last column. This gives the exterior symmetries needed in (2).

To verify the equations first invert $G$. Subtract $Z(y)/G$ times the first row from each later row and expand on the first column. Write $\bar y=y-Z(y)u/G$. The result is $G^{g+1}$ times the determinant on the $z_i$ rows with entries
$$
      [\bar y\bar z_1 x],\qquad
            G[u^2\bar y xx']-B_x[u\bar y x']-B_{x'}[u\bar y x].
$$
These entries are the shear substitutions of harmonic entries on the slice $[z_i]=0$. For the first entries a contraction leaves a bracket $[z_j]$. For the second, contracting a $z$ cancels the matching $G B$ terms. Contracting $u$ cancels the $2G R$ terms and leaves only terms containing $[z_j]$. The slice is preserved by contractions. A fixed substitution carries contractions into linear combinations of contractions, and its displayed coefficients are killed by contractions. Thus the substituted determinant is harmonic. Shear invariance follows from the barred letters. The positive alternation and the repeated first letter give the required highest label.

In (4), every term using a correction in more than $r$ columns vanishes because all those columns lie in the span of the $R_x$. Hence the determinant is divisible by $G^{(\ell-r)_+}$. Divide by this factor. It is killed by the operators, so the divided polynomial still has all the equations. It now uses
$$
                         1+2\ell-(\ell-r)_+\le1+\ell+r
$$
sites. Multiply by enough copies of $G$ to reach $a$. The resulting core degree is $a+(g+2p)-(g+\ell)=c-e$.

At $G=1$ and $[z_i]=B_x=R_x(z_i)=0$ the resulting expression recovers exactly the formal determinant of the two kinds of generators. This recovers the whole space of the upper bound and proves (2).

## 3. A group with the same rank saving in the target

The target core $H$ has dimension $d$, site difference $d$ and combined character $\det^c$ after adjoining an external factor $\operatorname{Sym}^e H$. We will remove $m$ sites of each type as a group, with $4d\mid m$, $0<m\le\min(g,p)$. Assume $S>0$, so $r\ge g$ by (2). The group uses a first-column alternation in $2m$ positions and $m$ repeated extra positive letters. Work first with arbitrary negative inputs in $X$.

Put
$$
              R=2\left\lceil\max(r,m+d)/2\right\rceil,\qquad
              l=2\lceil(d+1)/2\rceil .
$$
We will lift the group on $2m+R+2l$ sites with core character of the same exponent, imposing all equations. Recovery will give the original group times a common nonzero coefficient.

### The common correction vectors

Use $K=H\oplus\mathbb C w$ with $w$ temporarily the extra positive letter, and $2m$ alternating positions $z$ separate from $K$. Choose one-site forms
$$
             F,f\in\operatorname{Sym}^d K,\qquad h\in\operatorname{Sym}^{d+1}H .
$$
Write $Q=[F]$, $V_x(z)=[Fzx]$. Form a determinant on the $2m$ rows $z$ using the following two sets of $m$ columns.
$$
   Q[f z x]-[f]V_x(z),\qquad
   Q[h z x x']-[h x]V_{x'}(z)-[h x']V_x(z).                                    \tag{5}
$$
Multiply by $Q^{R-2m}$, allowing division when $R<2m$. This gives a polynomial. Indeed the corrections lie in the span of at most $r$ vectors $V_x$, and $R\ge r$. Expand in the columns, dropping terms with more than $r$ corrections before dividing. The result has degrees $R,m,m$ in $F,f,h$ respectively and site count $2m+R$. Every entry of (5) is killed by contractions against the first-column letters $z$, by cancellation. This remains true after division. The construction is equivariant on $K$ if the form $h$ too is allowed to range over $\operatorname{Sym}^{d+1}K$.

### Matching the character

Polarize in the three forms. This is a linear map on the product of their three symmetric powers. Insert the following coefficient tensor, described by its evaluations on arbitrary functionals $D,E,J$ of the three respective degrees in one site.
$$
             I_{R-m}(D|_H)\, L_m(D,E)\, I'_m(J|_H) .                           \tag{6}
$$
Here $I_{R-m}$ is any nonzero [ground invariant](../unequal-rows/Ground.md) for degree $d$ at $R-m\ge d$ even sites. The [pencil polynomial](../pencil-lift/Pencil.md#2-a-polynomial-on-a-pencil) $L_m$ has bidegree $(m,m)$ and character $\det^m$ under changes of the pencil. It has $w$ degree $m$, is killed by raising $w$ to $H$, and has $H$ character $\det^{2m-m/d}$. Use for $I'_m$ the $m/(2d)$ power of the [degree $2d$ invariant](../even-quarter/Core.md#2-a-supply-of-invariant-factors) for forms of degree $d+1$ in dimension $d$. For $d=2$ the same complementary-word construction applies directly since two pairs of length-three words can be chosen distinct up to complementation. Its character exponent is $(d+1)m/d$. These exponents sum to
$$
                     (R-m)+(2m-m/d)+(d+1)m/d=R+2m .
$$
Thus (6) has exactly the needed character. The $h$ positions are in $H$ only.

Use the [dual construction on the whole core coefficient space](../pencil-lift/Pencil.md#the-core-contractions-with-a-nontrivial-coefficient-space) on $l$ sites to impose all $K$ contractions, then the [dummy shear](../pencil-lift/Pencil.md#4-raising-and-recovery) for raising the first-column letters to $H$ on another $l$ sites. There is only one alternating column. These steps preserve raising $w$ to $H$ and add $2l$ to the character exponent.

### Recovery after division

Kill all brackets with positive smaller degree and zero negative degree, and those of bidegree $(1,1)$. The smaller positive degree counts $z,w$ together. The nonconstant dummy corrections vanish. There is one bracket containing each first-column letter in every determinant term. For a term to survive, each of the first $m$ of these brackets, meaning those chosen from the first set of columns, must keep its negative letter and also have at least one $w$. These use all $m$ copies of $w$. Hence the other $m$ first-column brackets must retain two negative letters each. This excludes every correction to a column of the second kind in (5), and also every positive-order dual correction, since all the original negative degree is still required on the first-column brackets. The argument works after division since the expansion dropped dependent terms before factoring out $Q$.

Let $G,P,J$ now be arbitrary functionals on degrees $d,d-1,d+1$ of $H$. Write $\widehat P$ for the functional on degree $d$ of $K$ that reads one $w$ and then applies $P$. Extend $G$ by zero on terms containing $w$. On the surviving brackets use
$$
      [a]\mapsto G(a),\qquad
      [w b z x]\mapsto P(b)Y_{wz,x},\qquad
      [h z x x']\mapsto J(h)Y_{z,xx'} ,
$$
for $a,b,h$ in the indicated core powers. Before pairing with (6), the scalar from (5) after division is
$$
        G(F)^{R-m}\big(G(F)\widehat P(f)-\widehat P(F)G(f)\big)^m J(h)^m .       \tag{7}
$$
This multiplies the original alternating group of formal generators.

We check explicitly that the polarization pairing of (7) with (6) is nonzero. In (6) set
$$
                    D=G+s\widehat P,\qquad E=\widehat P+tG .
$$
The first invariant is unchanged by $s$, and the pencil factor becomes $(1-st)^m L_m(G,\widehat P)$. Thus the coefficient of $s^it^i$ is $(-1)^i\binom mi$ times the common value at zero. To evaluate on $i$ exchanged positions in the symmetric powers divide by $\binom Ri\binom mi$. Multiplying by the coefficient $(-1)^i\binom mi$ in (7) and summing gives the positive factor
$$
                          \sum_{i=0}^m \frac{\binom mi}{\binom Ri} .
$$
The common value is nonzero as a polynomial by the pencil lemma. The zeroth terms of the two added operations give further nonzero ground factors. This proves recovery for the whole group. We can now identify $w$ with $z_1$ and use any of the original first-column letters as inputs.

## 4. Completing the comparison

Take $m=4d\lfloor\min(g,p)/(4d)\rfloor$. If $m=0$ omit the group, counting zero for its sites and exponent. Otherwise apply Section 3. There remain
$$
                   g'=g-m,\qquad p'=p-m=g'+d-e
$$
columns of the two kinds. Their number is $k'=g'+p'$, and their positive positions consist of one alternating column and $g'$ further letters. An empty column is allowed. The remaining site count $b'$ is odd. The combined character still required is $\det^{b'+1}$, including the whole auxiliary factor of degree $e$ here.

We claim it is enough that
$$
                       b'\ge5g'+8d+1-e .                                         \tag{8}
$$
Use [Sections 3 to 6 of the staged lift](../staged-lift/Proof.md#3-assembling-the-core) on this remaining list. To clarify the application, its core degrees sum with $e$ to $d(k'+1)$. The mixed count is $k'\le2g'+d-e$, the pure negative degree is zero, and the contraction bound $L'=k'$ gives $k'+L'\le4g'+2d-2e$. The dummy shear needs at most $g'+1$ determinant powers since the remaining positive positions use at most $g'+1$ alternating columns, including singleton columns. Retain $-e$ in the cost. In odd dimension the initial exponent there is at most $2k'+3d-1\le4g'+5d-2e-1$. In even dimension it is at most $k'+1+4d+2g'-4\le4g'+5d-e-3$. Reserving at most $d+1$ sites for $B$ and $g'+d+1$ for raising leaves an available exponent at least $4g'+6d-e$ by (8), enough in both cases to pad by a ground invariant. The site count before these two reserves is one less than that available exponent and dominates $k'+\max(2d-1,L')$. No highest label is needed on the remaining negative positions. The construction is multilinear on those positions and commutes with their letter group. In recovery the positive-order $C$ and dummy terms disappear. A $B$ derivative of either remaining type creates $(2,0)$ or $(1,1)$ and also disappears, so only the zeroth term survives. The surviving group is its formal product times a common nonzero polynomial under the same arbitrary functionals as in Section 3. This also works when the remaining list is empty, using the coefficient tensor with the auxiliary factor.

Expand the full first-column alternation as the signed sum over splits of its positions into the two groups with their internal alternations. Use the same choice of coefficients in every term. After multiplying, project to positive highest type $\sigma$ and take the indicated negative highest vectors. The equations hold by the derivation rule and stability under the separate letter groups. The reading intertwines both groups. Each split recovers its original contribution times exactly the same nonzero polynomial. Thus the sum recovers the whole determinant from Section 2 times that polynomial. The formal variables are separate from the coefficients. This proves injectivity and the comparison under (8).

For the numerical bound we may suppose $e<13(d-1)$ by [disjoint transfer](../disjoint-transfer/Surplus.md). The cost of Section 3 is at most $2m+r+3d+5$ since $R\le r+d+1$ and $l\le d+2$. Adding (8) and using $\ell=2g+d-e$ gives a sufficient width at most
$$
                 \ell+r+3g'+10d+6 .
$$
Here $g'\le4d-1+\max(0,e-d)$. Hence $g'<16d$ and the excess over $\ell+r$ is at most $58d+6\le64d$. This proves (3). $\square$

## 5. Moving a third of a second row

Take $e=0$, $g>0$ divisible by $4d$ and $\theta=(g+d+2,2^{g-1},1^d)$. Then $p=g+d$ and $r=p$. The first letter in $\bigwedge^g X$ can occur at most once. In $\bigwedge^p(\operatorname{Sym}^2 X)$ it can occur at most $p+1$ times. Equality there forces the wedge of the $p$ monomials $x_1x_j$ for $1\le j\le p$. The desired weight now forces the wedge of the first $g$ letters in the other factor. The product is highest, by repetition under raising. Thus (2) gives $S=1$.

Let $b$ be the least odd integer at least $3g+12d+6$, set $a=b+1-d$ and form $\lambda$ by adding the excesses to $c$ in the top rows, subtracting the deficits in reverse order from $c$ at the bottom of the first $a-1$ rows, filling intervening rows with $c$, and appending a zero. The row lengths fit, and $|\theta|-|\sigma|=d$ ensures size $ab$. In Section 4 we have $m=g$ and $g'=0$. Thus the sufficient width is at most $\ell+r+10d+6=3g+12d+6$, proving $T\ge1$ here. For $d=o(g)$ the ratio $M/b=1+g/b$ tends to $4/3$ from below.

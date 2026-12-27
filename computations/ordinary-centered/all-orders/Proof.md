# All orders in four families of the adjacent determinant lift

Research draft of 27 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. The argument includes a finite exact calculation. Independent review and formal verification are pending.

## 1. Result

Let $a\ge7$ be odd and $b=a+1$. Take $\lambda\vdash a(a+1)$ of length $a$ with
$$
             \lambda_a=1,\qquad \lambda_{a-1}\ge a+1,\qquad \lambda_1\ge 2a-1 .
$$
Set $d=a-1$, $m=a-2$ and remove the zero at the end of $\mu=\lambda-(1^a)$. Equivalently
$$
          \mu=(a^d)+\sigma,\qquad
          \sigma\in\{(a),(a-1,1),(a-2,2),(a-2,1,1)\}.                    \tag{1}
$$
Use the [two-operator lift](../leading-collision/Proof.md#1-a-descent-at-every-odd-order-above-one) $\mathcal L$ and write $[\mu]$ for highest vectors. Put $V_i=\operatorname{Sym}^i V$ with $\dim V=d$.

**Theorem 1.** For all four families,
$$
             \boxed{\quad \ker\mathcal L[\mu]=0 .\quad}                  \tag{2}
$$

In detail the domain is $\bigwedge^a V_a$ and the codomain is $V_a\otimes\bigwedge^a V_d$ modulo the pairings $\langle u,T(u,v_1,\ldots,v_a)\rangle$ with $T\in V\otimes\bigwedge^{a+1}V_d$. For $E_{xy}=x\cdot\partial_y$ and swaps $s$ the map is
$$
        \mathcal L=\pi(D+\mathrm i B),\quad D=\prod_i E_{u v_i},\quad
        B=D+\sum_i s_{u v_i}\prod_{j\ne i}E_{u v_j},\qquad \mathrm i^2=-1 ,
$$
where $\pi$ is the quotient. By [removing one determinant](../exterior-transfer/Exterior.md#2-removing-a-determinant) the rank in (2) is the full source multiplicity of the ordinary comparison at $\lambda$. It is at most the ordinary target multiplicity. For instance at $\sigma=(a)$ the rank is $p(a)-p(a-1)$ by the [elementary symmetric basis](../maximal-moments/Proof.md#7-counting-many-orders-at-a-single-weight), with $p$ the partition number.

The [previous result](../maximal-moments/Proof.md#1-results) excluded orders through $(a-1)/2$. The change here is to let the first coordinates of the test frame vary freely. A degree bound on three slots then isolates one receiving site when the number of occupied first coordinates is large. For the remaining terms a count of moment factors suffices even when the total degree exceeds the number of sites.

This is a result about a particular lift. The [ordinary multiplicity inequality](../one-deficit/Comparison.md) was already obtained on these shapes. The unrestricted Foulkes conjecture stays open in this work.

## 2. A degree bound from three slots

Suppose a nonzero highest $F$ is lost. Denote the first nonzero coefficient by $f$,
$$
 F(x+\epsilon z/2,x-\epsilon z/2,Y)
             =\epsilon^r f(x,z;Y)+O(\epsilon^{r+2}),\qquad
                                 Y=(y_1,\ldots,y_m).
$$
The [first and third order argument](../first-and-third/Proof.md#1-result) gives $r\ge5$. The order is odd by alternation and is less than $a$ by the [pair bound](../leading-collision/Proof.md#2-the-equations-before-taking-determinants). Set
$$
            k=(a-r)/2\ge1,\qquad p=a-\sigma_1\in\{0,1,2\}.
$$
The letter $p$ without an argument will now count transverse letters.

On $a$ columns in dimension $d$ write
$$
       q_i=(-1)^{i-1}\det(v_1,\ldots,\widehat v_i,\ldots,v_a)\,v_i,
                           \qquad \sum_i q_i=0 .
$$
There is a symmetric homogeneous polynomial $P$ of degree $a$ on such centered lists with $F=P(q_1,\ldots,q_a)$. Indeed matrix Cauchy expresses highest vectors as sums of products of minors on initial rows with column lengths prescribed by $\mu$. Retain only products of degree $a$ at every site. Remove the $a$ full minors belonging to $(a^d)$. The number omitting each site equals the degree at that site in the remaining minors. Thus we may absorb those full minors up to sign by using the $q_i$ as arguments in the remaining product. A permutation acts on the $q_i$ by permutation and a common sign. Averaging $P$ gives symmetry since $a$ is odd and $F$ alternates. The coordinate degrees of $P$ are $\sigma$. We use its restriction to the entire hyperplane of centered lists. If that restriction were zero then $F$ would be zero.

Parametrize a centered list by $u=(q_1-q_2)/2$ and $Q=(q_3,\ldots,q_a)$, so that $q_1,q_2=\pm u-\sum Q_j/2$. Decompose $P$ into terms $P_j(u,Q)$ of degrees $a-j,j$ in these variables. In the collision,
$$
 u=\Delta x+O(\epsilon),\qquad
 q_{s+2}=-\epsilon\Delta t_s y_s,\qquad
 \Delta=\det(x,Y),\qquad z=t_0x+\sum_{s=1}^m t_s y_s .
$$
These follow by expansion of the cofactors. For the least $j$ with $P_j\ne0$, the coefficient of $\epsilon^j$ is $(-1)^j\Delta^a P_j(x,Y)$ upon setting all $t_s=1$ for $s\ge1$. It is nonzero on a dense set. Thus this least $j$ is $r$ and $P$ has degree at most $2k$ in $u$. By symmetry the same bound applies to variations of any two entries by opposite vectors.

Fix all transverse entries and all but three first coordinates, keeping the sum fixed. In the resulting affine plane the total degree of $P$ is at most $3k$. In fact, for degree $n>2k$, its top homogeneous binary form must vanish to order at least $n-2k$ at each of the three distinct directions of pair variation. In coordinates along and across any of these directions the exponent along it is at most $2k$. Divisibility by the three corresponding linear forms to these powers gives $3(n-2k)\le n$.

Take the three entries to be the two heads and any one tail entry. The coefficient of the $2k$th power of the first coordinate of $u$ is $P_r(e_1,Q)$, so it has first-coordinate degree at most $k$ in each tail slot. Write
$$
             H(Q)=(-1)^r P_r(e_1,Q).
$$
This polynomial is nonzero. Indeed $f(e_1,z;Y)$ determines $f$ since the highest row operations adding the first row to later rows reduce generic $x$ to $x_1e_1$. With $C$ the transverse square matrix of $Y$ and $z'$ the transverse part of $z$, we have
$$
     f(e_1,z;Y)=\det(C)^a H((t_j y_j)_{j=1}^m),\qquad t=C^{-1}z'.      \tag{3}
$$
In summary $H$ is symmetric of degree $r$, with first-coordinate degree $r-p$, at most $k$ of those letters at any site, and $p$ transverse letters.

For two transverse letters we work multilinearly with marks $U,V$. Two occurrences of a common coordinate can be polarized by replacing it by a linear combination of two coordinates and taking the mixed term. This is reversible by setting them equal and dividing by two. For one mark use $U$ alone. We may use independent rows since $m\ge5$. In the rest of the proof $U,V$ in arguments or subscripts denote these marked coordinates.

## 3. The free first coordinates

Take $d$ test sites indexed by $0,\ldots,m$. Write $X_i=(c_i,U_i,V_i)$ for the used coordinates of each site, omitting unused marks. Impose
$$
                         \sum U_i=\sum V_i=0
$$
on the rows present. There is **no restriction on the $c_i$**. Complete the transverse rows to a basis of the rows of sum zero. This works for independent marked rows and all identities then extend polynomially.

At receiver $i$ use the scalar variables $q_j$ for $j\ne i$ and put
$$
 T=1-\sum_{j\ne i}q_j,\qquad
 A_j=w_j T-w_i+\sum_{l\ne i}q_l w_l,\qquad
 K_i=\left[\prod_{j\ne i} q_j\right]T^{2k}
              H\big(((X_j+q_jX_i)A_j)_{j\ne i}\big).                 \tag{4}
$$
Here $q_j$ are new scalar indeterminates, distinct from the cofactor vectors above. The necessary equation is
$$
   \sum_i(\partial_{w_i}-\alpha(\xi+w_i)\partial_{w_i}^2)K_i=0,
                     \qquad \alpha=\frac{2k+2}{2(2k+1)} .             \tag{5}
$$
To see this use the [initial coefficient equation](../fixed-order/Proof.md#2-the-polynomial-to-be-tested) with $x=e_1$ and direction given by the linear combination of the frame with coefficients $\xi+w_j$. Only the transverse projection enters the coordinates $t$ of (3). Deleting slot $i$ multiplies the common transverse minor by $(-1)^i$. Perturbing the other columns by $q_j$ times this slot then multiplies the minor by $T$ and gives coordinates $A_j/T$. The signs cancel since $a$ is odd. The common shift disappears from $A_j$. No step uses a relation on the first row, even when the full test frame has rank $d$.

For a monomial of $H$ count the number of sites carrying a positive power of $c$. Call its maximum $L$. If $L>k$, read the coefficient of $c_i^L$ in (5). Another receiver has slot $i$ as a donor and its degree there is at most $k$. Thus only $K_i$ contributes. Its selected coefficient must be independent of $w_i$, by taking the terms of degrees one and zero in $\xi$ successively.

For this coefficient every site with a first letter must send one to $i$, because $q_j^2$ is discarded. Fix also the remaining positive first-coordinate powers $c_j^{n_j-1}$ at a set $B$ of $s$ sites, where $n_j\ge2$. They specify the original powers $n_j$ uniquely. There were $z=L-s$ single first letters on a set $S$ of the remaining sites and none on its complement $O$ there. Put
$$
    h=|O|=m-L=2k+\sum_{j\in B}(n_j-1)+p-2,\qquad N=z+h .
$$
For fixed $B,n_j$ the input coefficient is a polynomial $P$ of the marked letters, multilinear of degree $p$ and invariant separately on $S$ and $O$. In this notation $P$ is the coefficient for one placement of $S$, transported to the others by symmetry. Up to the common nonzero product of the $n_j$ the expression required to be independent of $w_i$ is
$$
 \sum_{|S|=z}\left[\prod_{o\in O}q_o\right]
       T^{2k}\prod_{j\in B}A_j^{n_j}\prod_{j\in S}A_j\,
                       P\big((\widetilde U_j),(\widetilde V_j)\big),   \tag{6}
$$
where in (4) we set $q_j=0$ on $B\cup S$ and put
$$
 \widetilde U_j=(U_j+q_j U_i)A_j,\qquad U_i=-\sum_{j\ne i}U_j
$$
and likewise for $V$. The factors $q_j$ on $B\cup S$ have already been used. We prove that (6) forces $P=0$.

## 4. The case with single first letters

Suppose $z\ge1$. Among the terms of $P$ choose a largest total number of marks on $B$, with counts $\gamma_j$ there. Take the coefficient of $\prod_{j\in B}w_j^{n_j+\gamma_j}$ in (6). These $w_j$ occur only in their own $A_j$, so the counts are forced. We gain a power of $T$ for each letter taken. Choose a particular assignment of the marks to $B$ with those counts by taking the corresponding monomial in their coordinates on $B$. For each remaining marked row the receiver value can now be taken to be the negative of the sum over $S\cup O$ alone. Indeed any additional marked letter on $B$ would exceed the required total degree there.

Let $e=p-\sum\gamma_j$ be the remaining number of marks. Put
$$
    A=2k+\sum_{j\in B}(n_j+\gamma_j),\qquad
                    g=A-h+1=s+3-e\ge1 .
$$
We need to detect an invariant polynomial on $S,O$ with $e$ marks in
$$
 \underset{|S|=z}{\operatorname{avg}}\
     \frac{[q_O]\,T^A\prod_{j\in S} A_j\ P_e(\widetilde U,\widetilde V)}
                  {(-1)^h(A)_{\underline h}},\qquad
                   q_O=\prod_{o\in O}q_o,                             \tag{7}
$$
where the underline denotes a falling factorial. This polynomial in the $w$ variables is homogeneous of degree $z+e$. Set $w_i=-1$. If it was independent of $w_i$, every term in the other $w$ variables of degree less than $z+e$ must vanish. For zero marks take all other $w$ equal to zero. We obtain the constant input.

For one or two marks write $F_U=\sum_{S\cup O}\widetilde U_j$ and $S_U=\sum_S\widetilde U_j$. Use the same subscripts for $V$. For one mark a basis is $F_U,S_U$. For two marks use
$$
 F_U F_V,\quad F_U S_V,\quad S_U F_V,\quad S_U S_V,\quad
         \sum_S\widetilde U_j\widetilde V_j,\quad
         \sum_O\widetilde U_j\widetilde V_j.                          \tag{8}
$$
Here the notation lists the input polynomials after substitution. Before substitution this is a basis by distinguishing membership and equality of the two marked indices. We have $h\ge p\ge e$. If $z=1$ omit the fifth column since it coincides with the fourth.

Choose two distinct sites named $0,1$ in $S\cup O$ before averaging over $S$. Set $w_0=t$ and all other $w$ in this list to zero. Use a unit list for $U$ supported at $a_0$, and when needed one for $V$ at $b_0$. Denote the row extracting $[t^j]$ by $ja_0 b_0$, omitting the last index for one mark. The following determinants are nonzero.

* For one mark, the rows $00,10$ have determinant
$$
                       \frac{hz(g+h)(g+2N)}{g^2 N^2}.
$$
* For two marks and $z=1$, rows $000,001,100,101,110$ have determinant
$$
 -\frac{h(g+h)^3(h-1)(g+h+1)(g+h+3)(g+2h+3)^2}
          {g^4(g+1)^3(h+1)^5}.
$$
* For two marks and $z\ge2$, append row $200$. The determinant is
$$
 -\frac{h^4 z^4(g+h)^3(h-1)(z-1)(g+h+1)(g+N+2)(g+2N+1)^2
                    (2g^2+3gN+8g+8N+8)}
            {g^5(g+1)^4(g+2)N^6(N-1)^3}.
$$

**Calculation of the determinants.** Here are entry rules and an [exact symbolic check](coefficients.py). Record membership in $S$ of just the $n$ named sites used in a row, including site $0$. An assignment with $v$ of them inside has weight $(z)_{\underline v}(h)_{\underline{n-v}}/(N)_{\underline n}$. Write $Q=q_0$ if $0\in O$ and zero otherwise. At a named site $j$ use
$$
              A_j=1+t(\mathbf1_{j=0}T+Q).
$$
The unnamed factors in $\prod_S A_j$ multiply to $1+(z-v)tQ$ since $Q^2=0$. For $U$ supported at $a_0$, the full sum is $F_U=T(1+t\mathbf1_{a_0=0})$ by direct expansion. The $S$ sum is $\mathbf1_{a_0\in S}A_{a_0}$. For the last column of (8) at $j\in O$ use
$$
 A_j^2\big(\mathbf1_{j=a_0=b_0}-q_j(\mathbf1_{j=a_0}+\mathbf1_{j=b_0})\big).
$$
Only named sites contribute. Finally discard repeated $q$ labels outside the powers of $T$ and replace $T^u$ times any squarefree monomial of degree $v'$ on $O$ by
$$
                      (-1)^{v'}\frac{(g+h)^{\overline u}}{g^{\overline{u+v'}}}.       \tag{9}
$$
Overlines denote rising factorials. This is $(-1)^{v'}(A+u)_{\underline{h-v'}}/(A)_{\underline h}$ from the coefficient in (7). These rules give the displayed determinants by expansion over at most four assignments. The highest $t$ degree used is strictly below $z+e$ in each case. Thus every selected coefficient of maximal degree in the marks on $B$ must vanish, a contradiction if $P\ne0$.

## 5. No single first letters

Suppose $z=0$, so $s=L>k$ and all occupied first coordinates are in $B$. Set the $w$ on $O$ to zero and $w_i=-1$. Then $A_j=1+Tw_j$ on $B$, and $A_o=1$ on $O$.

For $p=0$ take the powers $w_j^{n_j}$ on $B$ with one exponent decreased by one. The total is $r-1$ and the exponent of $T$ before extraction exceeds or equals $h$, since $2k+\sum n_j-1-h=s+1$. This detects the input.

For $p>0$ take all the powers $w_j^{n_j}$, of total $r-p<r$. Divide by the nonzero coefficient of $q_O$ in $T^{A}$ for $A=2k+\sum n_j$. Each assignment of marks on $B$ receives the nonzero weight $\prod_{j\in B}\binom{n_j+\gamma_j}{n_j}$. The remaining operation substitutes $U_o+q_o U_i$ on $O$ and likewise for $V$, then applies (9) with $g=s+3-p$. Terms using the $B$ coordinates of $U_i,V_i$ can only increase the degree in those coordinates. In the least such degree present we therefore need only the diagonal operation with $U_i=-\sum_O U_j$, and similarly for $V_i$.

With no remaining mark this is the identity. For one mark the sum is multiplied by $1+h/g$. For two, use the product of the two sums and the sum of same-site products, a basis since $h\ge2$. The first is multiplied by
$$
                       1+2h/g+h(h-1)/(g(g+1)),
$$
and the second gains $2/g$ times the first, by $q_o^2=0$. Thus the diagonal operation is invertible in every case. A nonzero coefficient would depend on $w_i$, contradicting (5).

This finishes both cases of (6). We conclude
$$
                                  L\le k .                            \tag{10}
$$

## 6. Short supports and moment independence

We now use the [moment calculation for orders through half the width](../maximal-moments/Proof.md#3-the-equation-on-moments), specifying how its size hypotheses are replaced. Write $[c^x U^y V^v w^l]$ for the sum over all $d$ sites of the indicated monomial. We omit the constant moment and use $d$ for a sum of ones.

Suppose first $k\ge p+1$. By (10) the input $H$ has at most $k+p$ occupied sites per monomial. Thus it can be written in products of at most $k+p$ power sums, at most $k$ involving the first coordinate. Indeed expand a sum over distinct labels by signed permutations, identifying indices within cycles. This only merges occupied sites. In (4) these power sums are the balanced moments, with the exponent of $w$ equal to the vector degree. On the input side we have $m\ge r$, so the representation in power sums is unique.

Expand (5) in moments, at first retaining $[c]$ and the sums of marked coordinates. Distinctness in a squarefree extraction is again imposed by signed permutations, with the additional labels from the scalar terms handled as in [the expansion of the coefficient](../maximal-moments/Proof.md#4-keeping-the-vector-factors-separate). The coefficient of each power of $\xi$ satisfies the following count.

* At most $k+1$ factors involve $c$, since only the common receiver can be added to the original first-coordinate sites.
* At most $r-1$ further factors can involve $w$.
* At most $p$ more nonconstant factors can occur, using only marked letters.

Consequently the product length is at most
$$
                            k+r+p\le r+2k-1=d .                        \tag{11}
$$
To impose the zero sums on the marked coordinates, replace each row by its centered row, for instance $U_j\mapsto U_j-[U]/d$. This still obeys the same count, since the number of factors involving $c$ cannot increase and all extra factors use marks. The $c$ row is left free.

On unrestricted lists, distinct products of at most $d$ nonconstant moments are linearly independent, regardless of their total degree. Indeed each has its own distinct-site orbit sum of that length with nonzero coefficient, and all other terms have shorter length. Thus after the centering substitution the expression vanishes formally. Dropping every term with $[U]$ or $[V]$ gives precisely the original formal expression with these moments set to zero. We may also drop terms containing $[c]$ now. It is important that we do this **after** proving formal vanishing.

More explicitly, the substitution for a first moment in any coordinate $x$ before extraction is
$$
       \sum_{j\ne i}(x_j+q_jx_i) A_j
               =T[xw]-\left(w_i-\sum_{j\ne i}q_jw_j\right)[x].
$$
It may be simplified to $T[xw]$ upon dropping $[x]$. Using this identity before expanding the remaining power sums respects (11), since each first moment is replaced by just one factor containing its vector letter. The unrestricted factors $[x]$ remain separate throughout. The surviving formal equation is therefore exactly the equation of [Lemma 3 of the previous proof](../maximal-moments/Proof.md#3-the-equation-on-moments), up to its common normalization $(-1)^m a!/2$.

**Checking the rest of that lemma.** The recovery proof in [Sections 4 and 5](../maximal-moments/Proof.md#4-keeping-the-vector-factors-separate) uses a maximal number of higher moments. At our widths the following checks ensure its conclusions continue to hold.

1. There are enough variables for (9) there. With $J$ higher moments and $z_0$ first moments, at most $J$ vectors can move. There are at most $r-1$ additional scalar labels, since a derivative either takes a scalar from a higher moment or uses one of the $z_0$ first moments. Thus the total of prescribed labels is at most $k+p+r-1\le m$. All falling factorials in the losses have order at most $r<a$.
2. In the exchange of the two possible receiving positions, formula (15) there gives $1/\binom{2k+D}{D-1}$ for the ratio of loss sums. Here $D\ge3$. We have $k\ge2$, since $k=1$ and (10) would give $r\le1+p\le3$. Thus $\binom{2k+D}{D-1}\ge\binom{D+4}{D-1}>D^2$ for $D\ge3$ by direct multiplication. This gives the same strict norm bound for the exchange.
3. The remaining single higher moment has the multiplier in (16) there with $d-1+r/2-\alpha(r-1)>0$ since $d\ge r+1$ and $\alpha<1$. The second derivative on the part with only first moments still detects that part.

These are the size requirements beyond independence of moments. Each input part has at most two letters outside the first coordinate, so [Lemma 4 on the small transfers](../maximal-moments/Proof.md#6-the-small-transfers-and-two-distinguished-slots) gives the required injectivity on that part. This contradicts a nonzero solution.

## 7. The one exceptional calculation

It remains to treat $k\le p$. The three-slot bound and (10) give $r\le k^2+p$. Since $r\ge5$ is odd and $p\le2$, the only possibility is
$$
                         k=p=2,\qquad r=5,\qquad a=9 .
$$
The first-coordinate powers must be $2,1$ on two distinct sites. With marks $U,V$, a spanning list of ten inputs is obtained as follows. Sum over ordered pairs $j\ne l$ of the $m=7$ old sites. Multiply $c_j^2 c_l$ by one choice from each of
$$
        \{U_j,U_l,\sum U_s\},\qquad \{V_j,V_l,\sum V_s\},
$$
or by $\sum U_s V_s$ as the tenth possibility. These sums are on the seven arguments of $H$ before substitution. Spanning follows by distinguishing placement at $j,l$, outside the pair, and coincidence of the two outside positions.

The [integer calculation](moments.py) evaluates the constant coefficient in $\xi$ of (5) on ten frames, with a common multiplier $2k+1=5$. For each receiver use the seven parameters $q_j$ modulo their squares and replace $w_i$ by $w_i+t$ modulo $t^3$. If $b_1,b_2$ are the coefficients of the product of the $q_j$ times $t,t^2$, the entry sums $5b_1-6w_i b_2$ over receivers. The rows of marks sum to zero and the first row is arbitrary. The [integer matrix and determinant](moments.txt) give determinant
$$
   \det M\equiv 8548\pmod{10009}.
$$
Thus this test has trivial kernel. This concludes the proof of (2). $\square$

## 8. Scope

For $\lambda=(2a+1,(a+1)^{a-2},1)$, the result gives ranks $383$ at $a=25$ and $23\,911\,834$ at $a=101$ by the partition formula. This removes the remaining high orders at these weights and in the three other families in (1). The first-coordinate degree bound in Section 2 holds more generally for symmetric cofactor inputs. The later steps use the two-mark hypothesis, both in the matrices of Section 4 and in the last transfer of Section 6. Neither the full adjacent comparison by this lift nor the unrestricted ordinary conjecture follows.

# Direct highest lifts using pairs of mixed coefficients

This note uses the definitions and Propositions 1–2 of [Flags](Proof.md). It gives a different finite comparison when the diagram below the second row is tall. It does not assert that its consequence for ordinary multiplicities improves on previously known regions.

## 1. Statement

Write $p=|\nu|$, $x=B-jb$, $c_j=\binom j2$, and $p_-=\sum_{i<j}\nu_i$ where $i$ starts at one. Put
$$
  R_j(\nu)=
  \begin{cases}
      2\nu_1,&j=1,\\
      3\nu_1+\nu_2,&j\ge2.
  \end{cases}
$$
Assume $a\ge2j+3$, $j\ge1$, and the hypotheses (1), (2) of Flags. Then
$$
 \boxed{\qquad
 b\ge x+\left\lfloor\frac{p+3p_-}{2}\right\rfloor+
              R_j(\nu)+2c_j+1
   \quad\Longrightarrow\quad G_j(b,B)\ge0 .
 \qquad}                                                       \tag{1}
$$
At $j=1$ this gives the first increment comparison if $2b\ge B+\lfloor p/2\rfloor+2\nu_1+1$. At $j=3$ it bounds the change of $G_2$ in the direction $(a-2,2)$, with coefficient $1/2$ on the area in rows after the fourth.

The bound in (1) implies (5) of Flags. Indeed $\sum_{i\le j}\nu_i\le p_-+\nu_1$ and $2c_j\ge c_j+j-1$ for $j\ge2$. For $j=1$ the assertion is immediate. Consequently we only have to lift the coefficient of
$$
                              Z_j\,\mathcal I_{a-j}(Y+z) .
$$

## 2. Binary contractions

In the polynomial ring $T/(Q_0,\ldots,Q_{j-1})$, use $x_0,y$ for the first two letters to distinguish $x_0$ from the scalar exponent $x$. Denote the polarized generators by
$$
 A_{i,r}(v_1,\ldots,v_r)=[x_0^{a-i-r}y^i v_1\cdots v_r],
 \qquad Q_i=A_{i,0},\qquad u=Q_j.
$$
The brackets denote a single symmetric tensor generator. They are multilinear in the displayed vector arguments. Write $E$ for the derivation sending $y$ to $x_0$ and killing the other letters. With $n=a-j$, put $P_s=Q_{j+s}/\binom{j+s}j$ for $0\le s\le n$, so $EP_s=sP_{s-1}$ and $P_0=u$.

For $h\ge0$ and $0\le s\le hn$ let
$$
 P^{(h)}_s=\binom{hn}s^{-1}[t^s]
                   \left(\sum_{l=0}^n\binom nl P_l t^l\right)^h.
$$
Then $EP^{(h)}_s=sP^{(h)}_{s-1}$ by the product rule. For $h=\lceil i/n\rceil$ define
$$
 C_{i,r}=\sum_{s=0}^i(-1)^s\binom is P^{(h)}_s A_{i-s,r}.
$$
This expression has polynomial degree $h+1$ and is killed by $E$ when its vector arguments are killed by $E$. It is triangular with first term $u^h A_{i,r}$. We will use $C_{i,r}/u^{h+1}$, of polynomial degree zero. Its exponent of $y$ is $i-j$.

## 3. Removing the other two raising directions

With a transverse letter $v$ set
$$
 \alpha(v)=C_{j-1,1}(v)/u^{\lceil(j-1)/n\rceil+1},\qquad
 \beta(v)= C_{j,1}(v)/u^2-(P_1/u)\alpha(v),
 \qquad v^*=v-\alpha(v)y-\beta(v)x_0 .
$$
In this paragraph the symbol $C_{i,r}(v)$ means the same multilinear bracket formula even when $v$ is specialized to $x_0$ or $y$. Directly,
$$
 \alpha(x_0)=0,\quad\alpha(y)=1,\quad
 C_{j,1}(x_0)=u^2,\quad C_{j,1}(y)=uP_1 .
$$
Thus $\beta(x_0)=1,\ \beta(y)=0$. For a transverse $v$ one has $E\alpha(v)=0,\ E\beta(v)=-\alpha(v)$. It follows that $v^*$ is killed by $E$ and by all shears from the transverse letters into the first two letters. Substituting $v^*$ is equivariant in the transverse letters.

In type $\nu$, this substitution adds at most $R_j(\nu)$ to the order of the pole at $u=0$. Indeed use a Young symmetrizer with alternating columns on the tensor inputs. Each column has at most two replacements because the correction takes values in the span of $x_0,y$. One replacement costs at most three powers of $u$ and two cost at most four, since the latter appear through $\alpha\wedge\beta=\alpha\wedge C_{j,1}/u^2$. For $j=1$ one has
$$
 \alpha=A_{0,1}/u,\qquad
 \beta=A_{1,1}/u-2P_1 A_{0,1}/u^2
$$
and both a single and a double replacement cost at most two. This proves the stated estimate.

## 4. Realizing the two alphabets

Use the free generators of the source presentations from Flags. The positive alphabet consists of pairs $(d,r)$ with $d,r\ge0$ and $2\le d+r\le n$. The corresponding generator has weight $z^d h_r(Y)$. The other alphabet consists of $(-l,r)$ with $2\le l\le j$, $1\le r\le l$.

For a positive scalar generator $(d,0)$ use
$$
                \frac1u\sum_{s=0}^d(-1)^s\binom ds (P_1/u)^s P_{d-s}.
$$
This is killed by $E$ and its pole has order at most $d$, using $P_0=u$ in the last term. For any mixed generator $(d,r)$, including negative $d$, we may use $C_{j+d,r}/u^{h+1}$ with the substitutions of Section 3.

We now reduce the total cost of the mixed generators. For two factors of types $(0,r),(0,r')$ with $r,r'\in\{2,3\}$ use the joint expression
$$
   u^{-2}\sum_{s=0}^{2j}(-1)^s\binom{2j}s\, A_{s,r}A_{2j-s,r'} .
                                                               \tag{2}
$$
For two factors of type $(1,1)$ use the same formula with $2j+2$ in place of $2j$ and $r=r'=1$. For $(0,2),(1,1)$ use $2j+1$ and $r=2,r'=1$. Each expression exists since $a\ge2j+3$. Each is killed by $E$ by cancellation of consecutive terms and is used with all transverse letters replaced by $v^*$. It has the correct $y$-weight and costs two powers of $u$ before substitution.

The resulting maps on each profile of generators are injective, and images from different profiles are independent. Here is a verification. Polarize the input and average over all permutations of equal factors so a chosen pairing acts on the symmetric power. Restrict the output to the slice $u=1$, $P_1=0$, $C_{j-1,1}=C_{j,1}=0$. These equations solve for $A_{j-1,1},A_{j,1}$ in terms of coefficients of smaller $y$-index. On the slice $v^*=v$ and the other mixed coefficients and $P_d$, $d\ge2$, are algebraically independent.

Order the mixed monomials lexicographically by their counts at indices $i=0,1,2,\ldots$, preferring fewer factors at the earliest differing index. The first term of an unpaired mixed factor is the corresponding $A_{j+d,r}$. For pairs of equal $d$ the first term is the central one of (2) or its variant. Any other term gives an extra factor of smaller index, even after the two eliminated variables are replaced. In the pair $(0,2),(1,1)$ the term with reversed indices contains the eliminated $A_{j,1}$ and is lower for this reason. The desired index assignment has nonzero binomial coefficient. Thus the first part of the output of every profile is a nonzero scalar times its original monomial expression in independent variables. The scalar factors become $P_d$. The averaging preserves this first part. Since the profile contains exactly the original indices and transverse degrees, the first parts recover arbitrary sums of profiles by triangularity.

## 5. Cost and passage to highest vectors

For the positive mixed alphabet one has $h+1\le d+r/2$ except at $(0,2),(0,3),(1,1)$. Indeed $h\le2$ and $h=2$ requires $d>a-2j\ge3$. The exceptions have excess $1,1/2,1/2$, respectively. Pair equal types first. Of the remaining at most three exceptional factors, an unpaired $(0,2)$ can be paired with either other type. Without $(0,2)$ the two remaining excesses sum to at most one. All pairs cost at most the sum of their $d+r/2$ budgets, giving total excess at most one.

Let the negative alphabet contribute transverse degree $p_Z$ and scalar exponent $-s$. One only needs components with $p_Z\le p_-$ because the $\mathrm{GL}(Y)$-types of $Z_j$ have height at most $j-1$ by Cauchy's formula. Also $s=p_Z+e$ with $0\le e\le c_j$ by the degrees in the scalar coinvariant algebra. On these components each negative generator of level $-l$ costs at most $l$, giving a total at most $s$. The positive alphabet has scalar exponent $x+s$ and transverse degree $p-p_Z$. The overall cost including substitution is therefore at most
$$
 s+(x+s)+\frac{p-p_Z}{2}+1+R_j(\nu)
   \le x+\frac{p+3p_-}{2}+2c_j+1+R_j(\nu).
$$
Pole orders are integers. More explicitly, we restrict the free presentation to the indicated $(p_Z,s)$ and take a $\mathrm{GL}(Y)$-equivariant section of the quotient in each such component. These components and their positive factors suffice to cover the entire required source multiplicity. All maps above preserve transverse types.

Multiply the lifted degree-zero vectors by $u^b$. Under (1) the results are polynomial and remain independent. They have degree $b$, $y$-weight $jb+x=B$, and their transverse highest vectors are highest for the full upper triangular unipotent group. Proposition 1 of Flags identifies the resulting target highest dimension with $F_j^T$. This proves (1). $\square$

In the ordinary case $G_1$ telescopes from $b=a$, giving comparison for $a\ge5$, $b\ge a$ if $B+\lfloor p/2\rfloor+2\nu_1\le2a+1$. The gap hypothesis holds at every $b\ge a+1$ in this range. The block-restriction draft already contains a wider region for ordinary comparison itself. The present argument additionally realizes the corresponding first increments and higher differences.

# Recovering the remaining degrees by a single transfer

Assume (2) of the [main argument](Proof.md), and retain the notation $f=\lfloor K/5\rfloor$, $J=\lfloor9K/10\rfloor$, $Z=S_\nu V_N^*/F_f(N)$. We prove (6) there using the [incidence condition](Incidence.md) and the [contraction of one whole generator](Contraction.md). The main point is to keep track of a determinant before projection to full label support.

## 1. A transfer lemma

Let $g$ have dimension $q$ with basis $g_1,\ldots,g_q$. Use the standard exterior metric on $\mathcal E(L)=\bigwedge(L\otimes g)$ for a Hermitian site space $L$. Write
$$
 \Delta_w=\bigwedge_{i=1}^q(w\otimes g_i),\qquad
 \mathcal D(A)=\sum_{w\in A}\Delta_w\wedge\mathcal E(L)
$$
for a subspace $A\subseteq L$. A linear map $L\to L'$ carrying $A$ into $A'$ carries $\mathcal D(A)$ into $\mathcal D(A')$. In particular, $\mathcal D(A)$ is stable under weight projection for any torus preserving $A$, and under the infinitesimal actions of endomorphisms preserving $A$.

Let $v,c$ be orthonormal site directions, and let $e_j$ be orthonormal site vectors indexed by a nonempty set $I$, perpendicular to $v,c$. Set $u_I=\sum_{j\in I}e_j$. Write $E_{v,j}$ for the derivation sending $e_j$ to $v$ and all perpendicular vectors to zero, with $E_{v,c}$ defined in the same way.

**Lemma.** Suppose $Y=P X$ where $P$ is any orthogonal projection, $X\in\mathcal D(\langle v,c,u_I\rangle)$, and $Y$ has $v$-degree $q-d$ and satisfies $E_{v,c}Y=0$. Then
$$
                   \left(\sum_{j\in I} E_{v,j}\right)^dY=0
                       \quad\Longrightarrow\quad Y=0 .             \tag{1}
$$

Indeed, apply all shears fixing $v$, sending $c$ to $c+\alpha v$ and $e_j$ to $e_j+\beta v$ for $j\in I$, and fixing the perpendicular complement. The two raising operators commute. The $v$-degree $q$ component of every sheared $Y$ is zero by the hypotheses on the operators. The space of $v$-degree $q$ is exactly $\Delta_v\wedge\mathcal E(L)$. Taking adjoints of the invertible shears shows that $Y$ is perpendicular to $\Delta_w\wedge\mathcal E(L)$ for every $w=v+\bar\alpha c+\bar\beta u_I$. Scaling and taking closure give the same conclusion for all $w\in\langle v,c,u_I\rangle$. Therefore $\langle Y,X\rangle=0$, and this is $\|Y\|^2$ by orthogonal projection. This proves (1). No commutation between $P$ and the shears is needed.

## 2. Retaining the determinant through the support projection

Use [the pair analysis](Incidence.md). After the elementary charges and removable coefficients, use
$$
 s=D-2-h-2u_0\ge0,\qquad r\ge2,\qquad k=h+\mathbf1_{\{r\ \mathrm{odd}\}} .
$$
Fix a scalar monomial in the outside permutation coordinates, with multiplicity $\alpha_i$ on site $i$. One may use the equivariant inclusion of the centered scalar space into the full permutation space. Equal positive exponents give one color. Write $s_0$ for the number of marked sites, so $s_0\le s$. The other sites are free. The coefficient under consideration is invariant under permutations of each color and of the free sites.

In the free sites fix a subset $L_1$ of $l$ singleton labels and put $I_0=O\setminus L_1$, $H=|I_0|=N-l$. The remaining free sites have degree at least two, and every marked site has degree at least one. We sum over all such degrees, without fixing them individually. The remaining site conditions are an orthogonal projection $P_0$ on the degrees at $I_0$.

Let the marker direction be $v$. The exterior array $\Phi$ in [Incidence, Section 3](Incidence.md) before projection to full outside support contains the factor
$$
                           \Delta_{\sum_{i\in O}e_i}.               \tag{2}
$$
Indeed the $\partial_j$ acting on input wedges dualize to insertion of the all-ones covector in every slot. In the exterior algebra with columns indexed by $g$, their product is exterior multiplication by (2), with the fixed column orientation. Equivalently one can first insert (2) into the whole transverse tensor, including the marker, and then group the exterior generators by sites. The sign of moving the inserted factor past the marker in its $r$ slots is $(-1)^r$, independent of the marker subset. The condition that the union be $O$ is the orthogonal projection to strictly positive outside degrees. This is the determinant shift from [Two, Section 4](../double-power/Two.md).

Project to degree one at each site of $L_1$ and identify all these site directions with a single new direction $c$. This identification is injective on the invariant singleton tensor. In fact the singleton block in the grouped exterior algebra is alternating in its $l$ column indices, and taking their exterior product gives the usual isomorphism to $\bigwedge^l g$ up to a nonzero scalar. If $l=0$ adjoin an unused $c$. Before the singleton projection, (2) puts the array in
$$
               \mathcal D\!\left(\langle v,u_{I_0},e_i\ (i\in L_1)\rangle\right).
$$
The individual singleton degree projections preserve this space by Section 1. Identifying the singleton sites with $c$ therefore gives a tensor in $\mathcal D(\langle v,c,u_{I_0}\rangle)$. We have still to apply $P_0$.

The two active factors are $\bigwedge^r g\otimes\bigwedge^l g$ at the sites $v,c$. For each constituent of lengths $q-m,b$, project to it and raise to highest weight on these two sites. This realizes exactly the embedding by its two exterior columns in [Incidence, Section 4](Incidence.md), so
$$
                    b=r+l-q+m\le l,\qquad m\le q-r .
$$
To spell out this operation, exterior Cauchy on $\langle v,c\rangle\otimes g$ pairs the indicated column constituent with the two-site $\mathrm{GL}_2$ module of highest weight $(q-m,b)$. Use the isotypic projection on the two-site module, then apply $E_{v,c}^{\,q-m-r}$ at its weight $(r,l)$. This is nonzero and injective there by the elementary $\mathfrak{sl}_2$ string. Equivalently the isotypic projection can be obtained by averaging against the compact two-site group character or by a polynomial in its Casimir. The operations preserve $\mathcal D(\langle v,c,u_{I_0}\rangle)$ and commute with $P_0$. They preserve the column action and do not change degrees of the remaining labels.

Consequently the active highest tensor $Y_0$ has the form
$$
 Y_0=P_0 X_0,\quad X_0\in\mathcal D(\langle v,c,u_{I_0}\rangle),\quad
 E_{v,c}Y_0=0,\quad (\deg_v,\deg_c)Y_0=(q-m,b).                  \tag{3}
$$
The active highest tensors over all the choices above jointly detect the associated coefficient by the previous support argument. Both $X_0$ and $Y_0$ have column highest type $\nu'+(1^q)$. In particular $m\le q-l$ as well, so $H\ge M+m$.

## 3. One contraction and one transfer

The direct case is $H+\mathbf1_{\{b>0\}}\le N-1$. Put $Y=Y_0$, $I=I_0$, and $d=m$. Then (3) gives precisely the hypotheses of the transfer lemma.

The full case is $H+\mathbf1_{\{b>0\}}=N$. Here $l=b=0$ or $l=b=1$, so $r=q-m$. For a retained coefficient one has $m\ge k$, by the removable cases of [Incidence, Section 2](Incidence.md). If $k=0$ the incidence gives zero outright. Otherwise [the contraction lemma](Contraction.md) jointly detects (3) by contracting one entire generator of some color and size $1\le t\le k$ into the negative exterior power, with $t\ge2$ for color zero.

In the current notation this operation is particularly simple. Choose one label $j$ of the specified color in $I_0$, keep its exterior degree $t$ and replace its site vector by $v$. Denote the map by $L_{j,t}$. After the determinant twist, the identification
$$
               \bigwedge^{q-m}g \simeq
                          \det(g)\otimes\bigwedge^m g^*
$$
sends exterior multiplication by the extracted $\bigwedge^t g$ to contraction against the $m$-form, up to the fixed orientation sign. To make the signs explicit, group the exterior factors first by $v,c,e_j$ in that order, then by the other sites. Replacing $e_j$ by $v$ moves its $t$ factors past the $b$ factors at $c$ and wedges them onto the $v$ factors, with sign $(-1)^{bt}$. Reordering the other sites uses the usual graded permutations in both descriptions. On the invariant tensor it suffices to use one chosen label of each color, since all other choices are conjugate. This is the whole-generator contraction of [the contraction lemma](Contraction.md) and [the adjoint calculation](Adjoint.md), with $\bigwedge^b g$ left unchanged. It can also be expressed on the part of degree $t$ as $E_{v,j}^t/t!$.

Set $I=I_0\setminus\{j\}$, $Y=L_{j,t}Y_0$, and $d=m-t$. The projection $P_I$ imposing the original degree conditions on $I$ gives
$$
                       Y=P_I L_{j,t} X_0 .                         \tag{4}
$$
Indeed the condition at $j$ is redundant after its degree has been fixed to an allowed $t$. Before that projection,
$$
 X_0\in\mathcal D(\langle v,c,u_I,e_j\rangle).
$$
This space is preserved by the projection to degree $t$ at $j$. Sending $e_j$ to $v$ then carries it into $\mathcal D(\langle v,c,u_I\rangle)$. Moreover $E_{v,c}$ commutes with $L_{j,t}$, so $Y$ has zero raising operator from $c$ to $v$, and has $v$-degree $q-d$. This verifies the transfer hypotheses also for (4).

In either case apply the single map
$$
                    Y\longmapsto \frac{1}{d!}
                            \left(\sum_{j\in I}E_{v,j}\right)^dY . \tag{5}
$$
It is injective on the indicated space by Section 1. All coefficients with intermediate degree restrictions may be summed before applying it, subject only to the fixed parameters of (3) and, if applicable, (4). The result has degree $q$ in $v$, hence factors by $\Delta_v$. Dividing out this factor leaves column highest type $\nu'$ on the sites $I$ and the optional site $c$ of degree $b$. It preserves the invariance of the input under each remaining color group, because (5) treats all sites of $I$ alike. There are at most $N-1$ sites. In particular there is no separate scalar parameter for the negative contraction.

## 4. Recovery on raw labels

Here we detail the records and the loss of support. The surviving marked positions are kept with their original positive $\alpha_i$ even if their transverse degree becomes zero. The optional $c$ position is distinguished separately. The remaining free positions originally had degree at least two. At most $d$ of their degrees can have dropped below two by (5), because the total number of replacements was $d$.

Project the output to the number $\gamma$ of free positions of degree zero, with $0\le\gamma\le d$. These projections jointly detect the output. Work on the $N-1$ independent coordinates of [the support lemma](Raw.md), after eliminating one fixed label. Place the marked positions and optional $c$ in fixed places with their indicated symmetries. For the free positions keep the coefficient at any one specified set of $\gamma$ zero positions, deleting these empty factors. It determines the others by invariance. Place the remaining positive free positions on the unused coordinates, summing over placements. This is injective because the positive support among those coordinates identifies the image of the placement, and the permutations within it preserve the coefficient. Different positive support sizes give disjoint raw components.

In addition to the surviving positive scalar exponents, record $u_0,h,m,\gamma$, whether $c$ is present and whether a whole generator was removed. In the latter case also record its size $t$ and original scalar exponent $\alpha_j$, possibly zero. These records suffice. In a raw component the number of positive free positions, plus $\gamma$, plus the number of surviving marked positions, plus one if a whole generator was removed, gives $H$. Thus $l=N-H$ is known. The degree at the distinguished position gives $b$ when present, and otherwise $b=0$. Now $r=q-m+b-l$ is also known. The removed exponent restores the original scalar multiset. In particular $l,r$ need no individual record, even when $q$ is arbitrarily large.

The number of free positions still of degree at least two is at least
$$
             H-s_0-1-d\ \ge\ M+m-s-1-m\ \ge\ M-D+1\ >\ f .
$$
At most $s+2\le D$ labels are excluded from free permutation, including the eliminated one and the optional $c$. Therefore [the support lemma](Raw.md) at $T=f$ (since $f\le M-D+1$) shows that this entire sum of raw components embeds into $Z$, and the embedding is equivariant for permutations preserving the positive scalar exponents and fixing the two distinguished labels when present. In particular the image is invariant for the stabilizer required by these data. This counts the direct sum, since the disjointness in [the support lemma](Raw.md) was proved for the whole raw space satisfying those bounds.

## 5. Scalar payment

The elementary contributions of [Incidence, Section 1](Incidence.md) after the allowance on $F_M(N+1)$ use only scalar multiplicity marks, an eliminated label and at most one further fixed label. Indeed use one exponent per positive scalar multiplicity, with the optional additional fixed label at $r=1$. If that label is also marked, record its exponent separately and omit it from the ordinary marks. The quotients there by $F_M(N)$ or $F_{M-1}(N)$ are images of $Z$ and invariants are exact.

At fixed surviving multiset of positive scalar exponents there are at most
$$
          4D^2(q+1)^2(D+1)^2+2D^2(D+1) \le K^{13}                \tag{6}
$$
records. The first term allows $D^2$ choices of $(u_0,h)$, at most $q+1$ each for $m,\gamma$, two flags and $D+1$ choices each for $t,\alpha_j$, with dummy entries when needed. The elementary term uses $D^2$ choices of $(u_0,h)$, including $h=-1$, two types of cost and a possible exponent at the extra fixed label. When that extra label is a scalar zero, its exponent is recorded as zero. We can always fix a further spare label for elimination if one is unnecessary in that term. The estimate follows from $D\le K/10$, $q\le K^4$ and $K\ge2^{18}$.

Use $L=13\lceil\log_2 K\rceil$ bits for these records. Assign scalar exponents as follows.

* Give each ordinary marked site exponent $2\alpha_i$. These have sum at most $2D$.
* Give the eliminated site and the additional fixed site exponents $2L+1,2L+3$ respectively. Use a fresh site when no additional one is needed.
* Give each set bit in position $i$, $1\le i\le L$, a fresh site of exponent $2i-1$.
* Use one final fresh site to reach total degree $J$.

The last exponent exceeds both $2D$ and $2L+3$. In fact
$$
             4D+(L+3)^2<J .
$$
For $n_0=\lfloor\log_2 K\rfloor\ge18$, the bound $(13(n_0+1)+3)^2\le2^{n_0}/4$ holds at $18$ and persists by successive ratios. The inequality now follows from $4D\le0.4K$. Before the last site the total is at most $2D+L^2+4L+4$, which gives the claimed separation. There are enough labels since $J<N$.

Consequently one can read off the last exponent as the largest, read the surviving scalar multiset from the remaining even exponents, and then decode the record using the odd exponents. Different pairs of multiset and record give disjoint monomial orbits. Each output stabilizer is contained in the required stabilizer of the transverse component. A monomial orbit in $P_J(N)$ paired with $Z$ contributes exactly the dimension of the invariants under its stabilizer, by Frobenius reciprocity. Summing gives (6) of the [main argument](Proof.md). $\square$

# Removing the exceptional type at four receivers

Use the slot convention twisted by $\det^{-d}$. Let $A$ be the three original slots $x,y,z$, and $u,v,w,\ldots$ the receiver slots. Let $P>0$ and consider a vector $L$ at weights $(P,-P,0)$ on $A$ and $-2$ at each receiver, symmetric in the receivers. Suppose that, on $A$ and any two receivers, it is supported on
$$
 \mathrm A_2=(p,q,0,0,-p-q-4)\quad (p\ge P\ge q\ge0),
 \qquad
 \mathrm B_2=(P,P,0,-P-2,-P-2).
$$
In particular this applies to $L=E_{x,y}^P K_{3,r}$ under the [two-receiver classification](TwoReceivers.md), since unused receivers are spectators.

**Claim.** At three receivers the only types with a nonzero $\mathrm B_2$ projection are
$$
                       \mathrm B_3=(P,P,P,-P-2,-P-2,-P-2).
$$
At four receivers no $\mathrm B_2$ projection survives.

## 1. A conditional Casimir test

Fix a full slot label, and two receivers $u,v$. Project to a fixed type $\mu$ on the common earlier slots $C$ (all but $u,v$). If only one middle type $\rho$ on $C,u$ can support this projection, then the same holds on $C,v$ by symmetry. The pair Casimir acts by a scalar on this vector because
$$
 E_{u,v}E_{v,u}+E_{v,u}E_{u,v}
      = C_{C,u,v}-C_{C,u}-C_{C,v}+C_C ,
$$
where $C_I=\sum_{i,j\in I} E_{i,j}E_{j,i}$ is the quadratic Casimir on the slots in $I$.

Therefore $\rho$ is the only interlacing row of its sum between $\mu$ and the full label. Indeed in the Gelfand–Tsetlin basis each pair of such rows differing by one box move is connected with nonzero coefficient by the pair Casimir, by the same two-step argument as [the two-donor lemma, Section 2](../critical-factor/Pair.md#2-two-overlapping-pairs). The allowed intervals for the entries of the middle row are independent by interlacing. If any distinct row is possible then a neighbor is possible, by taking one increasing and one decreasing coordinate toward that row.

All support restrictions here are imposed before fixing a finer prefix. Projection to a block type commutes with the constraints inside that block, and the nested central projections commute with one another.

## 2. Three receivers

A nonzero $\mathrm B_2$ projection on $A,u,v$ has a nonzero projection at some type
$$
                    \mu=(P,j,-j,-P-2),\qquad 1\le j\le P
$$
on $A,u$. Indeed the displayed list allowing also $j=0$ follows by interlacing. If only $j=0$ occurred, the type on $A$ would have to be $(P,0,-P)$ by the $x$ weight $P$. The middle row at $j=1$ interlaces the same two endpoints, a contradiction to the conditional Casimir test inside that $\mathrm B_2$ projection.

Fix such a $\mu$ and a full six-slot type $\lambda$ supporting the indicated projection. On each of $A,u,v$ and $A,u,w$ only $\mathrm B_2$ is possible after fixing $\mu$, because $\mathrm A_2$ would force the third part of $\mu$ to be zero. Hence the test applies with last two slots $v,w$.

Write
$$
 \lambda=(P+a,P,b,-c,-P-2,-P-2-e),\qquad
 c+e=a+b+2,
$$
where $a,e\ge0$, $0\le b\le P$, $0\le c\le P+2$. In the proposed middle row $\mathrm B_2$, entry three can always decrease if $c>0$, since $j>0$. Thus when $c>0$ there is no increase available at entry one or four. This forces $a=0$ and $c=P+2$, whence $b=P$ and $e=0$. When $c=0$, entry four increases and entry five decreases, impossible. This proves the assertion at three receivers.

## 3. Four receivers

A $\mathrm B_2$ projection at two specified receivers would force $\mathrm B_3$ on each triple containing them. The full label is then
$$
 \lambda=(P+a,P,P,-c,-P-2,-P-2,-P-2-e),\qquad c+e=a+2,
$$
where $a,e\ge0$ and $0\le c\le P+2$. At middle row $\mathrm B_3$ entry three can decrease, while either entry one or entry four can increase unless $a=0,c=P+2$. That exception is impossible by the sum. This contradicts the conditional Casimir test and finishes the proof.

## 4. An overlap lemma for one positive row

We give a separate branching observation for rational representations. Take $N$ slots consisting of $C$ and two more $u,v$, where $c=|C|=N-2\ge2$. Fix an irreducible rational type $\lambda$ having at most two positive parts, with $b$ negative parts, $b+2\le N$. Let a vector $F$ in this type satisfy the following conditions.

* On each of $C,u$ and $C,v$, it is supported on types with at most one positive part.
* On $C$ it lies in a type $\mu=(M,0,\ldots,0,-\delta_j,\ldots,-\delta_1)$ with $M>0$ and $j\le c-2$ negative parts.

Then $F=0$ if $\lambda$ has two positive parts.

It suffices to prove the assertion for a highest vector of the $C$ action, since that action preserves both support conditions. One may project to fixed weights at $u,v$ for the same reason.

### 4.1. The model and its projections

Use a pair of matrices $X,Y$ with $N$ columns and $2,b$ rows, respectively. Under the slot group $X$ transforms standardly and $Y$ dually, by
$$
                      X\mapsto Xg,\qquad Y\mapsto Yg^{-\mathsf T}.
$$
Use polynomials restricted to the locus $XY^{\mathsf T}=0$. If $\lambda$ has two positive parts $(a_1,a_2)$, a highest product of initial minors of $X$ of type $(a_1,a_2)$ times a highest product of terminal-column minors of $Y$ of the required negative weight survives, since their active columns are disjoint. Its slot-group span realizes the desired irreducible. All these polynomials have $X$ row highest weight $(a_1,a_2)$ for the separate two-dimensional row group, since that action commutes with slot operations.

Here are details of a fact about a block $H$ of columns. Write $Z_H=\sum_{i\in H}X_iY_i^{\mathsf T}$. In the raw polynomial ring the isotypic part for $H$ of a type with at most one positive part $a$ is spanned by expressions in which, besides the columns outside $H$ and entries of $Z_H$, the positive letters on $H$ are $a$ copies of a single linear combination of the two $X$ rows. For a highest vector these unpaired positive letters use the first column of $H$, and the unpaired negative letters use only the last $j$ columns if the type has $j$ negative parts.

To see this, for the slot space $W$ of $H$ take the highest product in $\operatorname{Sym}^a W\otimes\mathbf S_\delta W^*$, with $\delta$ given by the reversed negated negative parts. Use zero positive degree if needed. The positive and negative slots of the highest product are disjoint. Each equivariant map of this irreducible to the raw polynomial ring lifts and extends by complete reducibility to a map of tensor powers with standard and dual factors. By moving factors across by duality and using Schur–Weyl duality, these maps are spanned by pairing a standard with a dual input, inserting an identity pair at the output, and passing through remaining factors with permutations. An input pairing kills this highest product. An output pair gives an entry of $Z_H$. The remaining positive letters have symmetric flavor indices, since their input is symmetric, so are spanned by powers of a single row combination. The general isotypic assertion follows by applying changes of basis on $H$. The same assertions hold for restrictions to the locus, by equivariant lifting in fixed bidegrees.


### 4.2. Comparing the two representations

Apply this fact first to $H=C\cup\{u\}$. Replace $Z_H$ by $-X_vY_v^{\mathsf T}$. In each resulting term every positive letter on $C,u$ uses the same row combination $tX_i$ for a row vector $t$, with $t$ allowed to vary between terms. Project again to the chosen $C$ highest space, which fixes $F$. This projection can be performed termwise, preserving the property for each $t$, since the polynomials in that single row combination form a $C$-stable subspace. More explicitly one can use the isotypic projector for the chosen $C$ type followed by its highest-weight projector, obtained by averaging against the character and then the torus weight on the compact form. These operators preserve every $C$-stable subspace and commute with passage to the quotient.

Apply the highest-vector version of the same fact to $C$ with this single row. We obtain polynomials using $X,Y$ at $u,v$, the last $j$ columns of $Y$ in $C$, the factor $(tX_1)^M$ with $1$ the first column of $C$, and entries of
$$
                 tZ_C=-(tX_u)Y_u^{\mathsf T}-(tX_v)Y_v^{\mathsf T}.
$$
After replacement, the resulting expression uses only
$$
              X_1,\quad Y_{c-j+1},\ldots,Y_c,\quad
                          X_u,Y_u,X_v,Y_v                               \tag{8}
$$
if $C$ is numbered $1,\ldots,c$. The $X_1$ and $X_u$ occurrences in any one term still use a single row combination. Hence its coefficient tensor in these two vector arguments, polarized within each multidegree, is symmetric across **all** their occurrences.

The entries in (8) are algebraically independent on the locus. Indeed take $X_1$ nonzero, choose $X_2$ independent of it, and set the other $X$ columns in $C$ to zero. Choose $Y_1,Y_2$ to realize the prescribed matrix $-X_uY_u^{\mathsf T}-X_vY_v^{\mathsf T}$ as $X_1Y_1^{\mathsf T}+X_2Y_2^{\mathsf T}$. This uses $j\le c-2$.

Repeating with $C,v$ gives the very same polynomial in (8) and symmetry among the $X_1,X_v$ occurrences. Since $M>0$, the two symmetries give full symmetry among all $X$ occurrences, separately in each multidegree. The locus and the polynomial subring in (8) respect the row group on $X$. This full symmetry allows only a one-row highest weight on $X$, contrary to $a_2>0$. This proves the overlap lemma.

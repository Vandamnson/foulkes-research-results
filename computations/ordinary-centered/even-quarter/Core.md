# Four determinant tensors for a prescribed list

This lemma supplies the first step of the [even-width comparison](Proof.md). We use positive letters and the symmetric algebra convention over $\mathbb C$.

## 1. Statement

Let $q\ge2$, $d=q+1$, $H=\mathbb C^d$. Fix integers $M\ge1$, $U=\lceil8M^{2/3}\rceil\ge d$, and $0\le e\le U$. A list of $k$ pairs $(s_i,t_i)$ satisfies
$$
         2\le t_i<U,\qquad 0\le s_i\le t_i,\qquad
         \sum_i t_i=M,\qquad k\ge 4d^2 .
$$
Use core degrees $p_i=q+t_i-s_i$. Suppose $N\ge 64d^2U$ and
$$
                  \sum_i p_i+e+qN=dc,\qquad c\ \text{even}.                    \tag{1}
$$
There are at least four independent tensors of character $\det^c$ in
$$
        \operatorname{Sym}^N(\operatorname{Sym}^q H)
          \otimes\bigotimes_i\operatorname{Sym}^{p_i}H
          \otimes\operatorname{Sym}^e H                                      \tag{2}
$$
symmetric in the factors of each equal pair $(s,t)$.

We call the first factor the ground part. Evaluate a tensor on a ground functional $G\in(\operatorname{Sym}^q H)^*$ and one covector per labelled slot, including the auxiliary slot of degree $e$. Symmetry of slots of a type is equivalently the use of a symmetric power of their space. Multiplication followed by symmetrization across equal types is multiplication in a polynomial ring with a separate alphabet per type, including ground and auxiliary types. In particular a fixed nonzero factor preserves linear independence. This observation lets us treat disjoint sublists separately even if a type occurs across several sublists.

## 2. A supply of invariant factors

For any $p\ge q$ we have a polynomial $D_p$ of degree $2d$ in a functional on $\operatorname{Sym}^p H$, transforming by $\det^{2p}$, nonzero at the functional
$$
                         F_p(f)=\sum_{j=1}^d f(u_j^*)
$$
given by the dual basis. Here is the construction. Arrange $2d$ columns in $d$ ordered pairs. Give the pairs distinct binary words of length $p$ up to complementation. There is room because $2^{p-1}\ge q+1$ for $q\ge3$ and also for $q=2$ with $p\ge3$. At $q=p=2$ use instead the square of a determinant on three columns twice, symmetrized on all six columns. It has the stated property by nonnegativity and evaluation on a duplicated basis.

For the word construction give the two columns of each pair the assigned word and its complement. For each bit take a determinant on the columns with bit zero and a determinant on those with bit one, always ordered by pair index. Multiply all $2p$ determinants and symmetrize. In evaluating at $F_p$, two columns given the same basis covector have to carry complementary words for the term to survive. Thus every surviving term assigns a permutation basis doubled on the original pairs. Every determinant has the same sign in a given term, and the product is positive. This is a version of the [complementary subset construction](../unequal-rows/Ground.md).

Write $D=D_q$ and $\Psi(G)=dD_G$ for its differential, viewed as a form in $\operatorname{Sym}^q H$. For $G\cdot V$ given by $f\mapsto G(Vf)$ we have
$$
            \Psi(G\cdot V)=\det(V)^{2q} V^{-1}\Psi(G),\qquad
            \Psi(F_q)=a_0\sum_{j=1}^d u_j^q,\quad a_0>0 .                        \tag{3}
$$
Indeed differentiate the character to get the first assertion. Diagonal $q$th roots of unity and permutations preserve $F_q$ and have trivial $\det^{2q}$, forcing the second form. Euler's identity gives its positive coefficient. Filling $qR$ positions by the symmetric polarization of $\Psi(G)^R$ contributes $(2d-1)R$ ground factors and character $\det^{2qR}$. We normalize polarization to send a pure power to the tensor of the corresponding powers.

## 3. Obtaining four copies

Make three disjoint selections as follows, using fresh slots each time. Choose $qd+q-1=d^2-2$ ordinary slots. From their degrees $p_i$ select a sublist of at least $qd$ with sum $qR_1$ divisible by $q$. Indeed while at least $q$ degrees remain, the prefix sums of the first $q$ including the empty prefix give a nonempty consecutive subsum divisible by $q$. Remove that group and use the union of all removed groups. Fewer than $q$ entries remain.

On this sublist use $(2d-1)R_1$ ground slots. One tensor is the polarization of $\Psi^{R_1}$. For the other choose $qd$ distinct slots of the sublist, form $q$ disjoint groups of $d$, and use the square of the determinant on each group. Polarize $\Psi^{R_1-2d}$ into the remaining positions and multiply by $D^{2d-1}$. The index is nonnegative since every degree is at least two. The two choices have the same ground count and the same character $\det^{2qR_1}$. Average each over all equal types in the sublist.

Multiply over the three selections, symmetrizing within each equal type. For $j=0,1,2,3$ take the second choice on the first $j$ selections and the first choice on the others. These four products are independent even if all slots have the same type. Here are the details.

Put $G=F_q$ and take $d$ linearly independent strictly positive real covectors $v_1,\ldots,v_d$. Evaluate every slot of degree $p$ in all three selections at the functional
$$
               f\longmapsto f(v_1)+x\sum_{i=2}^d f(v_i).
$$
The evaluation is unchanged by the symmetrizations. In the expansion the polarizations in (3) are strictly positive for every covector assignment. All determinant squares are nonnegative. The first choice has positive constant term. For the second choice each of its $q$ determinant squares must see all $d$ covectors. They use disjoint slots, and the unused slots can take $v_1$. Hence the lowest power of $x$ is exactly $q(d-1)$, with positive coefficient. The four products therefore have distinct lowest powers $jq(d-1)$. The total ground count $N_1$ used on these selections satisfies $N_1\le24d^2U$ since each selection uses at most $2qd$ slots with $p_i\le2U$.

## 4. Filling the remaining degrees

In each remaining ordinary type take out groups of $2d$ slots as far as possible, using $D_{p_i}$ on each group. Use no ground slots in doing this. Retain up to two of those full groups in the residual list, retaining both when at least two were available. At this point let $S$ be the total degree of the residual ordinary slots and the auxiliary slot together, and put $N_0=N-N_1$. From (1) and the even characters already used,
$$
                             S+qN_0\equiv0\pmod{2d}.                            \tag{4}
$$

The number of distinct types is at most $4M^{2/3}\le U/2$. Indeed for $t\le M^{1/3}$ count the $t+1$ choices of $s$ and for larger $t$ count the available mass. Thus there are at most $dU+4d\le2dU$ residual ordinary slots. First give each of them the even count $2\lfloor p_i/2\rfloor$, of total $E$. We have $E\ge2dq$. Two retained groups suffice since $4d(q-1)\ge2dq$. If there were fewer groups, all unselected slots remain, numbering at least $4d^2-3(d^2-2)=d^2+6\ge3d$. Each contributes at least $2\lfloor q/2\rfloor\ge2q/3$ in that case.

Reduce the even counts by a total less than $2dq$, in steps of two, so their new sum $Q$ satisfies
$$
                          Q\equiv S+qN_0\pmod{2dq}.                             \tag{5}
$$
This is possible by (4) and $E\ge2dq$, taking the largest such number at most $E$. In particular $2d$ divides $Q$.

Add
$$
                       B=2dq\left\lceil\frac{2U}{q^2}\right\rceil
$$
temporary slots of degree $q$, called tags, each assigned even count $q'=2\lfloor q/2\rfloor$. A tag will ultimately be paired with $G$. Group them in $d$ successive runs of $B/d$ tags. Use
$$
                     J=(Q+Bq')/(2d)
$$
determinant squares, where $J\ge U$ since $2q'\ge q$. Place each residual ordinary slot and then each tag consecutively half its assigned count times into a cycling list of the $J$ determinants. Every determinant receives $d$ slots. No ordinary slot repeats in a determinant, since its assigned half-count is at most $U$. Each whole tag run contributes at most $J$ entries, so no determinant uses two tags from the same run.

The remaining positions, including the auxiliary ones, have number $qR$ with
$$
                         R=(S-Q+B(q-q'))/q .
$$
This is an integer by (5). Polarize $\Psi^R$ over them and pair every tag with $G$. Average over the equal ordinary types of the residual list. The result is nonzero. Indeed take $G=F_q$ and strictly positive generic ordinary and auxiliary covectors. In the expansion of the tag evaluations, all terms are nonnegative by (3). Give every tag in run $j$ the covector $u_j^*$. Every determinant is then nonzero by construction and genericity. At odd $q$ exactly $B/d$ remaining positions of each coordinate are forced, a multiple of $q$. Choose $B/(dq)$ copies of $u_j^q$ for each $j$ in (3). This is possible since $R\ge B/q$ in this case. The remaining positions are unrestricted and give a positive polarization. At even $q$ the tags have no unfilled positions. This proves nonvanishing in both cases.

The residual ground count is
$$
                        N_2=B+(2d-1)R \equiv N_0\pmod{2d}
$$
by (5) and $2dq\mid B$. We record generous size bounds. Since $d\le U$, $d/q\le3/2$ and $q\ge2$,
$$
  B\le 4dU/q+2dq\le 4dU,\qquad
  S-Q\le 2dU+e+2dq\le5dU,\qquad
  R\le9dU/q\le14U .
$$
Thus $N_2\le32dU$ and $N_1+N_2\le64d^2U$. Fill the remaining ground count $N_0-N_2$ by powers of $D$. All factors transform by determinant characters, whose final exponent is $c$ by total degree. Multiplying the four independent choices in Section 3 by this same nonzero product proves the lemma. $\square$

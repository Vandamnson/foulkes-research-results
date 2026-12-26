# Normalization with two matrices of singles

Companion to [the proof](Proof.md). Work at fixed $f=d-e$, $s=d-1$ and use (6) there. The two matrices on $Z,U$ are denoted by $u_i$ ($1\le i\le k$) and $v_j$ ($1\le j\le h$), respectively. They are forms of degrees $s,s+2$ at a point. Omit all operations involving $U$ when $h=0$.

## 1. Free coordinates on a chart

Set all pure empty variables to zero. This is a stable ideal for the equations, and all singles are now killed by $A,B,C$. At the end insert their full exterior product of size $A_f$, taking any representative from the quotient. This takes solutions to solutions by annihilating the error ideal.

Choose $u^0$ at a full-rank frame for [Plücker interpolation](../odd-bottom/Interpolation.md#1-fixed-dimension) for $e=0$, or [the degree equal to dimension version](../linear-sites/Proof.md#5-averaging-with-prescribed-values) for $e=1$. Indeed $s=f-1$ with $f\ge5$, or $s=f$ with $f\ge4$, and $k\le P_{t_0}\le P_{f-1}$ in the corresponding notation here. Require also injectivity of
$$
          (x_i)_{i=1}^k\longmapsto
                       (\partial_{x_i}u_j-\partial_{x_j}u_i)_{i<j},
                              \qquad x_i\in F.                      \tag{F1}
$$
This is a nonempty open condition invariant under core and row changes, so it can be imposed in the perturbation argument of the cited constructions. To see nonemptiness take a Fermat first form and the second form $\sum_i X_i^{s-2}X_{i+1}^2$ with cyclic indices on $f$ variables. The derivatives of the first span the pure powers of degree $s-1$. Those of the second are independent and supported on mixed monomials since $s\ge4$ and distinct edges of the cycle have different unordered supports. The equation for the first pair forces both directions zero and the remaining equations with the first row force all others zero. This example also gives the joint directional rank used below. Take any full-rank frame $v^0$ on the other matrix.

Normalize the two initial row matrices separately by inverse pivot minors. Subtract these normalized rows with the corresponding pivot coefficients from the later singles on $W,V$ respectively. Make the same letter changes on all other sites. The $W$ pivot coefficients are odd and replace an even letter by an odd coefficient times an odd letter. This is an even substitution with the sign rule of (6). It normalizes the additions $D_W$ just as the ordinary row subtractions normalize $D_V$. In detail an odd addition from $Z$ to a later $W$ letter translates its pivot entries by that same odd combination of the first rows, which is subtracted back. Use an independent exterior parameter to read the corresponding kernel equation. These changes lose $k$ pivot coordinates per $W$ letter and $h$ per $V$ letter. The coefficients are functions of singles, killed by $A,B,C$ in the quotient. The equations therefore transform as an invertible system under these row changes.

On this chart solve the remaining equations by setting pivot coordinates to zero. Write a pair or triple by its letter spaces, distinguishing $Z$ from the other deficit letters $W$. Use all available core coordinates for the following rank choices, keeping the same pivots on copies of the later alphabets.

1. The odd replacements $A_Z$ translate $ZZ$ pairs by (F1), with the singles fixed. Choose $kf$ pivots. The even $A_W$ translate $ZW$ pairs with rank $f$ per $W$ letter by the injective joint derivative of the $u_i$. Subtract the already determined $A_Z$ terms on these mixed pairs.
2. The odd $B_Y$ translate $YZ$ pairs with rank $f$ per $Y$ letter. On a covector $l$ the map uses the products $(l u_i)_i$, up to common nonzero constants. The known replacement terms are included before setting these pivots to zero. These pairs and the preceding pairs are insensitive to $C$ modulo the pure empties.
3. The even central $C_{Z,Y}$ translate $YZZ$ triples with rank $k$ per $Y$ letter. On scalar directions the map is $(a_i)\mapsto(a_i u_j-a_j u_i)_{i<j}$. Independence of the first rows and $k\ge2$ suffice. Finally the odd $C_{W,Y}$ translate $YZW$ triples with rank one per $Y,W$ pair, since a fixed $u_i$ is nonzero. Use the current values including the previous substitutions at each step.

As in [the ordered normalization argument](../linear-sites/Slice.md#3-solving-the-equations), exponentiate the odd derivations with independent odd parameters and the even ones with ordinary parameters. The actions terminate on polynomials by lowering letter counts. The only additional terms on commuting the $A,B$ families are central $C$ terms. Thus each orbit has a unique normalized point on the chosen open set since the pivot systems in the displayed order determine the parameters uniquely. This applies with arbitrary supercommuting coefficients, since all inverse matrices use ordinary even minors in the first singles. Pullbacks of the free coordinates on the normalized locus solve every equation by uniqueness and have the original later alphabet actions. Evaluation on the chart with all selected coordinates already zero is the identity on the free coordinates.

Each inverse is one of finitely many minors in the two initial matrices. Parameters from the first two steps have defect one and those from the last step defect two. The row operations have defect zero. The cost of clearing denominators is linear in the total input cost in sites and letters plus one. Indeed parameters are obtained in a fixed number of systems on sites of degrees at most three, with repeated inverse matrices on later copies. A change of rows uses bounded denominator degree per letter. The subsequent actions lower letter counts each time. Thus each term has the stated bound, independently of the later dimensions. Clear the minors of the normalized frames first and then common powers of the two original pivot determinants, as in [the degree estimate](../linear-sites/Slice.md#4-cost-and-homogeneity). The former factors are row invariant and the latter give characters $\det_Z^{l_Z},\det_U^{l_U}$. All clearing factors have defect zero and are nonzero at the chosen normalized frames.

## 2. Embedding the residual space

In (6) write $G_t=\dim\operatorname{Sym}^{t+e-2}\mathbb C^t$. The following inequalities leave the old copies and one further unused $ZZ$ pair in the free chart. Use $\nabla X=X_f-X_{t_0}$.
$$
 \begin{gathered}
       \nabla P\ge k,\qquad \nabla Q\ge h,\qquad
       \binom k2\nabla G\ge kf+1,\qquad k\nabla G\ge f,\\
        k\nabla A\ge f,\qquad
        \binom k2\nabla P\ge k,\qquad k\nabla P\ge1 .
 \end{gathered}
$$
These are respectively for $W,V$ singles, $ZZ,ZW,YZ$ pairs and $YZZ,YZW$ triples. In fact $P_f,Q_f,A_f$ are at least three times the corresponding dimensions one step earlier by binomial ratios. For $e=0$ we have $G_f=\binom{2f-3}{f-1}$ at $f\ge5$ and for $e=1$ we have $G_f=\binom{2f-2}{f-1}$ at $f\ge4$. In each case $\nabla G\ge f+1$ by the first values and ratios, and $k\ge3$. On all other types one can multiply each old core monomial inside the site by a fixed core monomial of degree $g$. Make identical choices on the later indices. This embeds the desired free residual space, preserving its types on $V,W$.

At fixed dimension $p_2=0$. Add defect $A_f-g-p_0\ge0$ in the chart. For the even part use the required power of one pure $ZZZ$ triple, possible because $k\ge3$, $d-3\ge0$ and the triple is commuting. No pivots were taken at this type. This power acts injectively even if that coordinate occurs in old inputs. For the odd remainder use the single extra $ZZ$ pair. Pull back, clear and insert the full empty product. The resulting defect is
$$
               (I+D-a+p_0)+(A_f-g-p_0)-A_f=I+D-b .
$$
Adjoin a nonzero auxiliary vector of type $\xi$ as in (9) of the main proof. We get $N$ solutions in characters $\det_Z^{l_Z},\det_U^{l_U}$ with both exponents $o(a)$, of core degree $o(a)$, independent when both frames are evaluated at their chosen points, by the identity on the normalized locus. Thus they are independent over the fraction field of $R\otimes P$ by a nonzero coefficient minor. Multiplication by either matrix ring preserves the equations on these solutions since their representatives contain the full empty product.

## 3. Completing the labels

When $h>0$ use the same [rectangular removal on the second matrix](../odd-interval/Boundary.md#many-polynomials-on-the-second-matrix) with label $\nu-(l_U^h)$ on forms of degree $s+2$. Indeed $e=0$ here, $h\le Q_{t_0}<Q_f$ and [balanced planes](../odd-bottom/Planes.md#2-balanced-planes-in-symmetric-powers) supply invariant rectangles at all the required heights. In detail, reserve width $\lfloor\epsilon a\rfloor$ in the last part for a sufficiently small fixed $\epsilon>0$, and remove the largest multiples of a common invariant width in each remaining difference. Use the indicated invariant powers and a full basis on the remaining highest weight $\mu$. The parts of $\mu$ are between $\lfloor\epsilon a\rfloor$ and $\epsilon a+O_{d,r}(1)$. By Cauchy and Weyl dimension this gives at least $c_\epsilon a^{h(Q_f-h)}$ independent multipliers. Their core spread is at most $(s+2)|\mu|$ since the other factors are core invariants. After multiplication we have the exact $U$ label and independent vectors over the field of $R$, by independence over the joint field before multiplication. At $h=0$ take just the identity. All vectors now have core spread $O_{d,r}(\epsilon a)+o(a)$, with constant independent of $\epsilon$.

Complete the label $\chi$ on $Z$ by [the fixed interpolation argument](../odd-triples/Proof.md#completing-the-labels). For $s=f-1$ use (I1) and (I2) of [the fixed lemma](../odd-bottom/Interpolation.md#1-fixed-dimension). At $s=f$ the same statements follow from [prescribed evaluation](../linear-sites/Proof.md#5-averaging-with-prescribed-values) and [the count of independent copies](../linear-sites/Proof.md#6-counting-the-independent-copies). In the latter case the core center acts trivially on the entire Plücker cone and the required core degree is divisible by $f$ by (10) of the main proof.

More explicitly fill the bounded remainders of all proper-height differences with minors nonzero at $u^0$. Reserve the largest multiple of $f$ at most $\chi_k/2$ in the last part for the independent invariant rectangles. Interpolate in the remaining width after subtracting $l_Z$. All proper-height invariant widths may be taken divisible by $f$, so (10) gives the required central congruence. Removing smallest parts by determinant twists reduces the core degrees to $O_{d,r}(\epsilon a)+o(a)$. Thus the cost fits for sufficiently small $\epsilon$. Independence at $u^0$ after inserting the second-matrix factors follows already from the joint test. At the first frame the original vectors are independent over the second field since they are independent at the pair of frames. The interpolation preserves these values, giving field independence in $R$. Fill the invariant widths and restore the paired bottom as in the main proof. Both pairs of initial and later highest labels combine by the additions, and (10) forces count $b$.

This yields
$$
                T\ge c N a^{k(P_f-k)-(f^2-1)+h(Q_f-h)} .
$$
The gain over (7) is positive. The second matrix contributes $h(Q_f-h-Q_{t_0}+1)\ge0$ by $Q_f\ge3Q_{t_0}$. For the first use
$$
       k(P_f-k-P_{t_0}+1)> f^2+2+\binom{t_0}2 .
$$
Indeed $k\le P_{t_0}\le P_f/3$ and $k\ge3$, so the left side is at least $P_f+3$. At $e=0$ start with $P_5=70$ and at $e=1$ with $P_4=35$, with at least threefold growth. This excludes fixed-dimensional failures. $\square$

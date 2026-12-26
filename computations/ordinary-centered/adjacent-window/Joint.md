# Two deficit letters with simultaneous translations

This is the tight pair in [the odd comparison](Odd.md#1-positive-row-sectors). Keep $f=t+1\ge3$. Move to the odd width $p'=b+2=a+3$ with total excess $I$ and total deficit $D$ on the counted rows. Equality gives $I+D=a+o(a)$. There are two positive limiting deficit columns of lengths $1-\tau_2,1-\tau_1$ after normalization. The $h=k-2$ positive limiting excess columns have lengths $\tau_3,\ldots,\tau_k$. Here **$h\ge1$** since $\lim J/a>1$.

## 1. The two matrices

Use the model of [the two deficit columns](../fixed-window/Two.md#1-moving-to-the-two-matrices), now with source and target shifts $n=2,3$. The initial deficit space $Z$ has dimension two and the initial excess space $U$ has dimension $h$. Retain the notation $\gamma',\nu'$ for their column labels. The later deficit and excess spaces $W,V$ have total degrees $L,H=o(a)$, with ordinary later deficit letters and transposed excess letters. We have
$$
              2a+I-D+\Delta=tp',\qquad 3b+I-D+\Delta=fp' .
$$
The core label $\mu'_v$ is the reverse complement of the bottom at $p'$. The dimensions per letter choice on $ZZ,Z$, empties and $U$ are
$$
 \begin{array}{c|rrrr}
          &G&P&A&Q\\ \hline
    t&1&t&\binom{t+1}2&\binom{t+2}3\\
    f&f&\binom{f+1}2&\binom{f+2}3&\binom{f+3}4
 \end{array}
$$
Use $\nabla X=X_f-X_t$ locally. In particular $\nabla P\ge4$ and $\nabla A\ge7$.

As in the cited two-column model the commuting singles give two matrices, with $2\le P_t$ and $1\le h\le Q_t$ by containment. Their joint limiting moment has positive definite row densities, with a positive definite total core moment. The [linear-form lemma](Linear.md#1-statement) applies to the old degrees one and three because the second matrix has positive mass. Hence the required target moment is regular.

Record the bounded pure empty count $p_0$ and leave the pairs in the free residual. With $N$ the maximum free residual dimension at the same data as in [the previous count](../fixed-window/Two.md#2-keeping-the-pure-deficit-pairs-separate), omitting the separate record of pairs, we get
$$
                    S\le C N a^{2P_t+hQ_t} .
$$
The residual defect (letter count minus site count) is $I+D-a+p_0$. Its total cost is $o(a)$ by the single-site count.

## 2. Solving two translations together

Use [the two transpositions and the operators](../odd-dual/Proof.md#3-two-transpositions) with the new shifts. Work modulo the pure empty entries, restoring their full exterior product at the end. The two initial matrices, at a point, consist of quadrics $u_1,u_2$ on $Z$ and quartics $v_1,\ldots,v_h$ on $U$. Make both pivot frames the identity and clear the later single positions by the additions, as in [the fixed chart](../odd-dual/Fixed.md#1-free-coordinates-on-a-chart).

There are only $f$ target coordinates on the pair $ZZ$, too few for its $2f$ replacement parameters. We instead use the **mixed** $UZ$ pairs. On those pairs solve for $A_Z$ and $B_U$ simultaneously. The linear translation on the unnormalized frames is, up to row signs and nonzero column normalizations,
$$
   (d_1,d_2;\ell_1,\ldots,\ell_h)
                 \longmapsto
             \big(\partial_{d_i} v_j+\ell_j u_i\big)_{i=1,2;\ 1\le j\le h}.     \tag{J}
$$
Here $d_i$ are core directions and $\ell_j$ linear forms. This follows immediately by replacing the deficit letter with a core letter or contracting the excess letter with a core derivative. All second changes on the pair produce only empties, so the translations are linear in the odd parameters in this quotient. The central $C_{Z,U}$ changes on these coordinates likewise vanish.

For full rank take $v_1=\sum x_i^4$ and $u_1=x_1x_2$, $u_2=x_1x_3$. In the first quartic column the pure cubes are disjoint from the products of either mixed quadratic with a linear form. The two directions vanish, followed by every $\ell_j$. Extend the quartics to an independent family. We can simultaneously require injective joint derivative on the two quadrics, since this too is a nonempty open condition and the frame space is irreducible. For instance perturb the first quadratic by a multiple of a sum of squares. The conditions persist as rank conditions in normalized frames since both row changes act invertibly on the systems.

Set the chosen $f(h+2)$ mixed positions to zero and then solve the remaining families.

* Use $ZW$ pairs for $A_W$ by the joint derivative of the quadrics. Include the already solved $A_Z$ terms.
* Use $ZV$ pairs for $B_V$ by multiplication against the two quadrics, including the replacement terms.
* Use $YZZ$ triples for $C_{Z,Y}$ with $Y=U\oplus V$, by independence of the two quadrics, and $YZW$ triples for $C_{W,Y}$ by a nonzero entry of a quadratic.

The latter systems are the ordered pivots of [the fixed chart](../odd-dual/Fixed.md#1-free-coordinates-on-a-chart). None changes the chosen $UZ$ pivots. The only new commutators on reordering are central contractions included in the last step. In particular solving (J) does not require the two odd families to anticommute on all coordinates. The simultaneous solve is only on the pairs modulo empties. On the other entries apply the substitutions in a fixed order with the resulting parameters and then use the actual values for the subsequent pivots. This gives the unique normalized free chart and polynomial pullbacks after common clearing as in that proof.

## 3. Counts and conclusion

For (J) there is room with at least one mixed pair to spare since
$$
             2h\nabla A\ge f(h+2)+1,\qquad
             \nabla A=f(f^2+5)/6 .
$$
For the other systems the needed inequalities are
$$
          \nabla P\ge3,\quad \nabla Q\ge h,\quad
          2\nabla G\ge f,\quad 2\nabla A\ge f,\quad 2\nabla P\ge1 .
$$
These follow by substitution, including $f=3$. In order these cover single positions, $ZW,ZV$ and the central pivots, leaving one $UZZ$ triple. Pure $ZZ$ pairs are untouched. Use the remaining copies and the usual multiplication by a fixed extra core letter at untouched types. This embeds the free residual, with the same later actions.

Add defect $A_f-1-p_0\ge0$ by powers of the extra commuting $UZZ$ triple and one spare exterior $UZ$ pair for the odd remainder. These are on the normalized frames, so they need no prescribed individual row indices after clearing. Pull back and clear the frame denominators as in the cited construction and insert the full empty list. This gives defect $I+D-b$. The costs are $o(a)$ since all systems have fixed size with the same minors on later copies. The evaluations recover the embedded residual with the unused factors, giving $N$ independent vectors over the two matrix fields jointly.

Use [the two-matrix module and interpolation](../fixed-window/Two.md#3-completing-the-exact-labels). At initial $Z,U$ degrees $x,y$ the site count is $n'=b+x+y+L+H-I-D$. The core degree $e=3n'+y+H-x-L$ therefore satisfies
$$
              |\mu'_f|-e=2(|\gamma'|-x)+4(|\nu'|-y) .
$$
This gives the correct central character for $(z,z^{-2},z^{-4})$ and forces exactly $b$ sites on completion. Bounded zero-sum decomposition for the scalar weights uses the same partial sum argument as there.

The full-rank quartic frame excludes nonscalar core symmetries generically by the [fixed-plane bound](../all-pairs/Orbit.md#1-a-choice-of-point), since $h<Q_f$. Indeed $B_4>f^2-f$ for $f\ge4$ by [the two-letter estimate](../fixed-window/Quadratic.md#4-finite-symmetries). At $f=3$ it is six, sufficient unless all three eigenvalues are distinct. Then two have ratio of order at least three and the degree-two string in those variables times the square of the third misses at least two entries instead of one. This gives strictness.

Multiplication and interpolation give
$$
                    T\ge c N a^{2P_f+hQ_f-2-f^2-4-h^2}.
$$
The gain follows from $2\nabla P=f^2-f+2$ and $h(\nabla Q-h)> f+4$ since $1\le h\le Q_t$, $\nabla Q\ge2Q_t$ and $\nabla Q-1>f+4$ for $f\ge3$. This concludes the comparison on the tight pair. $\square$

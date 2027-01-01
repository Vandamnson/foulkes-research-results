# Moving flags for the obstruction at odd width

Use [the main argument](Proof.md) for the definitions of $U_s(\rho)$, $F_{s,c}(\rho)$, and the centered restriction $\pi$. Let $H\ge2$, let $q\ge3$ be odd and let $g\ge1$. Set
$$
 a=H+q,\qquad b=a+g,\qquad w=b-H=q+g,\qquad
              \rho=(q+p,q^{H-1}) .
$$
The obstruction $F_{a,b}(\rho)\not\subseteq\pi(F_{b,a}(\rho))$ holds at both of the following parameters.
$$
\begin{array}{c|c|c}
 &p&m=p-2H-1\\ \hline
 \text{Full Vandermonde}&\binom{H+1}{2}+2&\binom{H-1}{2}\\
 \text{Short Vandermonde}&\binom H2+4&\binom{H-2}{2}
\end{array}
$$
For $H=2$ the parameters coincide and the first construction suffices. The padding is valid, since at the larger $p$,
$$
     ab-|\rho|-\rho_1=q(q-1)+H(q+g-1)+qg-4>0.
$$
These are failures of the restriction strategy only. In particular they imply no failure of the ordinary inequality.

## 1. The common evaluation

Choose distinct nonzero constants $c_i$ for $3\le i\le H$ and let
$$
 z_1=1,\qquad z_i=c_i t\ (i\ge3),\qquad z_2=-1-\sum_{i\ge3}z_i.
$$
For $v_i=e_i-\mathbf1/b$ evaluate on the rows
$$
                 x=\sum_{i=1}^H z_i v_i,\quad v_2,\ldots,v_H
$$
and take the coefficient of $t^m$. Because $\sum z_i=0$, the row $x$ is zero off the $H$ marked labels. Every height-$H$ minor uses at most one outside label. Thus the evaluation, even before taking the coefficient, vanishes on $\ker\pi$ by the centered support lemma in [the main argument](Proof.md). It vanishes on $F_{b,a}(\rho)$ after taking the coefficient. Indeed by translation we may replace the $v_i$ by $e_i$, and in a nonzero monomial at order $m$ the first two rows use sites $1,2$ at least $2q+p-m=2a+1$ times. This is incompatible with the cap.

For the source polynomial we sum over assignments of ordered positions to distinct labels, and take the same lift by $-g$ extra zero sites as in [the main argument](Proof.md). For the $H$-dimensional determinants the above rows are a matrix of determinant one times the rows $(v_1,\ldots,v_H)$. Consequently for computing those determinants we may take the marked sites to be $e_i+u$, the ordinary outside class to be $u$ with multiplicity $w$, and the added zero class to be $0$ with multiplicity $-g$, where $u=-\mathbf1_H/b$. For the scalar factors the values are $z_i,0,0$ respectively. Every calculation with these multiplicities is an identity by polynomial continuation from nonnegative numbers of extra zero sites.

For an ordered list $A$ of $H$ sites and one more site $E$, let $D_{AE}$ be the determinant with columns $A_i-E$, and use
$$
              \Delta(y)=\prod_{i<j}(y_i-y_j).
$$
Both determinants and Vandermonde factors are alternating on their ordered lists. Each affine determinant has degree at most one per position.

Below $T$ denotes a site position and $e_j$ applied to a list of scalars denotes the elementary symmetric polynomial of degree $j$.

## 2. Full Vandermonde

Use ordered positions $L=(A,E)$ of length $H+1$, with one further position $T$. Take the sum described above of
$$
             D_{AE}^q\,\Delta(x_L)\,
                        e_2((x_i-x_T)_{i\in L}).
$$
It is highest of type $\rho$ and translation invariant. Degrees at positions of $L$ are at most $q+H+1$, and at $T$ at most two. The sum thus belongs to the actual source.

The Vandermonde forces $L$ to contain every marked site along with one outside site, since all outside scalar values vanish. Permuting $L$ preserves the product, as $q$ is odd. The outside site gives determinant $1$ with multiplicity $w$, or $w/b$ with multiplicity $-g$. The remaining zero-valued position $T$ has $a-H-1=q-1$ choices with multiplicities. Therefore the lifted sum evaluates to
$$
     (H+1)!(q-1)\left[w-g(w/b)^q\right]
                       \Delta(z_1,\ldots,z_H,0)\,e_2(z).
$$
The Vandermonde has order precisely $\binom{H-1}{2}$ from the $H-2$ small entries and the appended zero. The elementary factor has constant term $-1$. The bracket is positive since $w>g$. This proves the first claim, including $H=2$.

## 3. Short Vandermonde

Now take $H\ge3$, an ordered list $A$ of $H$ labels and two further positions $E,T$. Take the sum of
$$
        D_{AE}^{q-1} D_{AT}\,\Delta(x_A)\,
                      e_2((x_i-x_T)_{i\in A})^2 .
$$
Its type is $\rho$ with $p=\binom H2+4$. At each $A$ position the degree is at most $q+(H-1)+2=a+1$. At $E$ it is at most $q-1$ and at $T$ at most five, allowed since $b\ge7$. This again gives an actual source polynomial.

The Vandermonde has order at least $m=\binom{H-2}{2}$. Unless $A$ contains both the first and second marked labels it has order at least $\binom{H-1}{2}>m$, or vanishes identically. When both are present the elementary square has constant term one. Thus for the coefficient of $t^m$ we can drop this square throughout.

Summing the remaining expression over the positions $T$ at fixed $A,E$ replaces $D_{AT}$ by
$$
                             aD_{A0}-D_{AE}.
$$
Here $D_{A0}$ means the ordinary determinant of the vectors in $A$. Indeed $D_{AT}$ is affine in the last vector, the sum of all $a$ vectors with multiplicities is zero, and positions in $A$ contribute zero. The part $-\Delta(x_A)D_{AE}^q$ sums to zero over $A,E$. For a fixed unordered set it alternates the polynomial $\Delta(x_A)$ in $H+1$ scalar inputs, and every such alternating polynomial of degree below $\binom{H+1}{2}$ is zero.

It remains to evaluate
$$
                  a\sum_{A,E}\Delta(x_A) D_{A0}D_{AE}^{q-1}.
$$
A tuple containing the added zero vector in $A$ contributes zero, and two ordinary outside sites in $A$ also give zero. Permuting $A$ preserves the expression. When $A$ is precisely the $H$ marked sites in their given order, its ordinary determinant is $w/b$. The sum over $E$ of $D_{AE}^{q-1}$ gives $w-g(w/b)^{q-1}$.

Otherwise put the outside site $u$ at the position of the missing label $i$ in $A$. This has multiplicity $w$. Its ordinary determinant is $-1/b$ by column subtraction. The sum over $E$ gives $1-g/b^{q-1}$, from the missing marked site and the added zero class. Here the Vandermonde is $\Delta(z^{(i)})$, where $z^{(i)}$ replaces the $i$th entry of $z$ by zero. One has
$$
                   \sum_{i=1}^H\Delta(z^{(i)})=\Delta(z).
$$
Indeed the ratio of each summand to the right side is the $i$th Lagrange interpolation coefficient at zero for the nodes $z_j$. Apply interpolation to the constant polynomial one. The identity holds polynomially for all $z$.

Combining both cases, the required coefficient is
$$
         H!\, a\frac wb\left[
                 w-1-g\frac{w^{q-1}-1}{b^{q-1}}\right]
                                    [t^m]\Delta(z).
$$
The bracket exceeds $w-1-g=q-1$ and $\Delta(z)$ has order precisely $m$. This proves the second claim.

## 4. Scope of the smaller parameter

On any flag in the span of the same $H$ marked directions, after division by the $q$th power of the determinant of the row change, the evaluation on invariant highest polynomials is alternating in $z_1,\ldots,z_H$. This follows by the permutation sign of the $q$ determinant factors. It is divisible on $\sum z_i=0$ by $\Delta(z)$, either by the linear factors or by extending equivariantly using subtraction of the mean. Consequently at a flag moving away from $(1,-1,0,\ldots,0)$ the order is always at least $\binom{H-2}{2}$. To obtain the two-site contradiction by the inequality $2q+p-m>2a$ requires $p\ge2H+1+\binom{H-2}{2}$. The second construction attains exactly this lower limit **for this flag test**.

The [reproduction check](moving.py) computes the leading coefficient by ordered assignments of distinct labels with polynomially continued multiplicities and exact determinants.

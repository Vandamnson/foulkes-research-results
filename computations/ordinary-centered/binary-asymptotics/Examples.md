# A strict family and a boundary of strictness

These examples concern the theorem in [Connected.md](Connected.md). They distinguish strictness from the ordinary non-strict conjecture.

## Equal top rows with a positive source

Let $a,b,k,q$ all be even, $2<k\le a<b\le a^2$, $2\le q\le b$. Set
\[
              A=B=\frac{ab-q(k-2)}2,\qquad
              \lambda=(A,B,q^{k-2}).
\]
Then the source coefficient is at least one for every such choice. As $a\to\infty$ with $q(k-2)=o(a)$, the target coefficient is strictly larger eventually by [Connected.md](Connected.md), since $B\ge (a^2-o(a))/2$.

For the lower bound, realize the source on $a$ vector columns, of degree $b$ in each column, invariant under permuting the columns. Take a determinant on the first $k$ rows of $k$ selected columns. Pair the remaining columns and take the two-row determinant on each pair. Raise all these determinants to the $q$th power. In addition, pair all $a$ columns, and take each two-row determinant in this second pairing to power $b-q$. Multiply and sum over all permutations of the columns. Each term is highest weight for the row action, with all columns of degree $b$. The first $k$-row determinant contributes $q$ to each of the first $k$ weights, and the pair factors contribute $q(a-k)/2+(b-q)a/2$ to each of the first two. This gives the required shape. The sum is nonzero since every exponent is even and one can evaluate on real columns on which all the indicated minors are nonzero, for instance columns on the moment curve at distinct real parameters.

An example with a fixed gap and both height and third part tending to infinity is
\[
      a=2n^3,\qquad b=2n^3+2,\qquad k=q=2n .
\]
The tail has $4n(n-1)$ boxes. This example uses the stronger range involving $B$ and lies outside the fourth-root and uniform square-root bounds for large $n$.

## A limit on a possible strict theorem

For $3\le a<b$ and the hook tail $\nu=(2,1^{k-1})$, $1\le k\le a-2$, the ordinary difference at $(A,B,\nu)$ is zero when
\[
                           B<a+\binom{k}{2}.                      \tag{1}
\]
Here and below only dominant shapes are considered. We include the calculation so this observation can be checked independently.

Use centered binary weights $z,z^{-1}$, with $[j]=(z^j-z^{-j})/(z-z^{-1})$ and factorials of these brackets. Use two transverse letters $x,y$ after the involution on the transverse alphabet as in [Growing-tails.md](Growing-tails.md), Section 3. For outer power $l$ and inner power $c$, the coefficient at $x^i y^0$ before the cross factors is
\[
           C_i(l,c)=\frac{[l+c-i]!}{[l-i]![c-i]![i]!}
\]
by the one-letter calculation. The coefficient at $x^i y$ is $[c]C_i(l-1,c)+[c-1]C_{i-1}(l-1,c)$. Indeed, in the outer generating series the factors introducing the second letter to first order are the exterior alphabet $y U_{c-1}$ and the symmetric alphabet $xy U_{c-2}$, where $U_j$ has weights $z^j,z^{j-2},\ldots,z^{-j}$.

Subtracting the swapped orientation kills the $y^0$ series. Thus the transposed Schur label $(k,1)$ requires just the $x^k y$ coefficient of the difference divided by $1+[2]x+x^2$, since the other term of the two-letter Schur extraction has $y$ degree zero. The denominator is the involuted cross factor. Put $N=a+b$, $d=b-a$,
\[
       T_i=\frac{[d][N-i-1]!}
            {[a][b][a-i-1]![b-i-1]![i-1]!}\quad(i\ge1),\qquad T_0=T_{-1}=0 .
\]
For $1\le i\le k$ the difference of the raw $x^i y$ coefficients equals
\[
  \frac{[d][a-1][b-1][N-i-1]!}{[a-i+1]![b-i+1]![i-1]!}
                      =T_i+[2]T_{i-1}+T_{i-2}.
\]
The first equality to the raw difference follows by inserting $C_i$ and using
$[a][b-i]-[b][a-i]=[d][i]$ and $[a-1][b-i+1]-[b-1][a-i+1]=[d][i-2]$.
For the last equality clear the factorials, put $h=i-1$ and expand
\[
\begin{split}
 [a][a-1][b][b-1]={}&
 [a-h][a-h-1][b-h][b-h-1]\\
 &+[2][h][N-h-1][a-h][b-h]+[h][h-1][N-h][N-h-1].
\end{split}
\]
This bracket identity follows by expanding the monomials. The desired binary coefficient after division is therefore $T_k$. Its highest exponent is $ab-2a-k^2-1$, by counting the degrees of the factorials. Since $A+B=ab-k-1$, no weight $A-B$ or $A-B+2$ occurs below the bound (1).

Take $b=a+1$, $B=\lfloor3a/2\rfloor+1$, and $k=\lceil(1+\delta)\sqrt a\rceil$ for any fixed $\delta>0$. The corresponding first row $A=ab-B-k-1$ gives a partition for large $a$. Equation (1) forces equality for every sufficiently large $a$, even though the tail is not a column and $B>3a/2$. Thus a strict statement in that region valid for **all** noncolumn tails with $m\le\epsilon\min(a,\sqrt B)$ cannot take $\epsilon>\sqrt{2/3}$, by letting $\delta$ decrease. The examples do not obstruct non-strict positivity.

In the small sample recorded in [zeros.txt](zeros.txt), 21 of 24 equalities with $B>3a/2$ and noncolumn tails are explained by (1). The other three occur at $(a,b,\nu,B)=(6,7,(2),19),(6,7,(4),19),(8,9,(2),35)$. No numerical onset is claimed for strictness.


## Strictness with more than $a$ boxes below row two

Consider
\[
 a=4t^4,\quad b=a+1,\quad B=4t^5+2t,\quad
 \nu=((2t)^{3t^3}),\quad A=ab-B-6t^4 .
\]
For all sufficiently large integers $t$ the shape is dominant and
\[
                 [s_\lambda]h_b[h_a]>[s_\lambda]h_a[h_b]>0 .
\]
Indeed $m=3a/2$, $w=2t$, $w(B+m)=o(a^2)$ and $B=o(a^2/\log^2 a)$, so [Tail-profile.md](Tail-profile.md) applies. The order-one series $S_\nu$ contains $q^{-m/2}$ from $h_{m/2}[h_2]$ at level $-1$ with the constant of $P$. To see the multiplicity, take the determinant of the leading $3t^3$ by $3t^3$ symmetric matrix of generators and raise it to power $t$. This is a nonzero highest vector of weight $\nu$ under the congruence action. The remaining index $B-a-1+m/2$ is at least two eventually, hence is represented in $Q$. The relative estimate gives strictness.

For the positive source take $a$ columns and a determinant on the first $3t^3+2$ rows of as many chosen columns, raised to power $2t$. Pair all $a$ columns and multiply by the two-row determinants on the pairs, each raised to power $2t$. The second-row weight is $2t+(a/2)2t=B$ and each subsequent row through row $3t^3+2$ has weight $2t$. Complete each column to degree $b$ by multiplying by its first coordinate to the required power, possible since $4t\le b$. Symmetrize over the columns. On positive real moment-curve parameters with distinct coordinates all summands are positive, so the resulting highest vector in the source is nonzero.


# A controlled transfer at two sites

We use the site action and the [spin conventions of the occupation estimate](../site-occupation-bounds/Proof.md#4-a-two-site-calculation). Here the two-site map keeps coherent sums over spins. Discarding all off-diagonal entries between spins could change the local degrees too much.

## 1. Statement

Call the two sites $o,r$. Let $K_o,K_r$ count the positive and negative letters together at each site, and start in equal signed degrees $(d,d)$. Let $L$ be a positive integer. There is a linear isometry into a direct sum of two outputs.

* In output $0$ the signed degrees are $(d,d)$.
* In output $1$ they are $(d-L,d+L)$.

The maps are built from the site group. They preserve row conditions, harmonicity and total degrees. If $P_0,P_1$ denote the two maps, then on total degree at most $M$,
$$
 \begin{split}
 &\langle P_0 f,(K_o+K_r)P_0 f\rangle
      +\langle P_1 f,K_r P_1 f\rangle\\
 &\hspace{16mm}\le C(L+1)^2\log^2(2+M)
                          \langle f,(K_r+1) f\rangle .                \tag{1}
 \end{split}
$$
Thus only the receiving site needs to have small expected degree before the operation. In the output where no transfer is made, both sites are charged on the left.

## 2. The map and a bound for small spins

Use the diagonal site $\mathrm{SU}(2)$, including the contragredient action on negative variables. Let $J_z$ be half the signed degree at $r$ minus half the signed degree at $o$. The input has weight zero. At total spin $q<L$ keep the input in output $0$. For $q\ge L$ apply the $L$-th power of the raising operator divided by the positive scalar
$$
                   \sqrt{(q+L)!/(q-L)!}
$$
in output $1$. The usual spin relations give the isometry on the sum of all spins. In particular the map only uses operators of the site group, and the transfer is in the same phase convention throughout.

To prove (1), fix the two total degrees, their sum $T$, and spins $u,v$ for the positive and negative variables respectively. These projections commute with the operators in (1), so work in one copy of their tensor product. Write $A,B$ for the two triples of Hermitian spin operators and $J=A+B$, $Q=A-B$. Then
$$
                   K_r=T/2+Q_z,\qquad u+v\le T/2 .
$$
At weight zero there is one basis vector at every total spin $q$ between $|u-v|$ and $u+v$, in integer steps. Only integral $q$ need be considered. Write $f_q$ for the corresponding scalar coefficients of $f$, and put $E=\langle f,(K_r+1)f\rangle$.

We will use
$$
                    \sum_q\frac{T+1}{(q+1)^2}|f_q|^2
                              \le C\log^2(2+T)\,E .                   \tag{2}
$$
If $\min(u,v)<T/8$ then $K_r\ge T/4$ on weight zero since $Q_z=2A_z=-2B_z$ there. Otherwise the spin-$q$ projector has partial trace on the first spin equal to $(2q+1)/(2u+1)$ times identity by equivariance and trace. In the product basis at weights $(m,-m)$ every squared coefficient of the weight-zero spin-$q$ vector is therefore at most this scalar. The diagonal values of $K_r+1$ in this basis are $T/2+2m+1\ge1$, with spacing two. Cauchy–Schwarz weighted by these values gives
$$
       |f_q|^2\le C\,\frac{2q+1}{T+1}\log(2+T)\,E.
$$
Summing proves (2). In particular $T\sum_{q<L}|f_q|^2$ satisfies the bound required for output $0$.

## 3. Coherent comparison of the two weights

The matrix of $Q_z$ at each weight is tridiagonal in $q$, since the three components transform together as spin one. The entry between spins $q$ and $q-1$ at weight $L$ equals the entry at weight zero times
$$
                             \sqrt{1-L^2/q^2}                         \tag{3}
$$
when $q-1\ge L$. To see the sign as well as the magnitude, use the map from spin $q$ to spin $q-1$ tensored with the spin-one index. By the tensor product rule it is a fixed scalar times the splitting of two letters off a symmetric power of degree $2q$. At weight $m$ the normalized weight-zero component of those two letters has coefficient
$\sqrt{2(q+m)(q-m)/(2q(2q-1))}$. All these coefficients are positive in the bases connected by positive raising coefficients. Their ratio gives (3) and the scalar cancels.

Between consecutive spins the entries have absolute value at most $T/2$. Losing the entries with $q\le L$ and replacing the others by (3) changes the off-diagonal expectation in output $1$ from its input value by at most
$$
           C(L+1)^2\sum_q\frac{T+1}{(q+1)^2}|f_q|^2 ,
$$
since $1-\sqrt{1-x}\le x$ on $[0,1]$ and $2|zw|\le |z|^2+|w|^2$. The constant part $T/2$ of $K_r$ can only decrease in that output.

The spin-$q$ diagonal of $Q_z$ at weight $m$ is zero for $q=0$ and otherwise
$$
          \frac{m\Delta}{q(q+1)},\qquad
                   \Delta=u(u+1)-v(v+1).
$$
Indeed the three diagonal blocks are proportional to the spin generators by the same tensor product rule, and $J\cdot Q=\Delta I$. In particular the original diagonal vanishes. To bound the change, note that
$$
 \begin{split}
 \sum_{q\ge1}\frac{\Delta^2}{q(q+1)}|f_q|^2
 &\le \|Q_x f\|^2+\|Q_y f\|^2\\
 &\le C(T+1) E .                                                       \tag{4}
 \end{split}
$$
For the first line, $J_zQ_z f=0$ and the row $(J_x,J_y)$ on spin $q$ has squared norm at most $q(q+1)$ by multiplying by its adjoint. Project $J\cdot Q f$ to each spin and sum. For the second line use
$$
    Q^2=2u(u+1)+2v(v+1)-J^2
      \le (u+v)^2+2(u+v)\le T^2/4+T,
$$
where $J^2\ge (u-v)^2$. Subtract $Q_z^2=(K_r-T/2)^2$.

By Cauchy–Schwarz, (2) and (4), the absolute diagonal change at weight $L$ is at most $C L\log(2+T) E$. The bounds for both outputs now give (1), also with arbitrary spectator factors by orthogonal summation. $\square$

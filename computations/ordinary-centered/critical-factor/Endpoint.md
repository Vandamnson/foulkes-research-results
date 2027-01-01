# The penultimate-factor obstruction in each rank

Work in characteristic zero over $\mathbb C$. Let $d$ be even, $F$ a homogeneous form of degree $d+1$ on $\operatorname{Sym}^d V$, vanishing on products with a linear factor. Write $\widetilde F$ for its symmetric multilinear polarization and $n=\dim V$. For $1\le r\le d$, write
$$
 Z_r(x,u_1,\ldots,u_r;z_1,\ldots,z_d)
  =\widetilde F(x^d,u_1\cdots u_r z_1^{d-r},\ldots,
                 u_1\cdots u_r z_d^{d-r}).
$$
When $r=d$ omit the $z$ slots. The first $r+1$ slots transform by the $d$th determinant power, as all transfers $E_{u_i,x}$ kill $Z_r$ and the degrees are equal.

**Claim.** If $3\le n\le d$, then $Z_{n-1}=0$ in dimension $n$. For $n$ odd the proof gives $Z_{n-2}=0$ as well.

## 1. Parity of the first coupling

For $r\ge1$ and any $z_i$, the only types on the $r+2$ slots consisting of $x,u_1,\ldots,u_r,z_i$ supporting $Z_r$ are
$$
         (d+P,d^r,d-r-P),\qquad 0\le P\le d-r,\quad P\text{ even}.       \tag{1}
$$
Here and below the slot-group action uses the convention in [the two-donor lemma](Pair.md).

Indeed replace argument $i$ after the initial $x^d$ by $z_i^d$ in $Z_r$ to obtain $K$. This satisfies the assumptions of [the two-donor lemma](Pair.md), with $y=z_i$. For example $E_{u,x}E_{u,z_i}K$ has every argument divisible by $u$ and vanishes by polarization. Project the full group of those $r+2$ slots onto an isotypic component, preserving the hypotheses. For each nonzero projection, Section 3 there, twisted by $\det^{-d}$, gives maximal $P$ even such that $L=E_{x,z_i}^P K$ survives in this projection. All raises into $x$ kill $L$ and the remaining type is the dual symmetric power of degree $P+r$. The first-slot rule therefore gives $(P,0^r,-P-r)$ for the projected type. Untwist and apply $\prod_j E_{u_j,z_i}$, preserving the type and producing a nonzero scalar multiple of $Z_r$ after summing the projections. This proves (1).

## 2. A common determinant divisor

Put $p=n-1$, $D=d-p\ge1$. In rank $n$ a shape in (1) for $r=p$ must have $D-P=0$. Thus $Z_p=0$ immediately for $D$ odd.

For $D$ even apply (1) instead at $r=p-1$ and write $A=(x,u_1,\ldots,u_{p-1})$. The last part $D+1-P$ is now positive. Every such summand in the $n$ slots $A,z_i$ is divisible by $\det(A,z_i)$, by matrix Cauchy or the highest product of initial minors. This holds for every $i$. The distinct determinants are irreducible and pairwise nonassociate, and their product exhausts the degree of each slot of $A$. Hence

$$
 Z_{p-1} = K(z_1,\ldots,z_d)\prod_i \xi(z_i),
 \qquad \xi(v)=\det(A,v),
$$
where $K$ is symmetric of degree $D$ in every slot.

Transfer from every $z_i$ once to a fresh $w$. On the other hand $Z_p$ has the form $\xi(w)^d K_0(z_1,\ldots,z_d)$ by its determinant property. Thus
$$
 \prod_{i=1}^d [\xi(w)+\xi(z_i)E_{w,z_i}]K
                       =(D+1)^d\xi(w)^d K_0.                           \tag{2}
$$
This holds for all covectors $\xi$, since they all arise in the displayed determinant.

## 3. The occupation constraint

Choose any basis $e_a$ and use $\xi=e_a^*,w=e_a$ in (2). The left side multiplies a monomial with occupations $n_{i,b}$ (exponents of coordinate $b$ of $z_i$) by
$$
                            c_a=\prod_i (1+n_{i,a}).
$$
The right side is independent of $a$. Thus every monomial of $K$ has $c_a$ constant across $a$, and this constraint holds in every basis. It holds also for all linear changes of $K$ in a fixed basis and hence, by differentiation, for
$$
                 T_{ab}K=\sum_i z_{i,a}\partial_{z_{i,b}}K
                 \qquad(a\ne b).
$$
Every term of this derivative strictly increases $c_a$ and strictly decreases $c_b$ from equal initial values, so $T_{ab}K=0$.

If $K\ne0$, choose a basis and a monomial in $K$ with one site $i$ pure of degree $D$ in coordinate $b$, possible by evaluating $z_i$ at $e_b$. Fix $a\ne b$. In $T_{ab}K$ consider the output monomial obtained by moving one $b$ to $a$ at $i$. Any different antecedent moves back at some $j\ne i$. A third coordinate, available since $n\ge3$, is unchanged, so the common products of the two antecedents agree. In particular, comparing the products for $b$ gives
$$
              \frac{D}{D+1}\frac{n_{j,b}+2}{n_{j,b}+1}=1.
$$
Thus $n_{j,b}=D-1$. Since reversal needs a positive $a$ exponent at $j$, the original site $j$ has $D-1$ copies of $b$ and one of $a$. The new antecedent just exchanges sites $i,j$ of the original one. By symmetry all contributions have the same coefficient multiplied by $D$. They cannot cancel. This contradicts $T_{ab}K=0$, proving $K=0$ and therefore $Z_p=0$.

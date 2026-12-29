# A near-rectangular kernel of the adjacent transfer

Research draft of 29 December 2026, developed with OpenAI Codex. Independent review and formal verification are pending.

## 1. What fails

Work over $\mathbb C$. Set $b=a+1$. For a letter space $V$, realize $\operatorname{Sym}^a(\operatorname{Sym}^b V)$ as symmetric polynomials on $a$ vectors $v_j\in V^*$ of individual degree $b$. Write
$$
 E_{ij}=v_i\cdot\partial_{v_j},\qquad
 M=\operatorname{Av}_b\prod_{j=1}^a E_{bj}.
$$
The average over all $b$ slots gives an equivariant map to $\operatorname{Sym}^b(\operatorname{Sym}^a V)$. This is the one-letter transfer of the [fixed-gap draft](../fixed-centers/Proof.md#1-result). The canonical Foulkes–Howe map uses a different routing of tensor positions.

**Theorem 1.** For every odd $a\ge3$, and $\dim V\ge a-1$, the map $M$ has nonzero kernel on the type
$$
                        \lambda=(2b,b^{a-2},0).
$$
In particular $\lambda_{a-1}=b$ tends to infinity. The exception for diagrams with boundedly many parts different from $b$ cannot be dropped from the gap-one injectivity claim without some further qualification. The [one-deficit comparison](../one-deficit/Comparison.md#1-moving-boxes-out-of-the-last-row) already gives the ordinary multiplicity inequality for these diagrams.

Take $x_j$ to be the first coordinate of $v_j$ and $D_j$ the determinant in the first $a-1$ coordinates with column $j$ omitted from the $a$ old slots. Our vector is
$$
                          F=\sum_{j=1}^a x_j^b D_j^b.
$$
It has the prescribed slot degrees and highest weight by the rule for products of initial minors. Evenness of $b$ gives symmetry and also nonvanishing by evaluation at a real tuple with $x_1D_1\ne0$.

For the $b$ output labels define
$$
 P_{jr}=\operatorname{sgn}(j,r,L)\det(v_h:h\in L)
$$
in the same coordinates, where $L$ is the increasing list omitting $j,r$. For receiver $r$ and distinguished position $j\ne r$, start with $x_j^b P_{jr}^b$. Replacing column $k$ by $v_r$ gives $E_{rk}P_{jr}=-P_{jk}$ when $k\ne j,r$, by the transposition of $r,k$. Two replacements in the same determinant give zero. Writing $(b)_d$ for a falling factorial, the contribution is
$$
 \begin{aligned}
 b(b)_{a-1}(-1)^{a-1}x_j^a x_r P_{jr}^2\prod_{k\ne j,r}P_{jk}
 &=b(b)_{a-1}(-1)^{a-1}x_j^a
          \left(\prod_{k\ne j}P_{jk}\right)x_r P_{jr}.
 \end{aligned}
$$
The exponent two uses $b-(a-1)=2$. The average sums the receivers with equal weight $1/b$. For each fixed $j$ the last sum is $\sum_{r\ne j}x_rP_{jr}=0$ by the cofactor relation on the columns other than $j$. This proves the theorem.

At $a=3$ this type coincides with $(a^2-1,a+1)$ from the project's earlier binary example (local note of 6 December 2026, §4). From $a=5$ on, it has at least four rows. The [injectivity theorem for two full columns](../four-slot-transfer/Four.md#1-statements) requires $\lambda_a\ge2$.

## 2. A fixed determinant factor

Write $A\odot B$ for the product on disjoint slots followed by normalized symmetrization. For slot degree $b$ this is the ordinary product in the domain $\operatorname{Sym}(\operatorname{Sym}^b V)$.

**Theorem 2.** Suppose $b$ is even, $n+s=a$, $1\le s\le n$, and $\pi:V^*\to\mathbb C^n$ is surjective. Fix $A=\det(\pi v_1,\ldots,\pi v_n)^b$. For symmetric $B$ of individual degree $b$ on $s$ slots,
$$
 M(A\odot B)=0\quad\Longleftrightarrow\quad
 \begin{cases}
 B\text{ factors through }\pi & s=1,\\
 B=0 & 2\le s\le n.
 \end{cases}
$$

For a fixed set $J$ of $s$ distinguished output positions, let $p_i$ be the signed complementary cofactors on the $n+1$ remaining projected columns. Thus $\sum_{i\notin J}p_i\pi v_i=0$. Define
$$
                   T_B(v_J;u)=\prod_{j\in J}(u\cdot\partial_{v_j}) B(v_J).
$$
The calculation in Section 1 now leaves $b-n=s+1$ copies of the receiver cofactor. The sum over receivers outside $J$ is, up to a common nonzero scalar,
$$
                   \left(\prod_{i\notin J}p_i\right)
                     \sum_{r\notin J}p_r^s T_B(v_J;v_r).                    \tag{1}
$$
Changing all cofactor signs has no effect since $n+1+s=b$ is even. For $s=1$ and $B$ factoring through $\pi$, cofactor cancellation proves sufficiency.

For necessity choose $v_1,\ldots,v_n$ projecting to a basis. Take as further slots $w=\sum_i t_i v_i+z$ with $z\in\ker\pi$ and a second copy of each of $v_1,\ldots,v_s$. If both members of a duplicate pair stay outside $J$, at least one complementary minor vanishes. Thus every surviving $J$ contains exactly one of each pair. All $2^s$ choices give equal contributions.

For nonzero $t_i$ the product in (1) is nonzero. Normalize the cofactor vector to $(-t_1,\ldots,-t_n,1)$. Writing $v_*=(v_1,\ldots,v_s)$, we obtain the polynomial identity
$$
               T_B(v_*;w)+(-1)^s\sum_i t_i^s T_B(v_*;v_i)=0.
$$
For $s=1$ this means $\partial_z B=0$ for every $z\in\ker\pi$ by density, as desired. For $s\ge2$ take $z=0$ and extract $t_1\cdots t_s$. The pure powers disappear and by density
$$
                \left(\prod_{i=1}^s E_{iu}\right)
                \left(\prod_{j=1}^s E_{uj}\right)B=0 .
$$
Here $u$ is the slot used in defining $T_B$. In the factorial inner product the first product is adjoint to the second. Each transfer in the second is injective since the donor degree is $b$ and the receiver degree is smaller. Indeed $\|E_{uj}G\|^2-\|E_{ju}G\|^2=(\deg_j-\deg_u)\|G\|^2$ by commuting the two operators. Thus $B=0$, proving Theorem 2.

## 3. A general product test

Take $m+s=a$, $m,s\ge1$, any parity, and $A$ symmetric on $m$ slots of individual degree $b$. Put
$$
 C_r(A)=\left(\prod_{j\ne r}^{m+1} E_{rj}\right)
         A(v_1,\ldots,\widehat{v_r},\ldots,v_{m+1}),\qquad
 L_{m,s}(A)=\sum_{r=1}^{m+1}v_r^{\odot s} C_r(A).
$$
Here $v_r^{\odot s}\in\operatorname{Sym}^s V^*$, and $L$ takes values in $\operatorname{Sym}^{m+1}(\operatorname{Sym}^a V)\otimes\operatorname{Sym}^s V^*$.

**Proposition 3.** We have $L_{m,s}(A)=0$ if and only if $M(A\odot B)=0$ for every symmetric $B$ on $s$ slots of individual degree $b$.

In one direction fix the $s$ positions of $B$ as in Section 2. The receiver sum pairs $L_{m,s}(A)$ on the complement with the degree-$s$ polynomial $T_B$ of the receiver. In the converse direction evaluate every degree-$a$ slot at the same tensor $Q\in\operatorname{Sym}^a V^*$, using the tensor pairing normalized by evaluation on pure powers, and set
$$
 d_Q:\operatorname{Sym}^b V\longrightarrow V,\qquad
            \langle w,d_Q f\rangle=\langle Q,\partial_w f\rangle .
$$
On a product of simple factors, evaluating the old slots first gives
$$
 M(A\odot B)(Q,\ldots,Q)
 =\left\langle Q,
       (\operatorname{Sym}^m d_Q)(A)\odot(\operatorname{Sym}^s d_Q)(B)\right\rangle .
$$
This extends by linearity. The right side pairs $L_{m,s}(A)(Q,\ldots,Q)/(m+1)$ with $(\operatorname{Sym}^s d_Q)(B)$. For $Q\ne0$, the transpose of $d_Q$ is multiplication by $bQ$, injective in the polynomial ring. Hence $d_Q$ and its symmetric powers are onto. Vary $B$ and polarize the diagonal values of $L$ to finish.

If $\dim\operatorname{Sym}^s V^*\ge m+1$, generic $v_r^{\odot s}$ are independent since pure powers span. Thus $L_{m,s}(A)=0$ forces $C_r(A)=0$ and hence $A=0$ by the same unaveraged injectivity. One can still include examples from a smaller letter space into a larger one after forming the product.

## 4. Binary examples

Take $\dim V=2$, $s=1$, $m=b-2$ even and $c=mb/2$. Restrict $L_{m,1}$ to the multiplicity space of $\det^c$ in $\operatorname{Sym}^m(\operatorname{Sym}^b V)$. The available target dimension is the multiplicity of $(c+1,c)$ in $\operatorname{Sym}^{m+1}(\operatorname{Sym}^{b-1} V)$ by tensoring the input with $V$. Each multiplicity is the weight count at second exponent $c$ minus that at $c-1$. For $h$ slots of degree $d$ the count at $j$ is the number of multisets of $h$ elements of $\{0,\ldots,d\}$ summing to $j$. The [integer counts](binary.txt) give

| $m$ | $(a,b)$ | $c$ | input | available target | resulting type in $\ker M$ |
|---:|---:|---:|---:|---:|---:|
| 2 | (3,4) | 4 | 1 | 0 | (8,4) |
| 4 | (5,6) | 12 | 2 | 1 | (18,12) |
| 6 | (7,8) | 24 | 4 | 3 | (32,24) |
| 8 | (9,10) | 40 | 12 | 11 | (50,40) |

Each loss gives a nonzero $A$ with $L_{m,1}(A)=0$, hence a nonzero highest vector $A\odot x^b$ in $\ker M$. At $m=10$ the counts become $52,72$, so the dimension argument stops. All binary ordinary comparisons are equalities by transposing the weight rectangles.

These results leave open the whole kernel even on the type in Theorem 1, arbitrary sums with different determinant projections, and the unrestricted ordinary Foulkes conjecture.

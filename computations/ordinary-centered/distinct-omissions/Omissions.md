# Four full columns at gap two

Research draft of 22 December 2026. Work over $\mathbb C$. Independent review and formal verification are pending.

## 1. Statement and scope

Write $S^n$ for the symmetric power and use brackets for stable Schur multiplicities.

**Theorem 1.** For $b=a+2$ and $\lambda\vdash ab$,
$$
             \boxed{\quad \lambda_a\ge4
                 \quad\Longrightarrow\quad
       [S^a(S^b V)]_\lambda\le [S^b(S^a V)]_\lambda .\quad}          \tag{1}
$$
More than $a$ rows give zero on the left by Pieri. Thus the substantive case has exactly $a$ rows. The [previous two-receiver proof](../two-receiver-lift/Two.md) covers even $a$ at four columns and odd $a$ at five columns. The additional case here is **odd $a$ and $\lambda_a=4$**. The argument below proves the full odd case with four columns using a single pair of different omissions. It also proves a transfer statement for either parity and a prescribed slot character.

The idea is to transfer from the unused slot of the first receiver into the second receiver. This makes all the steps up to the last one strictly injective. Two choices of last donor force a square of a transfer to vanish. The prescribed permutation character then removes the square. We finish by showing that the first transfer cannot take a nonzero value with the resulting determinant symmetry.

## 2. A restriction on the image of one transfer

For covector slots $x_i$ and a new slot $u$ put
$$
    E_{ij}=x_i\cdot\partial_{x_j},\qquad
    D_{u,A}=\prod_{i\in A} E_{ui}.
$$
Use slot names and indices interchangeably. In the Fischer inner product with squared monomial norms given by products of factorials, $E_{ij}^*=E_{ji}$. Thus
$$
 \|E_{ij}H\|^2-\|E_{ji}H\|^2=(\deg_j H-\deg_i H)\|H\|^2 .          \tag{2}
$$
In particular a transfer is injective when the donor degree is strictly larger. At equal degrees, if a transfer kills $H$, its opposite does too.

**Lemma 2.** Let $d\ge3$, $m\ge2$, $e=d-1$. Let $B$ have degree $d$ in each of $m$ slots and be independent of $u$. If
$$
                    G=D_{u,[m]} B,\qquad
                    E_{ij}G=0\quad(i\ne j\text{ in }[m]),
$$
then $G=0$. No symmetry is assumed for $B$.

**Proof.** We may use exactly $m$ letters even though there are $m+1$ slots after transfer. The image has letter types of length at most $m$, since its domain is a tensor product of $m$ symmetric powers. The intersection of that image with the joint kernel of the old transfers is a letter submodule. If nonzero it would have a nonzero highest vector using only the first $m$ letters. Restriction to those letters commutes with $D$ and the old transfers and preserves that vector. For fewer letters pull back along a surjection from an $m$-dimensional space.

In $m$ letters write $X$ for the square matrix of the old slots and $\Delta=\det X$. The old shears and the degrees $e$ imply
$$
                           G=\Delta^e h(u).
$$
Indeed on invertible $X$ the elementary shears generate the special linear group and the diagonal matrices act by the prescribed powers. The space of such polynomials with $\deg h=m$ is irreducible for letter changes, of type $(m+e,e^{m-1})$. If the intersection is nonzero it contains $\Delta^e u_1^m$. Complete reducibility gives a highest vector preimage of that weight. By matrix Cauchy, removing $\Delta^e$ leaves a highest polynomial of type $(m)$ and degree one in each old slot. Thus this preimage must be a scalar multiple of
$$
                        B_0=\Delta^e\prod_{i=1}^m x_{i,1}.           \tag{3}
$$

Write $u=Xp$ and $z_i=p_i x_{i,1}$. Then $\sum_i z_i=u_1$. For the elementary symmetric polynomials $\mathrm e_k$ and the falling factorial $(e)_{\underline k}$,
$$
  \frac{D_{u,[m]}B_0}{\Delta^e}
      =\sum_{k=0}^{\min(e,m)}(e)_{\underline k}\,
                          \mathrm e_k(z)\,u_1^{m-k}.                \tag{4}
$$
To see this take the coefficient of $\prod_i t_i$ after substituting $X+ut^{\mathsf T}$ for $X$. The determinant becomes $\Delta(1+\sum_i p_i t_i)$ and the other factors become $x_{i,1}+t_i u_1$.

For $e\ge2$ take $X$ invertible with first row all ones. At $p=(1,0,\ldots)$ the value in (4) is $1+e$. At $p=(1/2,1/2,0,\ldots)$ it is $1+e+e(e-1)/4$, still with $u_1=1$. This excludes proportionality to $u_1^m$. $\square$
The hypothesis $d\ge3$ matters. At $d=2$ formula (4) gives $2u_1^m$ identically, so the proposed exclusion at that degree would be false.

## 3. Two receivers with different omissions

**Theorem 3.** Let $d\ge3$, $n=d+2$, and $e=d-1$. Suppose $F$ has degree $d$ in each of $n$ old slots and transforms by $\operatorname{sgn}^e$ under their permutations. Use empty receivers $u,w$ and abbreviate $[n]\setminus\{j\}$ by $-j$. Then for any $i\ne j$ the map
$$
                       F\longmapsto D_{w,-i}D_{u,-j}F              \tag{5}
$$
is injective on this space.

**Proof.** If (5) is zero, relabelling gives the same vanishing for all distinct $i,j$. Fix $j$, let $A=-j$, and put $G=D_{u,A}F$. The degree of $G$ is $d$ at $j$ and $e$ on $A$. Choose distinct $x,y\in A$, put $Z=A\setminus\{x,y\}$, and form
$$
                 M=E_{wj} D_{w,Z} G .
$$
There are $d-1=e$ slots in $Z$. Each gives a strictly injective step by (2), and the last donor $j$ has degree $d$ against $w$ of degree $d-1$. Thus the map $G\mapsto M$ is injective, also with changed degrees at $x,y$. The degrees of $M$ at $w,x,y$ are $d,e,e$. The two final choices of donor give
$$
                        E_{wx}M=E_{wy}M=0 .                        \tag{6}
$$
Set $L=E_{xy}M$. The identity $[E_{wx},E_{xy}]=E_{wy}$ gives $E_{wx}L=0$, and $E_{wy}L=0$ by commutation. Now $w,x$ both have degree $d$ in $L$, so $E_{xw}L=0$ by (2). Hence
$$
                      E_{xy}^2 M=[E_{xw},E_{wy}]L=0 .              \tag{7}
$$

In degrees $(e,e)$ the two-slot types are $(2e-r,r)$ for $0\le r\le e$, each once. On the type indexed by $r$, swapping the slots has sign $(-1)^r$, and $E_{xy}^2$ kills it precisely for $r\ge e-1$. Both facts follow on the highest polynomial
$[x,y]_{12}^r x_1^{e-r}y_1^{e-r}$, using the two-coordinate minor. The variables outside this pair are coefficients. Swapping $x,y$ in $M$ gives sign $(-1)^e$ since both were used in the first transfer and neither in the second so far. Thus (7) leaves only $r=e$. It follows that $E_{xy}M=0$.

Move $E_{xy}$ past the injective steps forming $M$ to get $E_{xy}G=0$. This holds for every pair in $A$. Lemma 2, with the untouched variable $j$ as a coefficient, gives $G=0$. We have proved $D_{u,-j}F=0$ for every $j$.

Finally, take any pair $i,j$ and let $N=D_{u,[n]\setminus\{i,j\}}F$. Then $u,i,j$ have equal degree $d$ and both $E_{ui}N$ and $E_{uj}N$ vanish. Equation (2) and the commutator $[E_{iu},E_{uj}]$ give $E_{ij}N=0$. The $d$ steps forming $N$ are strictly injective and commute with $E_{ij}$. Thus $E_{ij}F=0$ for every pair. On any pair the type is now $(d,d)$ and the swap sign must be $(-1)^d$, opposite to the assumed sign. This proves $F=0$. $\square$
## 4. Returning to the ordinary comparison

For odd $a\ge5$, choose $d=a-2$, $n=a$, $b=a+2$. Work in $a$ letters and take the old determinant $\Delta$. Removing four full columns in matrix Cauchy writes the input of type $\lambda$ as $\Delta^4 F$ with $F$ symmetric of degree $d$ at every old slot. This is the character in Theorem 3 since $d$ is odd. Let $\Delta_j(u)$ replace the $j$th column by $u$ and likewise use $\Delta_i(w)$. For fixed $i\ne j$ take
$$
 \mathcal T(\Delta^4 F)=
  \operatorname{Av}_{\mathfrak S_b}
       \big(\Delta^2\Delta_j(u)\Delta_i(w)\,D_{w,-i}D_{u,-j}F\big).   \tag{8}
$$
Each new slot has degree $d+1+1=a$. An old slot used twice has degree $d-2+4=a$, and one used once has degree $d-1+3=a$. The four determinants restore the character of the input. Thus (8) is an equivariant map into $S^b(S^a V)$.

For clarity, [coefficient recovery](../two-receiver-lift/Two.md#2-two-independently-chosen-sets-of-donors) applies without any parity restriction on $d$. Substitute $u=Xp$, $w=Xq$ with $X$ now the square matrix of $a$ old slots. Divide by $\Delta^4$ and keep the coefficient of $\prod_h p_hq_h$ in old multidegree $(d^a)$. Call this operation $R$. Every permuted determinant is $\Delta$ times a polynomial in $p,q$ by matrix multiplication. In any term sending a new role of (5) to an old slot that slot already has degree $d+1$, so it cannot contribute. In the original placement the determinant quotient is $p_j q_i$. Taylor expansion returns exactly one letter from each receiver to each of its donors. This is the Fischer adjoint of (5), with every Taylor factorial one. Swapping the new slots permutes the coefficient variables. Old permutations preserve the pairing with $F$ by symmetry and the even twist. Precisely $2a!$ permutations preserve both groups of slots. Thus
$$
      \left\langle F,R\mathcal T(\Delta^4F)\right\rangle
        =\binom b2^{-1}\left\|D_{w,-i}D_{u,-j}F\right\|^2 .
$$
Theorem 3 proves injectivity after averaging.

For $a=3$, the same removal leaves $S^3(S^1V)$, so the only positive source with three rows and $\lambda_3\ge4$ is $(7,4,4)$ with multiplicity one. Here (5) would take four letters from three slots of degree one and is identically zero. Instead the target $S^5(S^3V)$ has multiplicity
$$
                 41-35-30+23+21-19=1
$$
at $(7,4,4)$. These are the signed weight counts at $\lambda+\delta-\sigma\delta$, $\delta=(2,1,0)$, with permutations in lexicographic order. Each count enumerates multisets of five triples of nonnegative integers of sum three with the required total, as in the [exact calculation](endpoint.py). This is Weyl alternation. For $a=1$ there are no qualifying diagrams. For even $a$ apply [the previous proof, Sections 2, 3 and 5](../two-receiver-lift/Two.md#3-one-unused-slot-for-even-a). This proves (1). $\square$

The argument leaves open the smaller last parts and the unrestricted ordinary conjecture. It makes no assertion of injectivity for the canonical Foulkes–Howe map.

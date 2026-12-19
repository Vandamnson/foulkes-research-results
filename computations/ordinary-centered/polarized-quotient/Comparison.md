# Adding sites in the ordinary Foulkes comparison

Research draft in characteristic zero, awaiting independent review. For $b\ge a\ge2$ and $\lambda\vdash ab$ put
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 h=\ell(\lambda),\quad m=\lambda_2,\quad w=\lambda_3 .
$$
Here $h_r$ is a complete symmetric function. Pad partitions with zeros.

**Theorem.** The ordinary comparison holds under the following finite condition, with no restriction on the total size below the first row.
$$
                  \boxed{\quad m+w\le a+h\quad\Longrightarrow\quad
                                   S\le T .\quad}                 \tag{1}
$$
For instance, for every odd $a\ge5$, at $b=a+1$ the partition
$$
             \lambda=(3a-3,a+1,(a-1)^{a-2})
$$
has $T>S>0$. Here the size below the first row is $a^2-2a+3$. The proof keeps both degree bounds. It does not require any claim about the rank of the canonical Foulkes–Howe map. The unrestricted ordinary comparison remains open in this work.

The idea is to compare what is gained when the number of vector arguments and the allowed degree in each argument both increase. Call an argument a site. Removing a site of largest degree leaves a translation equation on positive-degree sites. In this equation a linear site has zero derivative. So we can convert part of the removed degree into new linear sites without changing the equation. A two-variable transfer proves injectivity even though the new sites are interchangeable with old linear sites. The two main issues are lifting the resulting solutions and excluding a second site of large degree.

## 1. Two increasing bounds

Fix the tail $\mu=(\lambda_2,\lambda_3,\ldots)$ and set $d=|\mu|$. The empty tail gives equality. For positive integers $r,c$ write
$$
       f(r,c)=[s_{(rc-d,\mu)}]h_r[h_c],
$$
with value zero for an invalid first row. For this nonempty tail use zero on either axis. Define
$$
 B(r,c)=f(r,c)-f(r-1,c)-f(r,c-1)+f(r-1,c-1).
$$
We will prove a statement about every pair of sides, with $h=1+\ell(\mu)$.

**Mixed comparison.** For integers $i>j\ge1$,
$$
       m+w<i+j\qquad\Longrightarrow\qquad B(i,j)\ge B(j,i).         \tag{2}
$$
Also $B(i,j)\ge B(j,i)=0$ if $j<h$ or $i>m$, without the sum condition. In fact $B$ is always nonnegative.

To see the last assertion, write $V$ for a space of letters of dimension at least $\ell(\mu)$, and $V_k=\operatorname{Sym}^k V$. The multiplicity $f(r,c)$ counts copies of type $\mu$ in polynomials on $r$ sites in $V^*$ invariant under permutations and simultaneous translations, of degree at most $c$ in each site. Indeed homogenize each site to degree $c$ with one initial letter $x_0$. The raising operators into $x_0$ become simultaneous derivatives upon setting each initial coordinate to one. Imposing highest weight on the other letters gives the stated formula, including the dominance requirement.

Embed all spaces for finitely many sides into one with enough sites by averaging over injections. Each symmetrized monomial goes to the symmetrized monomial with the same nonempty sites. This is injective and commutes with translations. The image consists of invariants with at most $r$ occupied sites in every monomial and degree at most $c$ at each site. The bounds can be read from the monomial orbits, and invariance pulls back by injectivity. Thus the two smaller spaces intersect in the space with both smaller bounds. The quotient by their sum has multiplicity $B(r,c)$. If $j<h$, Pieri gives $f(j,i)=0$. If $i>m$, no degree $i$ site can occur in type $\mu$ by horizontal Pieri. Both cases give $B(j,i)=0$.

Now
$$
            T-S=\sum_{i=a+1}^b\sum_{j=1}^a
                             \big(B(i,j)-B(j,i)\big).             \tag{3}
$$
For $j\ge h$ we have $i+j\ge a+1+h$. Hence (2) suffices for (1).

## 2. Translation equations on positive sites

Use the symmetric algebra on one-site monomials of degrees zero through $c$, writing $[u]$ for a generator. Bracket multiplication forms a symmetric product of sites. Write $P_{r,c}$ for its part of bracket degree $r$ and $Q_{r,c}$ for the same space after setting the constant generator $[1]$ to zero. Thus every site in $Q$ has positive degree. There is an exact sequence
$$
            0\longrightarrow P_{r-1,c}
             \xrightarrow{\ [1]\ } P_{r,c}
                 \longrightarrow Q_{r,c}\longrightarrow0.         \tag{4}
$$
Let $D_k$ differentiate in letter $k$ inside a bracket and act by the product rule. In $Q$, each $D_k$ kills every linear bracket. Write $H^0$ for the joint kernel, $L_{r,c}=H^0(Q_{r,c})$ and $[U]_\mu$ for multiplicity of type $\mu$ in $U$. Then $f(r,c)=[H^0(P_{r,c})]_\mu$. All spaces can be considered in the required total letter degree.

**Adding linear sites.** For any fixed $c\ge1$ there is an equivariant injection
$$
             V_i\otimes L_{j-1,c}
                  \ \longrightarrow\ V_j\otimes L_{i-1,c}
                       \qquad(i>j).                               \tag{5}
$$
Use separate donor letters $u_k$, and apply $E=\sum_k[x_k]\partial_{u_k}$ exactly $i-j$ times. This commutes with every $D_k$ on $Q$. To check injectivity on the full ambient space first fix the monomial in brackets of degree at least two. If there are $t$ linear brackets initially, the remaining variables have bidegree $(i,t)$ with $t\le j-1$. The transfer $E$ from the donor to the linear brackets is the lowering operator for the usual two-position $\mathfrak{sl}_2$. On weight $i-t$ its power $E^s$ is injective for $s\le i-t$, by the weight strings in each irreducible. We have $i-j<i-t$. The higher brackets are unchanged, so the result is injective on the whole space and on the joint kernel. In particular no choice of labels for the new sites is needed.

## 3. Lifting the equations

For a space with commuting derivatives let $H^q$ denote the cohomology of the complex with cochains $P\otimes\bigwedge^q V$ and differential $\partial=\sum_k D_k\epsilon_k$, where $\epsilon_k$ wedges with letter $k$. Include the exterior letters when taking type $\mu$. Exact sequences of these spaces give long exact cohomology sequences, also on each type by complete reducibility.

We need just two vanishing bounds for $P_{r,c}$, with $N=rc$.
$$
 \begin{aligned}
 d+m\le N+1&\quad\Longrightarrow\quad [H^1(P_{r,c})]_\mu=0,\\
 d+w\le N+2&\quad\Longrightarrow\quad [H^2(P_{r,c})]_\mu=0.
 \end{aligned}                                                     \tag{6}
$$
Here is the calculation. Use the unitary metric on the homogenized representation and denote by $E_{kl}$ the elementary letter operators. The derivatives are $E_{0k}$ with adjoints $E_{k0}$. Writing $\iota_k$ for contraction, the Laplacian on $q$-cochains is
$$
       \sum_k E_{k0}E_{0k}+qE_{00}
                        -\sum_{k,l} E_{lk}\epsilon_k\iota_l .
$$
This follows by the commutator and the exterior anticommutator. The first term is nonnegative and $E_{00}=N-d+q$. For the last sum before the minus sign, decompose the polynomial part into types $\rho$ for $V$. By exterior Pieri, $\mu/\rho$ adds one box in each of $q$ distinct rows. On this component the sum has eigenvalue
$$
                  \sum_{s:\,\mu_s>\rho_s}(\mu_s-s)+\binom q2 .
$$
Indeed it is half the difference of the quadratic Casimir on the tensor product and the two factors. In dimension $R$ the Casimir $\sum E_{kl}E_{lk}$ has eigenvalue $\sum_s\rho_s(\rho_s+R+1-2s)$ by commuting raising operators to the right on a highest vector. Substitution gives the displayed value. At $q=1$ the upper bound is $m-1$, giving strict positivity as claimed.

At $q=2$ let the selected rows be $s<t$. The eigenvalue is at most $\rho_1+w-1$ since $\mu_s-s\le\rho_1$ and $\mu_t-t\le w-2$. Keep part of the first term of the Laplacian. On polynomial type $\rho$,
$$
                  \sum_k E_{k0}E_{0k}\ \ge\ \rho_1-E_{00}.
$$
On highest vectors this follows by keeping $E_{10}E_{01}$ and commuting the factors. The sum commutes with the group on $V$, so the same bound holds on the entire type, including multiplicities. Thus the Laplacian is at least $N-d+3-w$, strictly positive under (6). In finite dimensions cohomology is the kernel of the Laplacian by orthogonal decomposition. This proves (6).

## 4. Comparing the two contributions

Take $i>j\ge4$, $h\le j$, $m\ge i$, $w\ge2$, $m+w<i+j$. Put $c=j-1$ and $N=(i-1)c$. We prove
$$
 \begin{aligned}
              B(j,i)&\le [V_i\otimes L_{j-1,c}]_\mu\\
                    &\le [V_j\otimes L_{i-1,c}]_\mu
                         \le B(i,j).
 \end{aligned}  \tag{7}
$$
The middle inequality is (5). For the others we need the estimates
$$
     d+m\le N+4,\qquad d+w\le N+2,\qquad
              d+m\le N+1\ \text{ if }h<j,\ j\ge5.                          \tag{8}
$$
Indeed write $m=i+v$ with $v\ge0$. Then $w\le j-1-v$ and
$$
       d+m\le2m+(j-2)w
              \le2i+(j-2)(j-1)+(4-j)v.
$$
Subtracting $N$ gives at most four at $i=j+1$ and decreases thereafter. Also $m-w\ge2$. For $h<j$ use $2m+(j-3)w$ instead. If $j\ge5$ this is at most $2i+(j-3)(j-1)$, giving a difference at most $5-j$. For $j=4$ and $h<4$ we check the last bound separately below.

### 4.1. Keeping a single site of degree j

In $Q_{i,j}$ restrict to the subspace $U$ with at most one bracket of degree $j$ per monomial. It is stable under derivatives, and
$$
 0\longrightarrow Q_{i,c}\longrightarrow U
       \longrightarrow V_j\otimes Q_{i-1,c}\longrightarrow0
$$
is exact. In the last space the derivatives act only on the second factor. Differentiating the distinguished site leaves no site of degree $j$. Every invariant on the right in type $\mu$ lifts to an invariant in $U$. Indeed $[H^1(Q_{i,c})]_\mu=0$ by (4) and (6), since
$$
       d+m\le ic+1,\qquad d+w\le(i-1)c+2.
$$
Here $c\ge3$ is used in the first inequality.

These invariants in $Q_{i,j}$ lift in turn to $P_{i,j}$ by (4), since $d+m\le(i-1)j+1$. The map taking the distinguished coefficient on the lifted subspace kills any element lying in the sum of the two smaller invariant spaces. The smaller site count maps to zero modulo $[1]$, and the smaller cap leaves no degree-$j$ site. Thus their mixed quotient contains at least the indicated multiplicity. This proves the last inequality of (7).

### 4.2. Removing the site of degree i

In $P_{j,i}$ the type $\mu$ can use at most one degree-$i$ site. More strongly, once it does, every other site has degree at most $c$. Indeed two degrees $i,t$ imply $i+t\le m+w$ by applying horizontal Pieri to these factors first. One can include the symmetric products in their ordered tensor powers for this test.

Suppose first that $d+m\le N+1$. Map an invariant to $Q_{j,i}$ and read off its degree-$i$ site. The result is in $V_i\otimes L_{j-1,c}$ by the translation equations. The two smaller spaces map to zero. Conversely if the result is zero, its class in $Q_{j,i}$ is in $H^0(Q_{j,i-1})$. It lifts to an invariant of $P_{j,i-1}$ by (4) and (6) applied at $(j-1,i-1)$. Subtracting this lift leaves a multiple of $[1]$ with invariant multiplier. This proves injectivity on the mixed quotient.

For $h=j$ use a different argument that needs no lower bound on the area of the smaller rectangle. Extract the degree-$i$ coefficient directly in $P_{j,i}$. Its kernel is the invariant space of cap $i-1$, and the smaller site count has zero multiplicity in type $\mu$. Its image lies in $V_i\otimes H^0(P_{j-1,c})$. Each residual type $\chi$ contributing to $\mu$ has at least $j-2$ rows, by horizontal Pieri. Thus $[H^0(P_{j-2,c})]_\chi=0$ since homogenization would need at least $j-1$ rows. By (4), projecting onto $Q_{j-1,c}$ is injective on these residual invariants. This proves the first inequality of (7) also at full height.

If $j=4$ and $h<4$, the only case still requiring a check has $h=3$ and $w\ge2$, since Section 5 treats $w\le1$. Here $v\le1$ and $d+m\le2i+3+v\le2i+4\le3(i-1)+1$ for $i\ge6$. At $i=5$ the only possible exception is $(m,w)=(6,2)$. We check it in Section 5.

## 5. Endpoints

**Small third row.** At $w\le1$ there is equality for any height. Here is one character proof. Keep the two letters $1,q$ and apply the Schur involution in the remaining alphabet followed by evaluation at a single variable $u$. This retains exactly the column types in that alphabet. The generating series over outer degrees $r$ for inner degree $c$ becomes
$$
           \prod_{k=0}^{c-1}(1+zuq^k)
                \prod_{k=0}^{c}(1-zq^k)^{-1}.
$$
Indeed pure binary terms give the second product, generators linear in the remaining alphabet become exterior, and higher degrees cannot contribute to a column by Pieri. The coefficient of $z^r u^t$ is zero if $t>\min(r,c)$. Otherwise, by choosing $t$ distinct levels and $r-t$ weakly increasing ones, it is
$$
                  q^{\binom t2}\frac{(q)_{r+c-t}}
                     {(q)_{r-t}(q)_{c-t}(q)_t},
              \qquad (q)_u=\prod_{k=1}^u(1-q^k).
$$
It is symmetric in $r,c$. The Weyl factors involving either leading letter give the common expression $(1-q)\prod_y(1-y)(1-y/q)$ in the original remaining alphabet. Applying the same ring homomorphism after multiplication preserves equality. The coefficient at scalar weight $m$ and remaining column degree $d-m$ gives $f(r,c)$ whenever the first row is legal. If it is illegal both sides are zero by definition. Thus $B(i,j)=B(j,i)$.

**Four sites.** At $(i,j,\mu)=(5,4,(6,2))$, the cap increase on four sites is bounded by extracting the top degree five. The other three sites give translation invariants of degree three, contained in a single copy of $V_3$. Indeed on centered sites every symmetric cubic is a sum of single-site cubics. A degree-one site can be summed over the labels distinct from the other occupied ones and replaced by minus its sum over the occupied labels. Thus $B(4,5)\le1$ by Pieri. Three linear brackets give $V_3$ in $L_{3,3}$, so the first inequality in (7) holds. The other two follow from (5) and Section 4.1.

**Three sites.** For $j=3$, $w\ge2$, $h\le j$, $m\ge i$, $m+w<i+j$, necessarily $\mu=(i,2)$. The top degree $i$ leaves degree two on two sites, giving $B(3,i)\le1$. We show $B(i,3)=1$. Both cap-two terms vanish because $d+m=2i+2$. To calculate $f(i,3)-f(i-1,3)$ use the first-letter Weyl factor $\sum_q(-1)^q e_q$ in the other letters, where $e_q$ is elementary symmetric. The first row for $i-1$ sites is legal for $i\ge5$. For $i=4$ it is shorter than $m$ by one, so the shifted Weyl exponents coincide and the coefficient is zero, as required.

Subtracting before Weyl extraction leaves exactly $i$ positive sites, since removing a constant site identifies the terms with fewer. The component of degree $i+2$ is
$$
     h_{i-1}h_3+h_{i-2}h_2[h_2]
                    -e_1 h_{i-1}h_2+e_2 h_i .
$$
The coefficients of $s_{(i,2)}$ in these four terms, with signs, are $1,2,-2,0$ by Pieri and $h_2[h_2]=s_4+s_{(2,2)}$. This completes (2) and therefore (1).

## 6. A strict family

Take the partition in the opening statement. Its height is $a$, and $m+w=2a$. Its source is positive. In the diagram pair up the $a-1$ columns of height $a$ and the two columns of height two. For each pair of height $r$ use the square of a determinant on the first $r$ letters evaluated at $r$ distinct sites. Use all $a$ sites for the determinants of height $a$ and any two for the last determinant. Every site has degree at most $a+1$. Complete to degree $a+1$ at each site with the first letter. The product is highest of shape $\lambda$ and its site average is nonzero on generic real inputs with positive first coordinates.

In (3) the term $i=a+1$, $j=a-1$ already gives strictness. We have $d+m=a^2-a+4$, exceeding both $(i-1)j$ and $i(j-1)$, while $ij=a^2-1$ is large enough for $a\ge5$. Thus $B(i,j)=f(i,j)$ and $B(j,i)=0$ by height. For the positive coefficient $f(i,j)$ the label is $(2a-4,a+1,(a-1)^{a-2})$. Use the same determinant pairs on $a+1$ sites, assigning successive pairs consecutive runs of sites cyclically. Their lengths sum to $(a^2-a+4)/2\le(a+1)(a-1)/2$. Each run has distinct sites and no site is used more than $(a-1)/2$ times. Complete to degree $a-1$ and average as before. This proves the strict assertion.

## 7. What remains when a second degree is large

Here is a quantitative form of the reduction outside (2). Suppose $i>j\ge4$ and $d+m\le(i-1)(j-1)+1$. Put $c=j-1$. For a multiset $\alpha$ of $l$ integers in $[j,i]$ let $A_\alpha=\bigotimes_t\operatorname{Sym}^{m_t}(V_t)$, where $m_t$ counts the entries equal to $t$. Define
$$
 \begin{aligned}
 R&=\sum_{\substack{2\le l\le j,\ \ell(\alpha)=l\\\max\alpha=i}}
                     [A_\alpha\otimes L_{j-l,c}]_\mu,\\
 G&=[V_j\otimes L_{i-1,c}]_\mu-[V_i\otimes L_{j-1,c}]_\mu .
 \end{aligned}
$$
Then
$$
                  B(i,j)-B(j,i)\ge G-R,\qquad G\ge0.               \tag{9}
$$
Indeed Section 4.1 gives its lower bound without the row sum condition since both vanishings still hold. For the upper bound on $B(j,i)$ project as in Section 4.2 into $Q_{j,i}/Q_{j,i-1}$. The same lifting argument proves injectivity into the invariant part of this quotient. Filter by the sum of the degrees of all brackets with degree at least $j$, using the subspaces with this sum at most a given number. Differentiating any such bracket decreases the filtration index or kills the term in the quotient. In the associated graded only the derivatives on the other sites remain. Each summand therefore contributes at most $[A_\alpha\otimes L_{j-l,c}]_\mu$, since leading components of invariants are invariant. The term $l=1$ is precisely the cost covered by (5). This proves (9).

In particular $R=0$ also when $d<i+2j-2$, since the other $j-2$ sites have positive degree. At $(i,j)=(7,5)$ and $\mu=(7,5,3)$ the four numbers in (7) in order are $1,0,11,12$. Thus a proof using only the first inequality of (7) would already fail on this shape. It remains to compare the extra costs with the available surplus, and to handle the other first-row ranges. Equation (9) gives no general sign for the difference.

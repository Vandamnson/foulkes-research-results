# A subquadratic penultimate-row bound by testing the receivers together

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. The result

Let $g=b-a\ge3$, $G=g+1$ and $\lambda\vdash ab$. Pad by zeros to $a$ rows if needed. Define
$$
 \mathcal M=\operatorname{Av}_b
                  \prod_{\alpha=1}^g\prod_{i=1}^a E_{u_\alpha i},
   \qquad E_{ji}=X_j\cdot\partial_{X_i}.
$$
Here $X_i$ are the old vector slots, $u_\alpha$ the new slots, and we average over all $b$ labels. This equivariant linear map sends $\operatorname{Sym}^a(\operatorname{Sym}^b V)$ to $\operatorname{Sym}^b(\operatorname{Sym}^a V)$.

**Theorem 1.** Suppose $a\ge2$ and $W_*=G\max\{210,20\lceil\sqrt G\rceil\}$. Then
$$
       \boxed{\lambda_{a-1}\ \ge\ \min\{225G^2,\,38W_*\}
          \quad\Longrightarrow\quad
          \mathcal M\ \text{is injective on type }\lambda.}                      \tag{1}
$$
In particular $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$ in this range. There is no condition on $\lambda_a$. Longer diagrams have source zero by Pieri. The first entry of the minimum comes from the [quadratic argument](../varying-penultimate/Proof.md), so it suffices to prove the second for $g\ge21$. This is an ordinary comparison via a specific transfer. It makes no assertion about the rank of the canonical Foulkes–Howe map.

The earlier construction tests receivers one at a time. Section 2 builds a single tensor testing all of them, using a cut in a Young diagram to limit the cost. Section 3 recalls how to use such a tensor in a differential test. The tensor has the desired values at one prescribed input in its auxiliary slots. It may behave arbitrarily if even one of those inputs changes. Sections 4–7 arrange several copies so that at least one of them is always evaluated at the prescribed inputs.

## 2. Testing a basis by polynomial covariants

Use a space $E$ of dimension $N$ with ordered basis $e_1,\ldots,e_N$, and $A_0=e_1\cdots e_N\in\operatorname{Sym}^N E$. A probe is an argument from $\operatorname{Sym}^N E$. A polynomial homogeneous of degree $P$ in one variable $A$ gives a multilinear expression on $P$ probes by polarization. Call a probe *clean* when it supplies $A_0$, up to a nonzero scalar.

We need a multilinear functional on ordered vector arguments. The following construction begins with a tensor having vector outputs. Converting these to a functional is a separate step.

### 2.1. Producing many copies of the basis

For $L\ge1$ there is a covariant in $P=O(NL)$ probes of degree $N$ each (one form $A$ repeated and then polarized) taking at $A_0$ a nonzero multiple of
$$
           \sum_{\pi\in S_N} e_{\pi(1)}^{\otimes L}\otimes\cdots
                         \otimes e_{\pi(N)}^{\otimes L}.
$$
It has an extra determinant twist $\det^{P-L}$. Indeed introduce formal covector variables $t$ and use the form $A(t)$. Define
$$
      B(A;t)=\frac{(-1)^{L-1}}{(L-1)!} A(t)^L\,\nabla^{\otimes L}\log A(t).
$$
The right side is polynomial of degree $L$ in $A$ since any term with $j$ differentiated factors acquires the remaining power $A^{L-j}$. Here we differentiate on $E^*$. The derivatives leave $L$ ordered primal vector indices and the remaining $L(N-1)$ indices are symmetric. At $A_0$ the tensor is
$$
            B(A_0;t)=\sum_i e_i^{\otimes L}\prod_{j\ne i}t_j^L.
$$
Use $N$ copies, leaving all displayed primal indices free. Take $R=p_*-1\ge L(N-1)$ for a prime $p_*$ with $R=O(NL)$ and adjoin $c=R-L(N-1)$ further copies of $A$ as filler. We can take $p_*$ odd and $R\ge N$. Contract all remaining indices by $R$ determinants of rank $N$. For a nonzero contraction the missing letters must be a permutation of all $N$ letters by weights. Every such permutation has the same coefficient since $R$ is even.

There is a choice of determinants with nonzero value. Use a matrix with $N+c$ rows and columns. In its first $N$ rows prescribe the monomial with exponent $L$ off diagonal and zero on the diagonal of its first $N$ columns, with exponent one in the last $c$ columns. Each row sum is $R$. Complete by nonnegative exponents to row and column sums $R$ in the remaining $c$ rows, possible since the deficits are nonnegative and sum to $cR$. In the $R$th power of the determinant the resulting coefficient is nonzero modulo $p_*$. Work over the algebraic closure of the field with $p_*$ elements. On the truncated ring $z_i^{p_*}=0$ a matrix acts on the top monomial by $\det^R$. This follows for diagonal matrices, permutations and elementary shears, hence on all matrices by polynomial identity. Expanding this action, every exponent matrix with both margins $R$ has coefficient $\prod_i R!/\prod_{ij}a_{ij}!$ modulo $p_*$. This holds for arbitrary matrix size. Extract the specified last $c$ rows over the integers. By Laplace expansion, the polynomial in the first $N$ rows is a sum of products of $R$ determinants. Pair its columns with the prescribed symmetric tensors. The tested coefficient times nonzero factorial normalizations gives the desired nonvanishing.

Thus $P=NL+c=R+L$. This gives the required simultaneous tensor of vector outputs. In the receiver problem the equalities are required on vector *inputs*, so a conversion is needed.

### 2.2. Converting the outputs using a cut in a Young diagram

From now on $N=g$ or $G$ with $g\ge21$. Take $M$ one less than the least prime greater than $G$, so $G\le M<2G$ by Bertrand's postulate. Use the same $M$ in both ranks. Recall the [squarefree functional](../varying-penultimate/Proof.md#21-a-linear-functional-on-a-probe).

There is an $\mathrm{SL}(E)$-invariant polynomial $J$ of even degree $M$ on $\operatorname{Sym}^N E$ with $J(A_0)\ne0$. The squarefree coefficient of the $M$-th power of an $M$ by $M$ determinant is nonzero by the truncated-polynomial proof of [Transfers, Lemma 2](../disjoint-transfer/Transfers.md). Extract the product of all entries of its last $M-N$ rows. The result on the remaining rows has $M$ columns of degree $N$ and transforms by $\det^M$, by Laplace expansion in each determinant. It still has a nonzero coefficient on the product of all remaining entries. Polarizing each column into a tensor argument and evaluating on $A_0$ in every column gives that coefficient times a nonzero scalar. Diagonal restriction to one argument gives $J$.

All coefficients can be taken real. Scale $J$ so that $J(A_0)=1$. Set
$$
                      D_A(B)=\tfrac1M\,dJ_A[B].
$$
This is a polynomial of degree $M-1$ in $A$, linear in $B$, and transforms by $\det^M$ when both arguments change together. The determinant-one diagonal torus fixes $A_0$, so $D_{A_0}$ vanishes on all monomials other than $A_0$. On $A_0$ it is one by Euler's identity. In vector coordinates $D_{A_0}(v^N)$ is a nonzero multiple of the product of the coordinates.

Fix $k\ge1$. Call a multilinear function of $kN$ vector arguments balanced if each coordinate occurs exactly $k$ times in every monomial. We require invariance under permutations of the coordinate basis. Such functions are spanned by the orbits of assignments with each color repeated exactly $k$ times. Equivalently this is a permutation representation on partitions of $kN$ positions into $N$ unlabeled groups of size $k$.

Choose an even $d\ge k$ and $s\ge kN/(d+1)$, both of order $O_k(\sqrt N)$. Set $L=d+ks-k$. Use the same number of probes for every construction,
$$
              P_{\rm tot}=R+L+ks(M-1)
$$
where $R$ is from Section 2.1. We claim that at clean probes one can realize **every** such invariant function by a scalar covariant of twist $\det^{P_{\rm tot}+k}$.

Take any arrangement of the $kN$ argument positions into $d$ ordered columns of length at most $N$ and $s$ ordered rows of arbitrary lengths, allowing empty columns and rows. These sets are disjoint and cover the positions. We realize every orbit tensor after alternating within each column and symmetrizing within each row, simultaneously. To see this start with a single assignment of colors to positions, subject to $k$ occurrences each.

* Repetition of a color within a column gives zero. Otherwise use one determinant per column, on its argument positions followed by the complementary colors as primal letters. In the orbit sum the determinant sign picks up one factor $\operatorname{sgn}(\pi)$ per column, canceled overall since $d$ is even. The original fixed sign is immaterial.
* Within each row split the positions into $k$ sublists with no repeated color in a sublist, possible by the multiplicity bound. Apply one $D_A$ to the arguments in each sublist and the complementary colors as primal letters. This symmetrizes all assignments within the sublist up to a nonzero factor. Symmetrizing the entire row gives precisely the desired row symmetrization. This includes empty sublists.

The number of required primal letters in each color is $d+ks-k=L$ since each color occurs in exactly $k$ of the $d+ks$ lists. Supply them simultaneously by Section 2.1, with any fixed order of the positions. The resulting scalar is the indicated orbit with its alternations and symmetrizations. Its total twist is $R+d+ks M=P_{\rm tot}+k$.

Such projected tensors span every balanced invariant tensor. Indeed the realized span is closed under permutations of the $kN$ argument positions. Decompose the balanced invariant space into irreducibles of this symmetric group. A shape $\lambda$ has at most $N$ rows, and at most $s$ rows extending past the first $d$ columns. Take its first $d$ columns for the alternating sets, and the row segments beyond them for the symmetric sets. Their simultaneous alternation and symmetrization acts nontrivially on the irreducible. In the usual Specht realization, a polytabloid is already alternating in the chosen columns. Its coefficient at its own tabloid is one, and averaging over the remaining row permutations preserves that coefficient. Consequently on every irreducible subspace the projected vectors and all their translates span the subspace itself. This proves the claim, including multiplicities. The cost is $O_k(N^{3/2})$.

### 2.3. The test used below

Take $k=3$, let $d$ be the least even integer at least $4\sqrt N$, and set $s=\lceil 3N/(d+1)\rceil$. Take $R$ one less than the least prime greater than $L(N-1)$. By Bertrand's postulate the number $P_N$ of probes in Section 2.2 satisfies
$$
 \begin{aligned}
   P_N&\le 2L(N-1)+L+6Gs\le 2G(d+6s-3)\\
      &\le 2G(8.5\sqrt N+5)\le20G\sqrt G .
 \end{aligned}
$$
A single test uses three argument positions in each of $N$ lists. When every probe equals $A_0$ it gives exactly
$$
       \sum_{\pi\in S_N}\prod_{i=1}^N\prod_{j=1}^3
                     e_{\pi(i)}^*(v_{ij}).                                       \tag{2}
$$
Scaling the probes multiplies this by the product of their scalars. On basis assignments this requires that every list is monochromatic and the lists have distinct colors. The order is $P_N+3$. When the probes are restricted to pure powers, the expression is a linear combination of products of that many maximal determinants, by the determinant invariant theorem. Symmetric polarization recovers its values at arbitrary probes.

In the rest of the proof take any integer $W$ with
$$
                   W\ge\max\{210G,P_g,P_G\}.                                     \tag{3}
$$
We prove injectivity when $\lambda_{a-1}\ge38W$. In particular $W=W_*$ works. The argument from here on requires only (2) with the stated determinant twist and cost, so any cheaper construction of this particular test improves the sufficient threshold.

## 3. Differential tests

### 3.1. Profiles

We recall the [coefficient and recovery rules](../varying-penultimate/Proof.md#1-ordinary-profiles-and-transfers) with the parameters used here. The area bound $\lambda_{a-1}\le ab/(a-1)\le 2b$ gives $a\ge19W-g$, so $a-1>G$. Now $ab/(a-1)=b+1+G/(a-1)$ gives $b\ge38W-1$ by integrality. All tests below have order and occupied label count less than $34W$.

It suffices by functoriality of the slot operations to work in the stable letter dimension for this type. Take a hypothetical nonzero symmetric letter highest vector $F$ in the kernel, of type $\lambda$, in a letter space with $a$ coordinates. Let $n=a-1$. The commuting signed complementary determinants $[i]$ on the old letters are as in the [fixed-gap proof](../fixed-centers/Proof.md), now in rank one. Thus $[i]$ is the determinant differential on the first $n$ coordinates on every slot but $i$, with the sign of bringing $i$ to the front. In particular
$$
                  \sum_i E^0_{ui}[i]=0,                               \tag{4}
$$
where the superscript restricts the transfer to the first $n$ coordinates, by the cofactor relation for a matrix with $n$ rows and $n+1$ columns.

An old profile $d$ is viable if $\prod [i]^{d_i}F\ne0$. Viability is permutation-invariant and closed under reducing any entries. Some profile has total degree at least $\lambda_n$, by the initial-minor expansion and factorial adjointness in [the initial-minor argument](../fixed-centers/Proof.md#11-why-a-fixed-number-of-rows-enters).

Use [the coefficient rule](../fixed-centers/Proof.md#71-the-coefficient-rule). A rank-$(g+1)$ bracket polynomial of order $K$ and degrees $e_i$ on output labels is evaluated on a chosen set of $g$ full receivers $R$, given vectors $z_1,\dots,z_g$ in a basis $x,z_1,\dots,z_g$. Every old column $i$ of degree $e$ has remaining form
$$
            x+\sum_{\alpha=1}^g t_{\alpha i} z_\alpha,\qquad t_{\alpha i}^2=0.
$$
The coefficient of any mark pattern with $m_i$ marks on label $i$ is a scalar times the old differential at the profile $d_i=e_i-m_i$, $\sum_i d_i=K$. Indeed old bracket rank is one. Each unmarked pair $(\alpha,i)$ is followed by $E_{u_\alpha i}$, and all terms have the same additional sign at fixed $R$. At a label carrying the marks $L$, using symmetric tensor notation, the actual argument after coefficient extraction is $(e)_{|L|}x^{e-|L|}z_L$, $z_L=\prod_{\alpha\in L} z_\alpha$. This factorial is nonzero when $|L|\le e$, and terms with more marks vanish. At a receiver the argument is the pure power $z_i^e$.

A bracket polynomial here is a linear combination of products of maximal determinants in the indicated rank. Its order is the number of determinants per product. Conversely a polynomial in vector labels transforming by the corresponding determinant power is such a polynomial, by the determinant invariant theorem. Order the $z$ rows before $x$ for the coefficient rule. Moving $x$ first in a determinant calculation introduces only an overall sign at fixed order. A rank-$G$ bracket is used as an output differential by taking the signed complementary minor on the first $n$ letter coordinates, as in the cited rule. All tests are multihomogeneous. The old labels are identified with $[a]$ in the induced order. Since $F$ is symmetric, viability depends only on the list of profile entries.

Call a coefficient term surviving if its scalar is nonzero and its profile is viable. Call the number of positive entries in a profile its support size, and the number at least two its pair count.

### 3.2. Receivers and donors

Work in the basis $z_1,\ldots,z_g$, and also $x$ in rank $G$. Write $Z=z_1\cdots z_g$, so that $A_0=Z$ or $xZ$ in the two ranks. A full hit means a label chosen as an actual receiver, hence assigned a pure power of one of the $z_i$. We give each designated receiver $u_i$ degree $p=8$.

Use four tests (2) with disjoint probe sets. In each of its first $g$ lists put $u_i$ twice and one occurrence of a label from a set $T$. In the four tests divide the colors as evenly as possible into $2,3,3,3$ groups respectively. Each group has a distinct $T$ label, used for each $i$ in the group in its test. Thus $d_0=12$, $|T|=d_0-1=11$, each color occurs in four labels and each label occurs at least seven times. At clean probes and prescribed receivers the $T$ marks are forced with nonzero coefficient. In rank $G$ the extra list in each test has three arguments, which then have to give $x$.

Use $S_0$ for all the other occupied labels. Write $s=|S_0|$, $D=b-K$ and
$$
                         h=s-K+d_0.
$$
Suppose all surviving terms have the prescribed receiver set and $T$ marks. Each color has $K-p$ marks and $D-g+p$ donors. The number of donors per color in $S_0$ is $h$. Since all receivers are new slots, the transfer operators commute. Transfer first within $S_0$, then from the $a-s-d_0+1$ common donors outside these lists and finally from $T$.

On a bihomogeneous polynomial $U$ the factorial inner product gives
$$
  \|E_{ui} U\|^2-\|E_{iu} U\|^2=(\deg_i-\deg_u)\|U\|^2
$$
by adjointness and the commutator. A transfer to a strictly smaller degree is injective. In the common phase receivers end at $D-g+1$ and every donor still has degree at least this large just before each donation. In the last phase receivers end at $D-g+p$, and every donor starts at $D$ and donates at most $g-p+1$ times. Hence these two phases cancel from the zero equation on $\mathcal M F$, leaving an equation $G_0=0$ involving just the $h$ internal transfers per color.

### 3.3. Recovering a coefficient

Under the same hypothesis on surviving receiver sets and marks, suppose a term with nonzero scalar coefficient has internal donor sets $R_\alpha$ and its profile extends to a viable profile by adding $gh$ units on labels outside $S_0$, allowing repetitions. We show this is impossible. For each $j\in R_\alpha$ choose the cofactor differential vector with
$$
             c_{\alpha j}\cdot\partial_j=[l_{\alpha j}],\qquad
             c_{\alpha j}\cdot\partial_i=0\quad(i\in S_0\setminus\{j\})
$$
using the first $n$ rows, where $l_{\alpha j}$ is one of those outside labels with the chosen repetitions. This is the Laplace cofactor of slot $j$ in that determinant. Substitute $u_\alpha=\sum_{j\in R_\alpha}\tau_{\alpha j} c_{\alpha j}$ and take the coefficient of the product of all the parameters. This selects exactly the indicated transfers without further changes of marks. All operators commute. We obtain the nonzero old coefficient times its viable extension acting by determinants on $F$, a contradiction. This is the [cofactor argument](../fixed-centers/Proof.md#9-recovering-a-single-coefficient).

## 4. Bounding the number of positive entries in a profile

Use the four rank-$G$ tests of Section 3.2. All probes are separate labels restricted to degree-$G$ powers. A full hit in any factor refers only to the occurrences inside that factor.

### 4.1. Many pairs

Suppose a viable profile has support size at least $H_0=4P_G+12M$ and pair count at least twelve. Use twelve distinct $\beta$ labels for the twelve extra arguments, and $D_A(\beta^G)$ on each with $M-1$ extra probes. A functional is a rank-$G$ block of order $M$ on $M$ labels, counting its own occurrences of $\beta$ only. Each color needs $M$ copies. Thus any full hit in the block requires all $g$ full hits in that block, since an unhit color could occur at most once in each old place. A block with no full hits uses every old mark at every place, forcing the extra occurrence of its $\beta$ to supply $x$. The dichotomy also applies to plain padding blocks of $J$.

The $12$ labels $\beta$ have degree $G+1$, and the $P=4P_G+12(M-1)$ probe labels have degree $G$. Thus $K=P+24$, $|S_0|=P+12=H_0$ and $h=0$.

If a functional or padding block receives any hit, at least three tests have no full probe and all three extra arguments forced to give $x$. In such a test the $x$ degree is exactly $P_G+3$. Every old probe requires one $x$, so the test has all probes clean. Any displaced receiver is impossible because its two positions would have to give the same $z$ and no old column can do that.

Otherwise all extra arguments give $x$. In a test with $f$ full probes at most $f$ marks in all may be missing from the other probes by the $x$ count. At a color hit in the test the total exponent is at least $G+P_G-2f$, necessarily at most $P_G+3$. Thus $f>0$ implies $f\ge(G-3)/2$. At most two tests have full hits and a clean test excludes any displacement. At the designated receivers the nonzero coefficient has $4P_G+12(M-1)$ singletons and twelve pairs, with $h=0$. Indeed at the designated receivers all extras are $x$, so the $x$ budget forces every probe clean. The indicated profile is viable by reducing entries and permuting the slots of the profile in the hypothesis. Section 3.3 with $h=0$ gives the contradiction. Thus a viable profile with support at least $H_0$ has at most eleven pairs.

### 4.2. A bound on support

Now set $S=5W$ and suppose some viable support is at least $S$. Among profiles with support size $s'\ge H_0$ maximize $\min(s',S)+15Gq$ with $q$ the pair count. Trim excess singletons, getting $S-165G\le s'\le S$. By (3), $s'-15G\ge5W-180G>4W+12M\ge H_0$. Thus every viable support larger than $s'-15G$ has at most $q$ pairs. Repeat the test with $q$ of the $\beta$ and $X=12-q$ distinct singleton labels as extra arguments. Add polarized $J$ blocks so that the total probe count $P$ is the largest integer $\le s'-q-GX$ congruent to $4P_G+q(M-1)$ modulo $M$. This is possible since $s'-q-GX\ge5W-177G-11>4W+12M$. The order is $P+2q+X$, $|S_0|=P+q+X$ and $h=X$. Each old probe or old $\beta$ contributes to the support. Thus its size is at least $P+q-g>s'-15G$, using $GX+M+g<15G$.

If all $\beta$ are old, they consume the whole pair budget. Every old probe is clean and every displaced receiver has at most one $x$. A test with $f>0$ full probes now needs $f\ge G-3$ by the same color count. A clean test excludes displacement because each displaced receiver would need two identical letters in that test. If a $\beta$ is full, all $g$ full hits occur in its functional. At most one old probe is exceptional by the pair budget. There is a clean test, and at least $g-1$ of the $g$ displaced receivers cannot even repeat $x$. Again displacement is impossible. At the designated receivers every probe is clean and all extras necessarily give $x$. Thus the $T$ marks are prescribed and the nonzero coefficient has $q$ pairs and $P+X$ singletons. Cofactor recovery uses $gX$ extra singleton positions, which fit since $P+q+GX\le s'$. This proves all viable supports have size less than $S$. Both tests have order and label count less than $6W$.

## 5. Choosing the profile and preparing two lists of determinant factors

Use the four tests in rank $g$, with probe arguments restricted to $g$th powers. Their combined order is $B_0=4(P_g+3)$. Let $K$ be the least integer at least $32W$ congruent to $B_0$ modulo $M$. In particular $K<32W+M$. Since $K\le\lambda_{a-1}$, choose a viable profile of order $K$ with maximum support $r<S$ and, subject to that, smallest largest entry. Write its positive entries as $d_1\ge\cdots\ge d_r>0$.

The [last-row lemma](../varying-penultimate/Proof.md#41-the-last-row) gives viability of every profile of order at most $\lambda_a$. Thus $\lambda_a<S$, since $S$ singleton positions fit. In particular $b-\lambda_a-K>0$ by the area bound. Pad the profile by zeros and suppose $d_1\ge d_2+2$. Put
$$
                    B=[1]^{d_1-1}\prod_{j>1}[j]^{d_j}.
$$
Moving a unit from the first label to any other increases support or strictly decreases the largest entry. Hence $[j]BF=0$ for $j\ne1$. By (4), $E^0_{u1}[1]BF=0$. But the degree left in slot 1 among the first $a-1$ coordinates is at least $b-\lambda_a-K>0$, since $F$ has total last-coordinate degree $\lambda_a$. This is impossible for a nonzero $[1]BF$ independent of $u$. It follows that $d_1\le d_2+1$ and $r\ge2$.

For any $2\le t\le r$ put $E_t=\sum_{i\le\lfloor t/2\rfloor}d_{2i}$. The odd entries after the first sum to at most $E_t$, and $d_1\le E_t+1$. Thus
$$
                              E_t\ge \frac{\sum_{j\le t}d_j-1}{3}.                \tag{5}
$$

### 5.1. A sum of squares

In this calculation use the local multi-index $\mathbf b=(b_1,\ldots,b_M)$ of nonnegative integers summing to $M$. Let $Q(w;U_1,\ldots,U_M)$ denote the polarized rank-$g$ invariant $J$ on the $g$th powers of its $M$ vector arguments, with $w$ prepended to each of its $M$ determinants. Thus $Q$ is a rank-$G$ bracket of order $M$. On two disjoint lists of $M$ positions $U,V$ use the bracket polynomial
$$
 \mathcal B_{\mathbf b}(U,V)=[s^{\mathbf b} t^{\mathbf b}]\,
            Q\left(\sum_j s_j V_j;U\right)
            Q\left(\sum_j t_j U_j;V\right).
$$
It has order $2M$ and degree $g+b_j$ at each of $U_j,V_j$. It has a nonzero coefficient when every slot is old and marked in every color. Here is the proof.

Write $U_j=x+\sum_i u_{ij}z_i$ with $u_{ij}^2=0$, and similarly for $V$. For a subset $D$ of the $g$ by $M$ grid let $k_i(D)$ be its number of cells in row $i$, $a_j(D)$ its number in column $j$, and $k=\sum_i k_i(D)$. The coefficient of the product of all $u_{ij}$ **outside** $D$ in $Q(w;U)$ has the form
$$
                     c_D w_x^{M-k}\prod_i w_i^{k_i(D)}
$$
by the weight of each basis letter. It is zero for $k>M$. Here $c_D$ is real, and $c_\varnothing\ne0$ by the normalized squarefree value of $J$.

Choose such a set $D$ for $U$ and $D'$ for $V$. For all marks to occur we must have $k_i(D)=k_i(D')$ in every row. Then the coefficient from the powers of $\sum s_j V_j$ filling the missing $V$ marks, including $[s^{\mathbf b}]$, is
$$
            \left(\prod_i k_i!\right)\frac{(M-k)!}{\prod_j(b_j-a_j(D'))!}
$$
when all factorial arguments are nonnegative, and zero otherwise. The reverse coefficient has $D$ in place of $D'$. Consequently the coefficient in question is
$$
 \sum_{\mathbf k:\,|\mathbf k|\le M}
 \left((M-|\mathbf k|)!\prod_i k_i!\right)^2
 \left(
  \sum_{\substack{D:\,\mathbf k(D)=\mathbf k\\ a_j(D)\le b_j\ \forall j}}
             \frac{c_D}{\prod_j(b_j-a_j(D))!}
 \right)^2.
$$
This is strictly positive by the $\mathbf k=0$ summand. In particular the profile counts $b_j$ may be highly unequal and the number of positive entries can be anywhere from 1 to $M$.

## 6. Assigning the extra columns

Give each entry a supported label $\beta_j$ of final degree $g+d_j$.

An anchor is a supported label placed in a passive block. We use two kinds. An ordinary block is rank-$G$ polarized $J$ on $M$ anchors, each of degree $g+1$. A paired block is the order-$2M$ sum of squares in Section 5.1, with two lists of $M$ labels of degrees $g+b_i$, where $b_i\ge0$ sum to $M$ on each list. Positions with $b_i=0$ are fresh auxiliary labels. The remaining positions are anchors. Within a block an anchor spends $b_i$ of its $d_j$ excess occurrences, taking $b_i=1$ in an ordinary block. Each block has as many labels as its order and nonzero fully marked coefficient when all labels are old.

As before, **a full hit in any passive block requires every full hit in that block**. Otherwise an unhit color would need as many occurrences as the order, with strictly fewer old positions available. In a passive block with no hits every mark at each label must occur within the block. Hence all further occurrences of its anchors act as $x$. The same is true of the old labels of a paired block if all $g$ full hits occur at auxiliary positions there. Indeed in that case each color supplies $g$ copies at its full hit and must occur at all $2M-g$ remaining old positions.

Use the following allocation.

* If $r\ge 2M$, take the $t=2M\lfloor r/(2M)\rfloor$ largest entries. Make two groups of anchors using odd and even indices respectively, each split into ordinary blocks. As $t\ge r/2$, the sum of the first $t$ entries is at least $K/2$. Both groups retain at least $(K/2-1)/3-r/2$ spare occurrences after payment by (5).
* If $r<2M$ and $d_2<K/12$, divide the consecutive pairs into two groups with the smaller entries in each group summing to at least $K/10$. Indeed take the shortest initial segment reaching that threshold. Its sum is less than $K/10+K/12$, leaving more than $K/10$ by (5). Use one paired block per group, putting each pair across the two lists with equal $b_i$. There are fewer than $M$ pairs, and the sum of the smaller entries exceeds $M$ in each group. Thus we can choose $1\le b_i\le d_{2i}$ with sum $M$ in each group, with the indices matched to the original pairs. Fill the remaining positions with zeros. Each group retains at least $K/5-2M$ further anchor occurrences.
* If $r<2M$ and $d_2\ge K/12$, use just one paired block whose only two anchors are $\beta_1,\beta_2$, with $b_1=M$ and all other $b_i=0$. Each anchor retains at least $K/12-M$ further occurrences. We call this the two-anchor case.

In all three cases each group, or each anchor in the two-anchor case, retains more than $B_0/2+4M$ occurrences. Indeed the three lower bounds each exceed $2.6W$ by $K\ge32W$, $r<5W$ and $M<2G\le W/105$, while $B_0/2+4M\le2W+6+4M<2.1W$.

In every case fewer than $2M$ supported labels are nonanchors. Write $B_1$ for the order of the passive blocks. It is a multiple of $M$ and at most $r+4M$.

### 6.1. Completing the bracket

Use the four rank-$g$ tests of order $B_0$ in all. Prepend an anchor to every determinant in a fixed expansion. In the two-group cases supply the first two tests from one group and the last two from the other. In the two-anchor case use the first anchor for two tests and the second for two. The exact order of the occurrences is immaterial. No average over these assignments is needed.

There remain $Y=K-B_0-B_1$ determinants, a positive multiple of $M$. Take $Y$ slots of degree $g$ in rank-$g$ polarized $J$ blocks of size $M$. All nonanchor supported labels use one such slot apiece, and all other slots are fresh auxiliaries.

Use at most two of the $Y/M$ blocks for all nonanchor slots, prepending only anchors to every determinant of these blocks. In the two-anchor case reserve two additional all-auxiliary blocks of $M$ slots apiece, prepending $\beta_1$ alone throughout one and $\beta_2$ alone throughout the other. These assignments fit by the spare occurrences just verified. Also $Y>4M$ by $K\ge32W$, $B_0<5W$ and $B_1\le r+4M$. To the remaining all-auxiliary determinants prepend the other unused occurrences of the supported labels arbitrarily. Their number is correct because the anchors spend total excess $B_1$ inside the passive blocks.

There are precisely
$$
            |S_0|=B_1+4P_g+Y=K-d_0,\qquad h=0.
$$
Every supported label has degree $g+d_j$, so when old is positive in the profile. Every other label in $S_0$ has degree $g$. The total occupied count is $K+g-1<34W$.

## 7. A clean test always survives

Fix any coefficient with viable profile. In the two-group cases at least one entire supplying group has no full hit by the passive-block rule. Its anchors therefore supply $x$ outside their blocks, regardless of what happens to other labels.

In the two-anchor case a full hit on an anchor would force every full hit into that paired block. At most two supported labels could be full. In the all-auxiliary block reserved to that anchor, all $M$ positions are old. If the full anchor supplies $z_i$, any one of those positions with profile degree zero would supply $Z$, putting a $z_i$ into a determinant with $z_i$ already prepended. Thus all $M$ positions must be positive, giving at least $r-2+M>r$ positive old positions contrary to maximality. No anchor is full. By Section 6 even if all hits are in that paired block at auxiliary positions, the old anchors still supply $x$ outside it.

Thus at least two entire tests have every determinant prepended by $x$. They reduce to rank $g$ by the projection $x\mapsto0$ fixing the $z$ letters. All their old probes must give $Z$ up to scalar, since any extra $x$ vanishes. If such a test has $f>0$ full probes, a color hit in that test supplies at least $g+P_g-f$ copies, and only $P_g+3$ are allowed. Hence $f\ge g-3$. Since $2(g-3)>g$, at least one of the two tests has all probes clean. In this test a displaced receiver would need to supply the same $z$ twice, impossible. All designated receivers are therefore actual receivers.

Now all anchors act as $x$ outside their blocks. All supported labels are positive, so by maximality all other positions have profile degree zero. In the $Y$ blocks containing nonanchors the projection $x\mapsto0$ forces them to give all their marks, so their extra occurrences elsewhere also supply $x$. Equivalently all the other auxiliary blocks already take $Z$ in every slot, requiring each prepended argument to supply $x$ anyway. Thus every passive block contributes its nonzero fully marked coefficient, every $Y$ block its nonzero $J(Z)$, and each receiver test its nonzero prescribed $T$ coefficient. There is just the intended profile, with its given viable entries. Section 3.3 with $h=0$ gives a contradiction. This proves Theorem 1.

The smaller exponent comes entirely from Section 2. Once the simultaneous test is available, the support and allocation steps use a linear bound in $P_G+P_g+G$. A test (2) with $P_N=O(N)$ in both ranks would therefore give a linear sufficient bound on $\lambda_{a-1}$. Section 2.1 alone gives such a cost for a fixed number of vector outputs per color. The step still needed is an equally economical construction on vector inputs.

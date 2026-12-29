# A quadratic bound on the penultimate row for varying gaps

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

Let $g=b-a\ge3$, $G=g+1$ and $\lambda\vdash ab$. Pad by zeros to $a$ rows if needed. Define
$$
 \mathcal M=\operatorname{Av}_b
                  \prod_{\alpha=1}^g\prod_{i=1}^a E_{u_\alpha i},
   \qquad E_{ji}=X_j\cdot\partial_{X_i}.
$$
Here $X_i$ are the old vector slots, $u_\alpha$ the new slots, and we average over all $b$ labels. This equivariant linear map sends $\operatorname{Sym}^a(\operatorname{Sym}^b V)$ to $\operatorname{Sym}^b(\operatorname{Sym}^a V)$.

**Theorem 1.** Suppose $a\ge2$ and $\lambda$ has at most $a$ parts. Then
$$
            \boxed{\lambda_{a-1}\ge225G^2
                \quad\Longrightarrow\quad
            \mathcal M\ \text{is injective on type }\lambda.}
$$
In particular $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$ in this range, with no lower bound on $\lambda_a$. For longer diagrams the source is zero by Pieri. The numerical bounds are deliberately coarse. In asymptotic terms this includes gaps tending to infinity with $g=o(\lambda_{a-1}^{1/2})$. For fixed $g$, the [fixed-gap proof](../fixed-centers/Proof.md#1-result) treats every fixed distance from the bottom with unspecified thresholds. The present proof for distance one uses only its initial-minor observation and coefficient rule. No result on the canonical Foulkes–Howe map is asserted.

For example choose any $g\ge3$, $a\ge225G^2$ with $b=a+g$ even, and
$$
          \lambda=((b+2)^{b/2}, b^{a-1-b/2},0).
$$
This has unboundedly many parts different from $b$ and a nonzero source. More generally when every part and $b$ are even and the height is at most $a$, halve the diagram and assign each column's boxes to consecutive slots cyclically through the $a$ slots, continuing from one column to the next. Take the product of the corresponding initial minors. Each slot occurs $b/2$ times. Square the product and average over slots. A generic real evaluation is positive and the highest weight is $\lambda$.

The proof tests a hypothetical kernel vector by products of determinant differentials, each omitting one old slot. We first bound the number of different slots that can be omitted. We then fix a total order and choose a surviving product using as many slots as possible. A label omitted many times can supply one column to many larger determinants. When no single label suffices, we average over several labels and force them to supply the same coordinate. The two constructions are in Sections 5 and 6.

## 1. Ordinary profiles and transfers

It suffices by functoriality of the slot operations to work in the stable letter dimension for this type. Take a hypothetical nonzero symmetric letter highest vector $F$ in the kernel, of type $\lambda$, in a letter space with $a$ coordinates. Let $n=a-1$. The commuting signed complementary determinants $[i]$ on the old letters are as in the fixed-gap proof, now in rank one. Thus $[i]$ is the determinant differential on the first $n$ coordinates on every slot but $i$, with the sign of bringing $i$ to the front. In particular
$$
                  \sum_i E^0_{ui}[i]=0,                               \tag{1}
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

The area bound $\lambda_{a-1}\le ab/(a-1)\le 2b$ implies $a\ge (225/2)G^2-g$. In particular $a-1>G$. Since $ab/(a-1)=b+1+G/(a-1)$, integrality gives $b\ge225G^2-1$. All tests below have order at most $201G^2$ and use at most $202G^2$ labels.

### 1.1. The receiver and donor labels

Use $g$ designated receivers $u_i$ of degree $p$ each and a set $T$ of $d_0-1$ additional labels. At the designated receiver set we will force a specified mark set $L_y$ at every $y\in T$. Its size equals the degree at that position. Each color is absent at exactly $p-1$ of these positions, and each position lacks at most $g-p+1$ colors.

Take $p=3,d_0=7$. Divide the colors as evenly as possible into three groups. In each of two rounds use three labels, marking the complements of the groups. Each group has size at most $g-2$, and each color occurs four times.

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

### 1.2. Recovering a coefficient

If a term with nonzero scalar coefficient has donor sets $R_\alpha$ and its profile extends to a viable profile by adding $gh$ units on labels outside $S_0$, allowing repetitions, this is impossible. For each $j\in R_\alpha$ choose the cofactor differential vector with
$$
             c_{\alpha j}\cdot\partial_j=[l_{\alpha j}],\qquad
             c_{\alpha j}\cdot\partial_i=0\quad(i\in S_0\setminus\{j\})
$$
using the first $n$ rows, where $l_{\alpha j}$ is one of those outside labels with the chosen repetitions. This is the Laplace cofactor of slot $j$ in that determinant. Substitute $u_\alpha=\sum_{j\in R_\alpha}\tau_{\alpha j} c_{\alpha j}$ and take the coefficient of the product of all the parameters. This selects exactly the indicated transfers without further changes of marks. All operators commute. We obtain the nonzero old coefficient times its viable extension acting by determinants on $F$, a contradiction. This is the [cofactor argument](../fixed-centers/Proof.md#9-recovering-a-single-coefficient).

## 2. A test built from high-degree symmetric tensors

Work in dimension $N=g$ or $G$ with the $z_i$ basis and, for $N=G$, the additional vector $x$. Write $A_0$ for the product of these $N$ basis vectors in $\operatorname{Sym}^N E$, with $Z=z_1\cdots z_g$ in rank $g$. A probe is a separate input from $\operatorname{Sym}^N E$. Call it clean at $A_0$ and exceptional when varied arbitrarily. Polarize repeated uses of a single variable $A$ into distinct probes and finally restrict each probe to a vector raised to the $N$th power. A fully marked old label of degree $N$ supplies $A_0$ up to scalar in rank $G$. In rank $g$ this assertion uses the projection described in Sections 5 and 6.

Choose **one** even integer $M=p_*-1<2G$ with $p_*$ the least prime greater than $G$, using Bertrand's postulate. Both ranks use this $M$.

### 2.1. A linear functional on a probe

There is an $\mathrm{SL}(E)$-invariant polynomial $J$ of even degree $M$ on $\operatorname{Sym}^N E$ with $J(A_0)\ne0$. The squarefree coefficient of the $M$-th power of an $M$ by $M$ determinant is nonzero by the truncated-polynomial proof of [Transfers, Lemma 2](../disjoint-transfer/Transfers.md). Extract the product of all entries of its last $M-N$ rows. The result on the remaining rows has $M$ columns of degree $N$ and transforms by $\det^M$, by Laplace expansion in each determinant. It still has a nonzero coefficient on the product of all remaining entries. Polarizing each column into a tensor argument and evaluating on $A_0$ in every column gives that coefficient times a nonzero scalar. Diagonal restriction to one argument gives $J$.

Scale $J$ so that $J(A_0)=1$. Set
$$
                      D_A(B)=\tfrac1M\,dJ_A[B].
$$
This is a polynomial of degree $M-1$ in $A$, linear in $B$, and transforms by $\det^M$ when both arguments change together. The determinant-one diagonal torus fixes $A_0$, so $D_{A_0}$ vanishes on all monomials other than $A_0$. On $A_0$ it is one by Euler's identity. In vector coordinates $D_{A_0}(v^N)$ is a nonzero multiple of the product of the coordinates.

Here and below repeated vector arguments are tested on symmetric tensors by polarization.

Construct the following operator on $\operatorname{Sym}^2 E$. Contract its argument into two indices of the dual tensor $D_A$, then contract the remaining $N-2$ covector indices into $A$, leaving two vector indices. Call this operator $B_A$. At $A_0$, $B_{A_0}$ kills each basis square and multiplies every mixed product of two distinct basis vectors by the same nonzero constant $\kappa$. In fact only the complementary $N-2$ basis indices can occur in the contraction on a mixed product, and they occur with positive coefficients. Hence
$$
                     P_A=J(A) I-\kappa^{-1}B_A
$$
projects to basis squares at $A_0$. This is equivariant up to the factor $\det^M$ by contraction, and costs $M$ probes after polarization. We also use it on two ordered tensor indices by symmetrizing the input and including the symmetric output. Each use has its own probes.

### 2.2. Two low-rank corrections

The corrections in this section will be used only in the first quadratic projection at each receiver. We need it when $g=3$, so $M=4$. In rank three it kills the first variation of the projection along a pure cube. In rank four it kills a particular mixed second variation.

Write symmetric tensors as polynomials in the basis letters $v_1,\ldots,v_N$. Let $H(A)$ be the determinant of the Hessian matrix of $A$, scaled so that $H(A_0)=A_0^{N-2}$. It transforms by the extra factor $\det^2$. Its derivative at $A_0$ in a monomial direction $v^d$ of degree $N$ is
$$
 dH_{A_0}[v^d]=
     \left(N-\sum_i d_i(d_i-1)\right) A_0^{N-3} v^d .                   \tag{2}
$$
Indeed the Hessian at $A_0$ is $A_0\operatorname{diag}(1/v_i)(\mathbf1\mathbf1^{\mathsf T}-I)\operatorname{diag}(1/v_i)$. The inverse of the middle matrix is the all-ones matrix divided by $N-1$, minus the identity. The determinant derivative gives (2).

In rank three replace $A$ in the first projection by
$$
                 L(A)=\big(9J(A)^2 A-H(H(A))\big)/8 .
$$
It has degree nine, transforms with extra factor $\det^8$, and fixes $A_0$. On any $v_i^3$ the two Hessian derivatives give $(-3)^2=9$ and the derivative of $J$ is zero. Thus $dL_{A_0}[v_i^3]=0$. The resulting projection has $9M$ probes and twist $\det^{9M}$.

In rank four write $D_A(\partial)$ for the constant-coefficient differential associated to $D_A$, rescaled by the fixed factor that makes $D_{A_0}(\partial)=\prod_i\partial_{v_i}$. Put
$$
     U(A)=\frac{D_A(\partial)H(A)}{16},\qquad
     L(A)=\frac{dU_A[U(A)]+5J(A)^3 A}{12}.
$$
These are equivariant up to $\det^6,\det^{12}$ and of degrees seven and thirteen respectively. Both fix $A_0$, since $\prod_i\partial_{v_i} A_0^2=16 A_0$ and $dU_{A_0}[A_0]=7 A_0$. For $w=v_i^3v_j$, $i\ne j$, the derivative of $D_A$ along $w$ at $A_0$ vanishes. Indeed $d^2J_{A_0}[w,-]$ can pair only with a monomial of exponent $2\mathbf 1-\deg(w)$ by the diagonal torus, and one exponent is negative. By (2) we have
$$
         dU_{A_0}[w]=-2\left(\prod_k\partial_{v_k}\right)(A_0 w)/16=-w .
$$
Differentiating $dU_A[U(A)]$ now gives $6(-w)+w=-5w$ at $A_0$ by homogeneity. Hence $dL_{A_0}[w]=0$. The corrected projection $Q_A=P_{L(A)}$ has $13M$ probes and twist $\det^{13M}$.

For any of these projections (corrected or ordinary) a single probe $v_i^N$ among clean probes gives zero for $N\ge4$. A diagonal change of basis requires a matrix-entry weight $N e_i-\mathbf 1$ in the endomorphisms of the tensor square, but $N-1>2$. This means $dQ_{A_0}[v_i^4]=0$ in rank four. In the corrected rank-four case we also have
$$
                  d^2 Q_{A_0}[v_i^4,\,v_j A_0/v_k]=0\qquad (j\ne k).
$$
Indeed along the elementary shear $v_k\mapsto v_k+s v_j$ the derivative at the transformed $A_0$ on the transformed $v_i^4$ stays zero by equivariance. Differentiating in $s$ leaves only the displayed term and, if $i=k$, the derivative along $4v_i^3v_j$, already zero. These derivative identities hold equivalently for the polarized projection with the indicated exceptional probes and all others clean.

### 2.3. The receiver test

Use the designated $u_i$ and $T$ from Section 1.1. Make $g$ lists of length $d_0=7$, one per color. The list for $i$ begins with three copies of $u_i$ and ends with the four $y\in T$ for which $i\in L_y$, in any fixed order. When $N=G$ add one extra list of seven vector arguments.

In each of the first $g$ lists apply the quadratic projections to the indicated positions in the order
$$
                     12,\ 23,\ 12,\ 34,\ 45,\ 56,\ 67 .
$$
For $g=3$ only, use the corrected projection of Section 2.2 in the first operation of each list. Each operation has separate probes, of which there are in total
$$
       P_0=\begin{cases}
             7gM&g\ge4,\\
             15gM&g=3,\ N=3,\\
             19gM&g=3,\ N=4 .
            \end{cases}
$$
Thus $M\mid P_0$ and $P_0\le15G^2$. Finally, in each of the seven positions take the determinant across the $N$ lists, with a fixed order of arguments. This gives order $P_0+d_0$.

At clean probes, each of the first $g$ lists contributes only on seven copies of the same basis letter, since each projection retains equal letters and kills distinct ones. In rank $G$, the seven determinants then require the extra list to supply $x$ at every position when $u_i=z_i$. Thus at $u_i=z_i$ this polynomial is a nonzero constant times the product of the specified coordinate evaluations on $T$ and, when $N=G$, the $x$ coordinate on each extra argument. We next give the precise vanishing conditions when some $u_i$ are old. Each statement is coefficientwise, after expanding all old columns in the commuting mark variables.

**Rank $G$.** Give a probe a cost of one for a full hit, or the number of missing marks for an old probe. Thus a clean probe has cost zero. For a receiver supplying three distinct letters, the projections on its list need cost at least two. If the cost is exactly two, there can be no full hit on these probes.

To see this, the first projection must have an exceptional probe, since a clean projection kills a mixed pair. A sole full hit in any one projection kills it by weight as in Section 2.2. If there is just one unit of cost, from a missing mark, the remaining operations $23,12$ are clean and force the first three indices to agree. The exceptional projection would thus have to take a mixed pair to the square of the third letter, a weight change with a gain of two. One missing mark only changes a $z_i$ to $x$. Such a weight change is impossible. This use of weights follows from equivariance under diagonal matrices, since clean probes account for the entire determinant twist.

With total cost two including a full hit, the only remaining possibility is that both exceptions occur in one projection. Two distinct full hits would leave a deficit of two at each of $G-2$ letters, beyond the two available input indices. A full hit and one missing mark have a gain at the full letter of at least $G-2$, impossible for $G>4$. For $G=4$ the mixed second derivative in Section 2.2 gives zero, since this must be the first projection. This proves both claims.

**Rank $g$.** We use projections of old columns by
$$
              x\longmapsto-\sum_i \rho_i z_i,\qquad z_i\longmapsto z_i .
$$
If the displaced receiver has old degree zero in the profile, its three $z$ letters are distinct. It therefore needs at least one exceptional probe in its first projection, for any $\rho$. If this is the sole exception in the list and is a full hit, the result is zero by Section 2.2, including in rank three.

If $\rho_i^2=0$ for each $i$, two additional conclusions hold.

* One exceptional old probe does not suffice for a receiver of old degree zero. After projection its tensor contains at most two of any given letter, one directly and one via $\rho_i$. Compared with the clean probe $Z$ it can increase the exponent of any letter by at most one. As above, a gain of two is necessary when only the first projection has an exception.
* At clean probes any displaced receiver is killed. Indeed no letter can occur three times after projection.

Both conclusions also hold after multiplication by a factor $H$ satisfying $H\rho_i^2=0$ for all $i$, since every excluded monomial vanishes after this multiplication.

## 3. A quadratic support bound

Use $P_0$ for the rank-$G$ probe count in this section. All probe sets in different factors are disjoint, including when the same vector argument occurs in more than one factor. A full hit means that a label is one of the actual receiver positions. First suppose a viable profile has support at least
$$
                  H_0=P_0+d_0 M
$$
and at least $d_0$ pairs. Use the rank-$G$ receiver test of Section 2.3. Supply its $d_0$ extra arguments from distinct labels $\beta_j$ and for each multiply by $D_A(\beta_j^G)$ with separate probes. In total there are $P=P_0+d_0(M-1)$ probes and $d_0$ labels of degree $G+1$. Thus $K=P+2d_0$, $|S_0|=P+d_0=H_0$, and $h=0$.

Consider a surviving term with a wrong receiver set with $j>0$ displaced $u_i$. Let $f,\ell$ count full hits in probes and at $\beta$ labels, and let $k$ displaced $u_i$ have at least two $x$ letters. Every old probe has at least one $x$, and every old $\beta$ at least two. The total $x$ degree $P+2d_0$ leaves at most $f+2\ell-2k$ extra $x$ letters on old probes. Thus, including full hits, the total probe cost $e$ is at most $2f+2\ell-2k$. The $j-k$ remaining displaced receivers are squarefree, requiring at least two units each by Section 2.3. Also every full $\beta$ requires an exceptional probe among its own functional's probes since $D_{A_0}$ kills a pure basis power. Thus
$$
             2(j-k)+\ell\le e\le2(f+\ell-k)\le 2(j-k).
$$
Therefore $\ell=0$, $f=j$, and each of the $j-k$ squarefree displaced receivers uses exactly two units with no cost elsewhere. Since $j>0$, at least one has a full hit in its list, impossible by Section 2.3.

At the designated receivers all probes and all $\beta$ must be fully marked by the same $x$ count, and the $T$ marks are forced. This gives a nonzero coefficient with $P$ singletons and $d_0$ pairs. It is viable by assumption, contradicting cancellation with $h=0$. Consequently a viable profile of support at least $H_0$ has at most six pairs.

Now suppose there is a viable profile of support at least $S=40G^2$. Among profiles with support size $s'\ge H_0$ maximize
$$
                       \min(s',S)+10Gq,
$$
where $q$ is the pair count. Trim excess singletons to obtain $s'\le S$. We have $s'\ge S-60G>H_0+10G$ since $H_0\le15G^2+14G$ and $G\ge4$. Hence any viable profile of support greater than $s'-10G$ has at most $q$ pairs.

Repeat the rank-$G$ test with $q$ labels $\beta$ as above and $X=d_0-q$ extra arguments supplied by distinct singleton labels. Pad by copies of $J$ so that the number $P$ of probes is the largest integer at most $s'-q-GX$ congruent to $P_0+q(M-1)$ modulo $M$. Indeed $s'-q-GX\ge40G^2-67G-6>15G^2+12G\ge P_0+q(M-1)$. Now
$$
         K=P+2q+X,\qquad |S_0|=P+q+X,\qquad h=X.
$$
Each surviving term has support at least $P+q-g>s'-10G$, hence has at most $q$ pairs. Use $j,k,\ell$ as before. The $q-\ell$ old $\beta$ already give that many pairs. Thus at most $\ell-k$ old probes can be exceptional. Including full probe hits gives a budget of at most $j-k$. Each squarefree displaced receiver needs at least one exceptional probe in its first projection and each full $\beta$ needs one in its own functional. Thus
$$
                            j-k+\ell\le j-k.
$$
It follows that $\ell=0$ and $k=0$. If $j>0$, the only exceptions are full hits and each list for a displaced receiver has just one. A sole full hit in a projection gives zero by Section 2.2. Thus $j=0$.

At the designated receivers all probes are clean by the pair bound. The test forces the prescribed marks on $T$ and all the extra arguments to supply $x$. The functionals force all marks at $\beta$. This nonzero coefficient has $q$ pairs and $P+X$ singletons and extends by $gX$ new singleton positions because $P+q+GX\le s'$. This contradicts cofactor recovery. We have proved
$$
                     \boxed{\text{Every viable support has size }<40G^2.}
$$
Both tests have order below $41G^2$, and the labels outside $S_0$ needed for cancellation and recovery fit by the area bound.

## 4. A profile at fixed order

From here on $P_0$ denotes the rank-$g$ probe count. Let $K$ be the least integer at least $200G^2$ congruent to $d_0$ modulo $M$, so $K<201G^2$. Among viable profiles of order exactly $K$ choose one of maximum support size $r$. It exists by downward closure and $K\le\lambda_n$. Its positive entries are $d_1,\ldots,d_r$. Write $m=\max_j d_j$. By Section 3, $r<S$.

### 4.1. The last row

More generally every old rank-one profile of order $t\le\lambda_a$ is viable. Suppose the product of the indicated old differentials kills $F$. The letter raising operators $\sum_j X_{ij}\partial_{X_{aj}}$ for $i<a$ kill $F$, so conjugating the differential by their exponentials preserves this assertion. On the commuting derivatives this replaces each of the first $a-1$ rows by that row plus an arbitrary multiple of the last. Equivalently each $[i]$ becomes, up to one common sign, the determinant differential with its $i$th column replaced by a fixed vector $v$ whose last entry is one. Indeed subtract its first coordinates times the last row to bring $v$ to the final basis vector. The common orientation sign is $(-1)^{a-1}$ by comparing the cofactor sign $(-1)^{a+i}$ with the omission sign $(-1)^{i-1}$. By homogeneity the product annihilates $F$ for all $v$.

Its coefficients as a polynomial in $v$ are commuting differential operators annihilating $F$. Substitute $v=\sum_j\partial_{X_j}$, composing the new operators on the left. In every determinant only the omitted column contributes by alternation. This gives the full determinant differential to the $t$th power annihilating $F$. The factorial inner product excludes this, since $F$ is divisible by the $t$th power of the full determinant by the initial-minor expansion. This proves the claim. If $\lambda_a\ge S$, choose $S$ distinct entries equal to one. This contradicts Section 3. Hence $\lambda_a<S$.

There are two cases. For $r<M$ with $m\ge24G^2$ use Section 5. In all other situations use Section 6.

## 5. A single large entry

Write $q=r-1$, with the largest entry $m$ at label $c$ and the other positive entries $d_j$ at labels $\beta_j$, renumbering as needed. Put $B=K-m$.

Let $0\le\delta<M$ be such that $M\mid B+\delta$. Put
$$
                      P=m-\delta-d_0-q .
$$
Then $P-P_0-q(M-1)$ is divisible by $M$, since $M\mid K-d_0$ and $M\mid B+\delta$. This difference is at least $g+2$ because
$$
            m-\delta-d_0-P_0-qM\ge 24G^2-2G-7-15G^2-4G^2>g+2.
$$

Take the product of the rank-$g$ test of Section 2.3, a factor $D_A(\beta_j^g)$ for each $j$ with its own $M-1$ probes, and enough copies of $J$ on separate probes to bring the probe count to $P$. Call these last copies the padding. Prepend $c$ to every determinant, raising the rank to $G$. There are $P+d_0+q=m-\delta$ such determinants.

Take $B+\delta$ other labels of degree $g$, denoted by $y$ and distinct from $T$, in blocks of $M$, each block giving the multilinear polarization of $J$ in rank $g$. In each summand of a determinant expansion of their product, prepend to these $B+\delta$ determinants the labels $\beta_j$ each $d_j$ times, and $c$ another $\delta$ times, in any fixed order. The only property of this assignment we need is that when each $y$ supplies $Z$, the result is a nonzero constant times the product of the $x$ coordinates of the prepended arguments. Indeed each determinant with all its other entries in the $z$ space uses just the $x$ coordinate of the prepended argument. The scalar for the product of the blocks is then the original polarization on clean inputs.

The total order is $K$. The column degrees at $c,\beta_j$ are respectively $m,g+d_j$. We have
$$
                  s=1+q+P+B+\delta=1+K-d_0,\qquad h=1 .
$$

### 5.1. Forcing the receiver set

If $c$ is an actual receiver, say $z_i$, then every old padding label has positive old degree in a nonzero term. Indeed a label with old degree zero supplies $Z$, and the $z_i$ factor must fall into a determinant already containing $z_i$. Each old $\beta_j$ also has positive degree. At most $g-1$ of these positions can be actual receivers. This gives at least $q+g+2-(g-1)>q+1$ positive entries, impossible.

Thus $c$ is old and has positive degree since $m>g$. In the determinants prepended by $c$ in the first product of Section 5, before Section 5.1, write $c=x+\sum_i\rho_i z_i$, with $\rho_i^2=0$. Subtracting multiples of $c$ from the remaining columns reduces these determinants to rank $g$ via the projection
$$
                   x\longmapsto-\sum_i\rho_i z_i,\qquad z_i\longmapsto z_i .      \tag{3}
$$
This substitution is polynomial in the square-zero variables and applies also to symmetric tensor arguments by linearity. In particular any old probe of degree zero in the old profile is clean up to its nonzero mark scalar.

Let $j$ designated receivers be old, $\ell$ actual receivers be at $\beta$ labels, and $k$ of the $j$ displaced receivers have positive old degree. In addition to $c$ and the $q-\ell$ old $\beta$ labels at most $\ell$ positions can be positive. Thus $k\le\ell$. At most $\ell-k$ old probes are exceptional, and at most $j-\ell$ probes are actual receivers. Section 2.3 needs at least one exceptional probe in each of $j-k$ separate lists. One alone is insufficient at $\rho_i^2=0$, so $j=k$ and all probes are clean. Section 2.3 now gives $j=0$.

All surviving terms now have the prescribed receiver set. By maximality, only $c$ and the $\beta$ labels have positive old degree. Thus all probes are clean, the $T$ marks are forced by Section 2.3, and the $y$ labels are fully marked.

### 5.2. Recovering the profile

Use the entire old column $x+\sum_i t_{ij}z_i$ at $\beta_j$, so the auxiliary blocks on $y$ contribute just a nonzero scalar. In the rank-$g$ test the tensor there is
$$
                        \left(\sum_i(t_{ij}-\rho_i)z_i\right)^g .
$$
Applying the clean functionals $D_Z$ gives the following entire dependence on the mark variables of $c$ and the $\beta$ labels, up to a nonzero scalar independent of those variables.
$$
                              \prod_{i,j}(t_{ij}-\rho_i).
$$
The empty product covers $q=0$. For each color either $c$ is unmarked, or exactly one $\beta_j$ is unmarked with the opposite sign. All factorials are already included, since this was computed on the actual columns.

Cancel the common and $T$ transfers by Section 1.1 and restrict the remaining receivers to the first $n$ coordinates. Since $h=1$, each color has exactly the one donor just described. Put
$$
                        B_*=[c]^{m-g}\prod_j[\beta_j]^{d_j}.
$$
The equation $G_0=0$ becomes, after removing the nonzero constant,
$$
            \prod_{i=1}^g\left(E^0_{u_i c}[c]
                     -\sum_j E^0_{u_i\beta_j}[\beta_j]\right)B_*F=0.          \tag{4}
$$
Zero old differentials can be included. In applying (1) to each factor, any term using a determinant outside $\{c,\beta_1,\ldots,\beta_q\}$ vanishes **in the full product**. Its profile has total order $K$ and support at least $q+2$ since $m>g$ and each $d_j>0$. The transfers commute with all the old differentials. Thus (4) gives
$$
                  2^g\left(\prod_i E^0_{u_i c}\right)
                           [c]^m\prod_j[\beta_j]^{d_j}F=0 .                  \tag{5}
$$

The determinant product in (5) is viable. At slot $c$ its degree in the first $n$ letters is at least $b-\lambda_a-B$, because at most $\lambda_a$ copies of the last letter can be present and only $B$ of the determinants use $c$. By Section 4.1, $\lambda_a<S$. Thus $b-\lambda_a-B\ge g$ by $b\ge225G^2-1$ and $B\le201G^2-24G^2$. Each transfer in (5) has a fresh receiver and a strictly positive donor degree. If needed decompose by the last-coordinate degree at $c$, which these restricted transfers preserve. The transfers are injective, a contradiction.

## 6. Distributing the columns

We assign a label $\beta_j$ to each positive entry. Its total degree will be $g+d_j$, so whenever it is old its profile entry is automatically positive. We divide these labels into two sets. A **passive** label supplies all its marks to a separate factor described below, at the designated receivers. Some of its remaining occurrences may be prepended to determinants in the receiver test of Section 2.3. An **active** label enters an individual functional alongside the receiver test. Let $t$ be the number of passive labels and $\ell=r-t$ the number of active labels.

In rank $g$ take the receiver test and one factor $D_A(\beta_j^g)$ with fresh probes for each active label. Call their product $R$. Its order and probe count are
$$
                  B_0=P_0+d_0+\ell M,\qquad P_R=P_0+\ell(M-1).
$$
We shall have $\ell<M$, hence $B_0<19G^2+7<20G^2$. We now give the passive factors, of total order $B_1$, and specify how many further occurrences of each passive label are available. All probe lists are disjoint.

**Case A, $r\ge M$.** Choose $t=M\lfloor r/M\rfloor$ largest entries as passive. Then $t\ge r/2$. On each block of $M$ passive labels take the polarization of $J$ in rank $G$, using these very labels to degree $G$ each. Thus $B_1=t$, with no extra probes. The remaining occurrence count at each passive label is $a_j=d_j-1$.

When all labels of a block are old, its factor uses every $z$ mark on every one of them. Indeed each color needs $M$ copies and each old label supplies at most one. The factor is nonzero by the clean value of $J$. If some label in such a block is a full receiver, **all $g$ full receivers must be in that one block**. Otherwise an omitted color would require $M$ marks among fewer than $M$ old labels. In the block with all $g$ full hits, each color already occurs $G$ times in its pure receiver. Hence it occurs in exactly $M-G$ old positions of the factor. Of the $M-g$ old positions just one per color can still supply that color elsewhere.

**Case B, $r<M$ and $m<24G^2$.** Select all entries at least $2M$, dropping one of them if necessary to make their count even. These are the passive labels. Match them in pairs. For a pair $\beta,\gamma$, take in rank $g$ the product $D_A(\beta^g)J$ with $2M-1$ fresh probes, prepending $\gamma$ to all $2M$ determinants. Multiply by a separate copy interchanging $\beta,\gamma$. This gives $B_1=2Mt$ with $t(2M-1)=B_1-t$ extra probes. Each passive label occurs $g+2M$ times in its pair factor, leaving $a_j=d_j-2M$ occurrences.

If both labels are old and the probes supply $Z$, write $\beta=x+\sum_i t_i z_i$ and $\gamma=x+\sum_i v_i z_i$. Prepending $\gamma$ projects $x$ to $-\sum_i v_i z_i$ and fixes all $z_i$, by subtracting a multiple of $\gamma$ from every other column. The pair factor is therefore a nonzero constant times
$$
                \prod_{i=1}^g(t_i-v_i)(v_i-t_i)
                =2^g\prod_{i=1}^g t_i v_i .
$$
Thus every mark on both labels is used. A full hit at $\gamma$ is impossible in a viable term. If it supplies $z_i$, every one of the $2M-1$ corresponding probes must be either a full hit or an old positive position. Indeed an old position of profile degree zero supplies $Z$, with one $z_i$ that must enter a determinant already containing $z_i$. Together with the $r$ positive-profile labels $\beta_j$, this gives at least $r+(2M-1)-g>r$ positive old positions, contrary to maximality. The same holds for a full hit at $\beta$.

### 6.1. Prepending the columns

Choose nonnegative integers $n_j$ on the passive labels such that
$$
             \sum_j n_j=B_0,\qquad n_j\le\max(a_j-1,0).
$$
In particular **every label used to prepend in $R$ has a further occurrence reserved outside $R$**. To check existence in Case A, the selected largest entries have sum at least $K/2$, so the available capacity is at least
$$
                K/2-2t>20G^2>B_0.
$$
In Case B the unselected entries have sum at most $m+2M^2$. The capacity is thus at least
$$
         K-m-2M^2-(2M+1)t > 160G^2-2G>B_0.
$$
This also proves that Case B has passive labels. In both cases $\ell<M$.

Use independent scalar indeterminates $s_j$ on the labels with $n_j>0$ and put
$$
                          w=\sum_{n_j>0}s_j\beta_j.
$$
In every determinant of $R$ prepend the **same** $w$, then take the coefficient of $\prod s_j^{n_j}$. This averages over assignments of the prescribed counts up to a nonzero multinomial constant. Using a common vector before coefficient extraction is essential for the projection argument below.

Put $Y=K-B_0-B_1$. This is nonnegative and divisible by $M$. Introduce $Y$ further degree-$g$ labels $y$ in blocks of $M$, each giving the polarized $J$ of rank $g$. In any fixed bracket expansion prepend to these $Y$ determinants the active labels $\beta_j$ each $d_j$ times and the passive labels each $a_j-n_j$ times. The counts sum to $Y$. Every occurrence reserved above is used here. When all $y$ give $Z$, this product is a nonzero constant times the product of the $x$ coordinates of the prepended arguments. This follows determinant by determinant because the other columns lie entirely in the $z$ space.

Multiply these three parts, the modified $R$, the passive factors and the blocks on $y$. The order is $K$, and every $\beta_j$ has degree exactly $g+d_j$. The number of roles outside the designated receivers and $T$ is
$$
            |S_0|=r+P_R+(B_1-t)+Y=K-d_0,\qquad h=0 .
$$
Apart from the $\beta_j$, all positions of $S_0$ have degree $g$. In particular all labels needed fit, with total occupied count $K+g-1$.

### 6.2. Forcing the receiver set

Consider a nonzero coefficient with viable profile. Let $j$ designated receivers be old, let $f$ of the actual receivers be at labels $\beta$, and let $k$ of the displaced designated receivers have positive profile entry. The $r-f$ surviving old $\beta$ have positive entries. By maximality at this exact order, at most $f$ other old positions can be positive. Thus $k\le f$.

First treat $w$ in $R$ as an arbitrary vector with nonzero coordinate $w_x$ at $x$. Every determinant with first column $w$ is $w_x$ times a rank-$g$ determinant after the substitution
$$
                      x\longmapsto-\sum_i(w_i/w_x)z_i,\qquad
                      z_i\longmapsto z_i .
$$
Here $w_i$ is the coordinate at $z_i$. Any probe of the receiver test with profile entry zero gives the clean tensor up to scalar. There are at most $f-k$ positive old probes and at most $j-f$ full probe hits. Thus at most $j-k$ exceptional probes occur. Each of the $j-k$ displaced receivers with old degree zero requires at least one exceptional probe in its first projection by Section 2.3. This requirement holds first for independent $w$ with $w_x\ne0$ and hence everywhere by polynomial continuation. We fix marks at the displaced receivers and at the probes of the receiver test only, leaving the shared $\beta$ arguments unexpanded.

All these bounds must be equalities. Thus all $j-f$ full hits outside the $\beta$ labels and all $f-k$ positive old positions outside the $\beta$ and the displaced receivers occur among the probes of the receiver test, one exception in each of the $j-k$ indicated lists. A sole full hit there gives zero by Section 2.3, so $j=f$. In particular, all extra probes in Case B and all $y$ have old profile degree zero and supply $Z$. Every reserved occurrence therefore excludes a full hit at its label, since the corresponding $y$ determinant would have every column in the $z$ space. Thus the common column $w$ uses old labels only and $w_x=\sum_{n_j>0}s_j$.

Let $H$ be the product of the passive factors, after the substitutions just described, retaining the square-zero marks on the old passive labels. Then
$$
                              H w_i^2=0\qquad(1\le i\le g).
$$
Indeed in Case B every mark on the passive labels is used, and in Case A at most one unused mark per color remains in each monomial of $H$ across **all** old passive labels. This last assertion includes the possibility that a single passive block contains all $g$ full receivers. Since every term of $w_i$ is an old passive mark times a scalar, $w_i^2$ requires two unused marks of the same color.

Work over the rational function field of the $s_j$, where $w_x$ is invertible. With $\rho_i=w_i/w_x$, the final two conclusions of Section 2.3 now apply after multiplication by $H$. One exceptional old probe per list does not suffice, so $j=k$. With no exceptional probes, any displaced receiver gives zero as well. This vanishing holds before taking the coefficient of $\prod s_j^{n_j}$, and thus also afterwards. We conclude $j=0$.

### 6.3. Recovery at the designated receivers

Every $\beta_j$ is now old and hence positive, so by maximality every other old position has degree zero in the profile. In particular all probes are clean and every $y$ supplies $Z$. Each passive factor has nonzero fully marked coefficient and uses every passive mark. Thus after multiplication by the passive factors the common column behaves exactly as $(\sum s_j)x$. Its coefficient extraction supplies the nonzero integer
$$
                         \frac{B_0!}{\prod n_j!}.
$$
The receiver test forces precisely the prescribed $T$ marks. Every active functional is evaluated on $(\sum_i t_{ij}z_i)^g$, giving a nonzero scalar times $\prod_i t_{ij}$. The auxiliary $y$ blocks use only $x$ coordinates of the prepended arguments. Hence the only surviving marks are the prescribed ones with all $\beta_j$ fully marked. Their coefficient is nonzero. This calculation uses the actual columns, so all multiplicities from repeated appearances of the same label are included.

The profile is exactly $(d_1,\ldots,d_r)$, viable by choice. Since $h=0$, cancellation of common and $T$ transfers leaves this nonzero old differential applied to $F$ equal to zero. This contradiction proves the theorem.

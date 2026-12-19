# Veronese transfers and the ordinary Foulkes comparison

Research draft, 19 December 2026. Independent mathematical review is pending. Work in characteristic zero, extending scalars to the complex numbers.

## 1. Inserting sites of equal degree

Let $V$ be a nonzero finite-dimensional letter space, $V_t=\operatorname{Sym}^t V$. Write a generator of $V_t$ as a bracket $[x^\alpha]$ with $|\alpha|=t$. Products of brackets are commutative. Keep a separate symmetric power, called the donor, in letters $u$. Consider the operators
$$
 A_t=\sum_{|\alpha|=t}\frac{t!}{\alpha!}
                   [x^\alpha]\partial_u^\alpha,\qquad Z_t=A_t/t
                    \qquad(t\ge1).                                  \tag{1}
$$
They commute and are equivariant for $\operatorname{GL}(V)$ by polarization. One application consumes $t$ letters from the donor and creates one site of degree $t$.

**Theorem 1.** Suppose $\dim V\ge2$, $b,r\ge0$, $t,z\ge1$. Then
$$
 A_t^z:V_{r+tz}\otimes\operatorname{Sym}^b V_t
              \longrightarrow V_r\otimes\operatorname{Sym}^{b+z} V_t
 \quad\text{is injective precisely when}\quad
                  \boxed{r\ge b}.                                   \tag{2}
$$
In dimension one the map is always injective.

At $t=1$ the operator is the lowering operator of the usual two-position $\mathfrak{sl}_2$ action. For $t>1$ an old bracket and a new one of degree $t$ are still indistinguishable. Applying the one-step bound repeatedly would require $r\ge b+z-1$ at the last step. The threshold in (2) is independent of $z$.

Here is the obstruction below the threshold. Use two letters and suppose $r<b$. Take the weight with exactly $r+1$ copies of the second letter. If $s$ of them lie in the brackets, the choices there are partitions of $s$ into parts at most $t$, padded by zeros. For $0\le s\le r+1$ either bracket count permits every such partition. The source allows every $s$ in this interval. The target omits precisely $s=0$. Thus its weight space is smaller by one. This also applies in higher dimension by using zero weight on all other letters.

We prove sufficiency as part of a result for **matrices** of such maps. It gives a scalar test for independence and a formula for every relation in a family of transfers that commute with simultaneous translation. Sections 5 to 7 apply this to parts of the actual ordinary Foulkes increments. A bound covering all parts is still missing.

## 2. A scalar matrix controls the vector maps

A profile $\alpha$ records $n_t(\alpha)$ brackets of degree $t$ for $1\le t\le c$. Write $\gamma\subseteq\alpha$ for coordinatewise inclusion, and use
$$
 \ell(\alpha)=\sum_t n_t(\alpha),\qquad |\alpha|=\sum_t t n_t(\alpha),
 \qquad W_\alpha=\bigotimes_t\operatorname{Sym}^{n_t(\alpha)} V_t .
$$
Fix total degree $d$. For $|\alpha|\le d$ put
$$
                 E_\alpha=V_{d-|\alpha|}\otimes W_\alpha .
$$
An exponent on $Z$ denotes a profile, so $Z^\alpha=\prod_t Z_t^{n_t(\alpha)}$.

Take finite lists of input profiles $\alpha_j$ and output profiles $\beta_k$, allowing repetitions. Let $M=(m_{kj})$ be a scalar matrix supported on pairs $\alpha_j\subseteq\beta_k$. Replace each allowed entry by $m_{kj}Z^{\beta_k-\alpha_j}$ to get a map $\mathcal T_M$ from $\bigoplus_j E_{\alpha_j}$ to $\bigoplus_k E_{\beta_k}$. For each $\gamma$ keep just those columns and rows whose profiles contain $\gamma$, obtaining $M_\gamma$.

Use projective space of lines $\mathbf P(V)$, $R_t=\operatorname{Sym}^t V^*$ and the evaluation bundle
$$
 0\longrightarrow M_t^{\mathrm{ev}}\longrightarrow R_t\otimes\mathcal O
         \longrightarrow\mathcal O(t)\longrightarrow0 .
$$
The fiber of the kernel at $[x]$ consists of homogeneous forms vanishing at $x$. Define
$$
 \mathcal B_\gamma=\bigotimes_t\operatorname{Sym}^{n_t(\gamma)} M_t^{\mathrm{ev}},
 \qquad B_\gamma=H^0\big(\mathbf P(V),\mathcal B_\gamma(d-|\gamma|)\big)^* .
                                                                    \tag{3}
$$

**Theorem 2.** Put $b_0=\max_j\ell(\alpha_j)$. Suppose every input and output donor has degree at least $b_0$. Then
$$
 \begin{aligned}
   \ker\mathcal T_M &\simeq \bigoplus_\gamma B_\gamma\otimes\ker M_\gamma,\\
   \operatorname{im}\mathcal T_M
             &\simeq\bigoplus_\gamma B_\gamma\otimes\operatorname{im}M_\gamma .
 \end{aligned}                                                       \tag{4}
$$
Sum only over subprofiles of inputs. In particular $\mathcal T_M$ is injective if and only if $M$ is injective. For a single Schur type $\mu$ of size $d$, (4) holds on that type with the weaker donor bound
$$
                         \min(b_0,d-\mu_1).                         \tag{5}
$$
No restriction on the number of output brackets is needed.

Indeed, every column retained for $M_\gamma$ is zero in every deleted row. Thus scalar independence passes to each $M_\gamma$. Conversely $M_\varnothing=M$ and $B_\varnothing=V_d$ is nonzero. This converse on the whole representation need not hold on an individual type. Applying the theorem to one nonzero entry proves the remaining part of (2).

## 3. Proof by evaluation on projective space

### 3.1. Generating the sections

We need the following property for $g=\ell(\gamma)$ and $h\ge g$. The space $H^0(\mathcal B_\gamma(h))$ is spanned by sections of $\mathcal B_\gamma(g)$ multiplied by forms of degree $h-g$.

Here are details. The ideal of all monomials of degree at least $t$ in the polynomial ring $R$ on $V^*$ has a free resolution whose term in homological degree $j$ is generated in degree $t+j$. To see this, add the degree-$t$ monomials in decreasing lexicographic order. If the largest index in the new monomial $w$ is $s$, the colon of the previous ideal by $w$ is generated by $X_1,\ldots,X_{s-1}$. Replacing $X_s$ by an earlier variable proves inclusion. In the other direction, a lexicographically earlier degree-$t$ divisor of a multiple of $w$ must increase some exponent before $s$.

The successive quotient therefore has the Koszul resolution on these variables shifted by $t$. Lifting its free generators and then their relations along the extension gives a resolution with terms the sums of the previous and quotient terms, by the horseshoe lemma. This starts with the degree-$t$ monomial generators. Sheafifying, twisting by $t$ and removing the first free term gives a resolution of $M_t^{\mathrm{ev}}$ with term $j$ a sum of $\mathcal O(-1-j)$.

Tensor $g$ such resolutions. They are locally split, so their tensor product resolves the tensor bundle and has terms consisting of $\mathcal O(-g-j)$. After twisting by $h$, sections of its term zero surject onto sections of the bundle. Indeed the obstructions vanish successively by
$$
               H^j(\mathcal O(h-g-j))=0\qquad(j>0)
$$
from the [cohomology of projective space](https://stacks.math.columbia.edu/tag/01XS). Each section of term zero is a sum of constant generators times forms of degree $h-g$. Project to the symmetric factors by averaging in characteristic zero. This proves the property, including $g=0$ by the formula for line bundles.

### 3.2. Filtering the dual

Identify $E_\alpha^*$ with sections of the constant bundle with fiber $W_\alpha^*$ twisted by $r=d-|\alpha|$. Filter the constant part by requiring at least $g$ factors from the evaluation kernels. Locally split each evaluation sequence. A symmetric monomial then has some kernel factors and the remaining factors are in lines. The successive bundle quotient at $g$ after twisting is
$$
       \bigoplus_{\substack{\gamma\subseteq\alpha\\\ell(\gamma)=g}}
                         \mathcal B_\gamma(d-|\gamma|).             \tag{6}
$$
On sections the corresponding quotient injects into the sections of (6). It surjects whenever $r\ge g$. In fact write a section of each summand using Section 3.1. Its polynomial multiplier of degree $d-|\gamma|-g$ is a sum of products consisting of

* one factor of degree $r-g$,
* one form of degree $t$ for every bracket of $\alpha-\gamma$ of degree $t$.

This follows by splitting monomials. Use the latter forms as constant factors in the corresponding $R_t$ and multiply the kernel section by them in the symmetric algebra. The resulting section lies in filtration at least $g$ and realizes the specified summand, with the other summands at this level zero.

For (5), a type $S_\mu V^*$ in the sections of (6) requires $g\le d-\mu_1$. Indeed evaluate at the line of the first basis vector of $V$. The kernel factors each require at least one letter other than $X_1$ in that fiber. The evaluation on an irreducible submodule is nonzero by transitivity, since a section vanishing at every line is zero. Its highest vector for the upper triangular group on $V^*$ generates that submodule under the lower triangular group, which stabilizes the chosen line in $V$. Thus evaluation cannot kill that vector. Its weight has only $d-\mu_1$ letters outside the first. This proves the assertion.

### 3.3. Compatible choices of generators

Pair a donor monomial of exponent $\nu$ with its matching dual by $\nu!$. For a single degree-$t$ bracket use $\alpha!/t!$ on matching monomials, and on products include the factorial of each multiplicity of identical generators. In these pairings $A_t^*$ takes one dual bracket out in all possible ways and multiplies its form into the dual donor. On the bundles it differentiates along evaluation. It kills kernel factors, and on the quotient with profile $\gamma$ it multiplies by the number of degree-$t$ line factors. The extra divisor $t$ in $Z_t$ only changes this by a nonzero scalar.

For each $\gamma$ with $g\le b_0$ that occurs in an input, take the dual of the deepest filtration space for $E_\gamma^*$. This gives a surjection $E_\gamma\to B_\gamma$. Choose an equivariant section $s_\gamma$ by semisimplicity. For clarity, in the restricted version take only $g\le\min(b_0,d-\mu_1)$ and work on the specified type.

For every profile $\alpha$ in the two lists, the subspaces
$$
                   Z^{\alpha-\gamma}s_\gamma(B_\gamma),
                        \qquad\gamma\subseteq\alpha                 \tag{7}
$$
are independent for the chosen $\gamma$. Pair them with the filtration on $E_\alpha^*$. The term for $\gamma$ kills filtration above $g$. At level $g$ it pairs perfectly up to a nonzero scalar with exactly the $\gamma$ summand of (6). To survive all the evaluations, precisely the unevaluated kernel factors must be left. Taking the largest $g$ in a relation and descending proves independence. For input profiles these spaces exhaust $E_\alpha$ by (6) and the surjectivity on sections, with the stated restriction in the single-type version.

The operators commute. Thus a transfer from $\alpha$ to $\beta$ carries the copy (7) to the copy with exponent $\beta-\gamma$ by the identity in the chosen coordinates. This proves (4). The choices of $s_\gamma$ need not respect translations. We handle that issue next.

## 4. Relations that survive simultaneous translation

Use $Q_{q,c}=\operatorname{Sym}^q(\bigoplus_{t=1}^c V_t)$. Differentiate in letter $x_j$ inside each bracket by the product rule, dropping constant brackets. Let $D_j$ be this operator and $L_{q,c}$ the joint kernel. All derivatives leave the donor alone. Write
$$
                 U(p,q)=V_p\otimes L_{q,c}
$$
and use zero for negative bracket counts. The cap $c$ will stay fixed. Equations with these spaces may be taken in any fixed total letter degree.

On the polynomial ring in symbols $Z_t$ use the derivation $\partial Z_t=(t-1)Z_{t-1}$ for $t>1$, $\partial Z_1=0$. By the multinomial coefficients in (1),
$$
      [D_j,A_t]=t A_{t-1}\partial_{u_j}\quad(t>1),\qquad
      [D_j,P(Z)]=(\partial P)(Z)\partial_{u_j}.                     \tag{8}
$$
The first commutator is zero at $t=1$. Thus any polynomial killed by $\partial$ preserves the translation equations when used as an operator. Give $Z_t$ bracket count one and letter degree $t$.

Fix an even $k\ge6$ with $k-1\le c$. We need two relatively prime polynomials $F,G$ killed by $\partial$, both of letter degree $k$, with respective bracket counts two and three. At $k=6$ take
$$
 \begin{aligned}
 F&=Z_1 Z_5-4Z_2 Z_4+3Z_3^2,\\
 G&=Z_1^2 Z_4-3 Z_1 Z_2 Z_3+2 Z_2^3 .
 \end{aligned}                                                       \tag{9}
$$
In general expand $(y_1-y_2)^{k-2}$ and $(2y_1-y_2-y_3)^{k-3}$, replacing each monomial $\prod_j y_j^{e_j}$ by $\prod_j Z_{e_j+1}$ over all two or three positions, including zero exponents. Rescale by nonzero constants as desired. The sum of the partial derivatives becomes $\partial$. Both polynomials are invariant under translating all $y_j$ equally. The coefficient of $Z_{k-2}Z_1^2$ in the second expansion is $2^{k-3}-2$. The first polynomial is linear in $Z_{k-1}$ with coefficient $2 Z_1$ and has a nonzero term in $Z_{k/2}^2$. Its coefficients as a polynomial in $Z_{k-1}$ are relatively prime. The second polynomial is independent of $Z_{k-1}$, proving coprimality.

**Theorem 3.** Choose $n\ge1$, $q_0\ge n$, $e\ge0$ and $p=R+kn+e$ with $R\ge0$. Set $q_h=q_0-h$ and $Q=q_0+2n+e$. If $R\ge q_0$, the sequence
$$
 \begin{aligned}
 0\longrightarrow
 \bigoplus_{h=0}^{n-1} U(p+k,q_h-3)
     \ \xrightarrow{\ \Psi\ }\ \bigoplus_{h=0}^n U(p,q_h)
     \ \xrightarrow{\ \Phi\ }\ U(R,Q)
 \end{aligned}                                                       \tag{10}
$$
is exact at the first two spaces. The map $\Psi$ puts $Gv$ in position $h$ and $-Fv$ in position $h+1$ on its $h$th summand. The last map is
$$
                    \Phi((v_h))=Z_1^e\sum_{h=0}^n F^{n-h}G^h v_h .
$$
For type $\mu$ of size $d$, it suffices that $R\ge\min(q_0,d-\mu_1)$.

**Proof.** First use the entire spaces $Q_{q,c}$ in place of $L_{q,c}$. Decompose the inputs and relation spaces by (7). Each has at most $q_0$ brackets before the operators act. In the last space the copies (7) used by these maps are independent. For any fixed generator in $B_\gamma$ the calculation is therefore multiplication in the scalar polynomial ring. A monomial of profile $\delta$ in that calculation represents the profile $\gamma+\delta$, so the two gradings remember the exact donor and bracket counts.

Cancel the common factor $Z_1^e$ in a relation. Reducing modulo $G$ shows $G$ divides $v_0$ by coprimality with $F^n$. Subtract the first adjacent relation with coefficient $v_0/G$ and divide the remaining identity by $G$. Repeating gives all adjacent relations. The coefficient at step $h$ has three fewer brackets and $k$ fewer bracket letters than $v_h$, hence donor $p+k$. Negative counts give zero. Uniqueness follows successively from the first nonzero position of a putative relation among these relations. This proves the assertion on the entire spaces, also by (5) in the restricted version.

Now let a relation consist of elements of the joint kernel. Apply each $D_j$ to its unique expression through $\Psi$. By (8) this gives zero after $\Psi$. Injectivity of $\Psi$ in degree one lower shows that every coefficient belongs to the joint kernel. In the restricted version, the possible types after differentiation remove one box of $\mu$ by Pieri, so their number of boxes outside the first row cannot increase. The same donor bound still works. This proves (10).

In particular, on type $\mu$ with $\mu_1<p+k$ the first space of (10) vanishes by Pieri. All $n+1$ inputs then embed **together**. When $\mu_1$ is larger, (10) gives the exact loss of rank of this map.

## 5. Application to the ordinary increments

For $b\ge a\ge2$ let $\lambda=(ab-d,\mu)$ be a partition, $d=|\mu|$, $m=\mu_1$ and $\dim V\ge\ell(\mu)$. Write $[W]_\mu$ for the multiplicity of $S_\mu V$. Put
$$
 \begin{aligned}
 f(j,t)&=[s_{(jt-d,\mu)}]h_j[h_t],\\
 K_i&=f(i,a)-f(i-1,a),\qquad C_i=f(a,i)-f(a,i-1).
 \end{aligned}
$$
Here $h_j$ is the complete symmetric function and an illegal first row gives zero. The ordinary question asks if
$$
        [s_\lambda]h_b[h_a]-[s_\lambda]h_a[h_b]
                         =\sum_{i=a+1}^b (K_i-C_i)\ge0 .
$$

### 5.1. Selecting parts of both increments

Take $a<i\le b$, $5\le c<a$ and $d+m\le ac$. Choose a profile $\alpha$ of $l$ degrees in $(c,a]$ and a set $\tau$ of $z\ge1$ distinct degrees in $(c,a]$ absent from $\alpha$. Let $R$ be their sum. Choose $k,n,e$ as in Section 4, with
$$
 \begin{aligned}
 i&=R+kn+e,\qquad Q=i-l-z,\qquad q_h=Q-2n-e-h,\\
 1&\le q_n,\qquad q_0\le a-1-l,\qquad
             d-i-|\alpha|+m\le(q_n-1)c,\\
 R&\ge\min(q_0,d-m).
 \end{aligned}                                                       \tag{11}
$$
The last bound follows, for example, from $(k-2)n\le l+z$. Define
$$
 \begin{aligned}
 X&=\sum_{h=0}^n [W_\alpha\otimes U(i,q_h)]_\mu,\\
 Y&=\sum_{h=0}^{n-1} [W_\alpha\otimes U(i+k,q_h-3)]_\mu,\\
 B&=[W_{\alpha\cup\tau}\otimes L_{Q,c}]_\mu .
 \end{aligned}
$$

**Corollary.** Under (11), the cost $C_i$ contains $X$ as a sum of multiplicities and the gain $K_i$ contains $B$. Between these selected parts there is a transfer of multiplicity rank exactly $X-Y$. In particular
$$
              C_i\ge X,\qquad K_i\ge B\ge X-Y,\qquad
                      Y=0\quad\text{if }m<i+k .                    \tag{12}
$$
The statement allows repeated old degrees in all the low sites. For a collection of choices at fixed $i,c$, one may sum (12) if the input pairs $(\alpha,q_h)$ are disjoint and the output profiles $\alpha\cup\tau$ are distinct.

**Proof.** We recall the lifting result of [Moving equal degrees, Section 3](../degree-shift/Comparison.md#3-what-the-increments-count). Set $P_{s,c}=\operatorname{Sym}^s(\bigoplus_{t=0}^c V_t)$ and $\Delta=\sum_j(-1)^j\operatorname{ch}\bigwedge^j V$. By Weyl alternation in the initial letter, the coefficient of $s_\eta$ in $\Delta\operatorname{ch}P_{s,c}$ is the classical multiplicity for tail $\eta$ at sides $s,c$ whenever $|\eta|+\eta_1\le sc$. For $|\eta|+\eta_1\le(s-1)c$ the coefficient in $\Delta\operatorname{ch}Q_{s,c}$ counts $[L_{s,c}]_\eta$ by lifting. Indeed removing the constant bracket subtracts $P_{s-1,c}$, and the first cohomology obstruction vanishes in this range.

For $C_i$, subtract the characters for caps $i$ and $i-1$ before alternation. The terms left have at least one degree $i$. Split by the entire profile $\omega$ above $c$, leaving $P_{a-\ell(\omega),c}$. Every contributing residual type $\eta$ after alternation is contained in $\mu$, by the tensor product rule. Hence
$$
            |\eta|+\eta_1\le d-|\omega|+m\le (a-\ell(\omega))c .
$$
Each profile consequently gives a nonnegative contribution. For $\omega=\alpha\cup\{i\}$ the high part is exactly $V_i\otimes W_\alpha$. In its remaining $P$ split off the summands with $q_n$ through $q_0$ positive brackets. Each contributes the actual kernel $L_{q_h,c}$ by (11). The shorter part through $q_n-1$ stays nonnegative by the same inequality applied to $P_{q_n-1,c}$. Above $q_0$ the same lifting bound continues to hold. This proves the assertion about $X$.

For $K_i$ the subtraction leaves $Q_{i,a}$. For any high profile $\beta$ above $c$ the residual bound is
$$
                 d-|\beta|+m\le (i-\ell(\beta)-1)c ,
$$
so every term of degree at most $d$ gives a positive-site kernel multiplicity. Taking $\beta=\alpha\cup\tau$ gives $B$.

Apply (10) with $p=i$ and tensor by $W_\alpha$. On any type $\nu$ from (10) contributing to $\mu$ after tensoring, the number of boxes outside the first row is at most $d-m$ by containment. Thus (11) suffices. Finally polarize the remaining $V_R$ into the distinct degrees of $\tau$. This is injective by multiplication back. The degrees are absent from $\alpha$, so no additional symmetrization is required. This proves (12). The identifications with parts of the original increments use characters and semisimplicity.

## 6. Separating the inputs by degree

We now change the polynomials while keeping the same initial and final spaces. The relations in (10) depend on the chosen map. In a range of parameters a different map eliminates all of them.

**Theorem 4.** Fix $p>R$, a final bracket count $Q$, and a finite set of distinct input counts $q$. For each such count put
$$
             L_q=Q-q,\qquad T_q=p-R-L_q+1 .
$$
Assume $L_q\ge3$ and $3\le T_q\le c$. On type $\mu$ of size $d$ suppose
$$
             R\ge\min(\max q,d-\mu_1),\qquad
                         \mu_1<p+\min_q T_q .                       \tag{13}
$$
Then on that type there is a simultaneous injection
$$
                   \bigoplus_q U(p,q)\longrightarrow U(R,Q).
$$
The same construction works with any common spectator representation, with $d,\mu$ measured on the tensor product.

**Proof.** For $L=L_q$, $T=T_q$ use the centered polynomial
$$
         \sum_{j=1}^L\left(Ly_j-\sum_{v=1}^L y_v\right)^{T-1}.
$$
Make the monomial substitution of Section 4 with $L$ positions, obtaining $P_q$. It adds $L$ brackets and consumes $p-R$ letters. By (8) it preserves the joint kernel. Order profiles lexicographically by multiplicities from degree $c$ downwards. Its leading term is
$$
           L\big((L-1)^{T-1}+(L-1)(-1)^{T-1}\big)\,Z_T Z_1^{L-1} .
$$
Indeed reaching degree $T$ uses the whole exponent in one position. This coefficient is nonzero for the given $L,T$. Every other monomial uses only degrees strictly below $T$.

Use (7) on the entire bracket spaces, in the chosen type. Consider a fixed generator from $B_\gamma$. If it contributes, its original donor of degree $d-|\gamma|$ is at most $\mu_1$ by Pieri. Therefore every input monomial multiplying this generator has letter degree
$$
                       d-p-|\gamma|\le\mu_1-p<\min_q T_q .           \tag{14}
$$
The largest variable index in the leading term after multiplication by $P_q$ is exactly $T_q$. These indices are distinct for distinct $q$. Within one $q$ multiplication by the same nonzero polynomial is injective. Thus the largest leading term in any putative scalar relation survives. Independence in the target follows from (7), even if the generator profile $\gamma$ already contains brackets at these degrees. It is the multiplier in (14) that must have small degree.

Restrict to the joint kernels. With spectators, apply the proof to every contributing type before tensoring. Both its first row and its number of boxes outside the first row are bounded by those of $\mu$. This proves the theorem.

**Consequence for (11).** Take $p=i$ and the counts $q_h$ there. The new indices are
$$
                       T_{q_h}=(k-2)n+1-h .
$$
If the hypotheses of Theorem 4 hold, the very same selected multiplicities satisfy $B\ge X$ even when $Y>0$. As before, polarize the remaining donor into $\tau$.

## 7. Growing families and a rank check

### 7.1. Quadratic area and growing height

Take $n\ge2$ and $\epsilon=0$ or $6$. Use
$$
 \begin{aligned}
 b=i&=32n,\quad a=i-1,\quad c=4n+1,\quad k=6,\quad e=0,\\
 \alpha&=(8n+1,8n,\ldots,4n+2),\qquad \tau=\{26n\},\\
 \mu&=(i+\epsilon,26n+1,8n+1,8n,\ldots,4n+2).
 \end{aligned}
$$
Here $R=26n$, $q_h=26n-1-h$, $d=24n^2+64n+1+\epsilon$ and the height of $\lambda$ is $4n+3$. The bounds in (11) follow from $d+m\le(32n-1)(4n+1)$ and $d-i-|\alpha|+m=58n+1+2\epsilon\le(4n+1)(25n-2)$, with $q_0<R$.

Every input summand of $X$ is positive. In fact $L_{q_h,c}$ contains $V_{26n+1+\epsilon}$. To see this on a single letter, identify symmetric polynomials on $q$ scalar positions, of individual degrees at most $c-1$, with $Q_{q,c}$ on that letter by sending an exponent $v$ at a position to $[x^{v+1}]/(v+1)$. This intertwines the sum of derivatives. At excess $s=h+2+\epsilon$ take a product of scalar centered polynomials of degrees two and three on disjoint pairs and triples and symmetrize. Use squared differences and sums of cubed deviations from the mean of a triple. There is room since $2\le s\le q_h$. Use at most one triple.

For precision, when $s$ is even a sum of products of squares is positive at distinct real positions. When $s$ is odd use one triple and $(s-3)/2$ pairs. Give one position a large value $T$ and fix all others distinct. Terms with this position in the triple have positive cubic leading coefficient in $T$. All other terms have degree at most two in $T$. Thus the average is nonzero. In several letters the same polynomial using only the first letter gives the asserted one-row type.

Pieri on $V_i$ and this row allows $(i+\epsilon,26n+1)$. Add the distinct factors of $\alpha$ as successive new rows. For $\epsilon=0$ the entire selected sum embeds with no loss. For $\epsilon=6$ each term of $Y$ is positive by the same argument using the donor $i+6$ and a row of length $26n+1$ on $q_h-3$ sites, of excess $h+5$. Thus the correction in (12) can genuinely occur for arbitrarily many neighboring positions.

**Removing the loss.** In both families $L_{q_h}=2n+h$ and $T_{q_h}=4n+1-h$. The least of these indices is $3n+1>6$ and the largest is $c$. Theorem 4 therefore embeds all $n+1$ terms of $X$ together, with the same target profile, including the family where every adjacent pair in (10) contributed a relation.

### 7.2. The size of the selected part

For a smaller numerical check take $n=1$, $k=6$, $e=0$, $c=5$, $i=b=36$, $a=35$, $\alpha$ empty and $\tau=\{6,7,8,9\}$. Then $R=30$ and the two input supports are 30 and 29. The accompanying exact weight calculation gives
$$
 \begin{array}{c|rr|rrr}
 \mu & C_i & K_i & X & Y & X-Y\\ \hline
 (36,32)&1507&2944923&2&0&2\\
 (42,32)&892484&99647594&381&1&380
 \end{array}
$$
The complete increments use the whole three-letter plethysms. The selected terms use a separate calculation on positive brackets with cap five. The examples measure how much this transfer covers in these two diagrams.

The geometric calculation controls collisions inside one group of inputs to one specified target. It leaves open how to allocate the targets across all profiles, how to cover shifts outside (13), and how to dispense with the lifting range in Section 5. The unrestricted ordinary conjecture remains open in this work.

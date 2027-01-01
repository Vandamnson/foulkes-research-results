# The ordinary comparison at an even common length above the mean

Research draft, 1 January 2027. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

Let $b=a+g>a$, $\lambda\vdash ab$, with at most $a$ parts. Append zeros to reach $a$ parts. Write
$$
             S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
For an even integer $c=b+k>b$, use partitions $\alpha,\omega$ with $p,r$ positive parts to write
$$
 \lambda=(c+\alpha_1,\ldots,c+\alpha_p,c^{a-p-r},
                               c-\omega_r,\ldots,c-\omega_1).
$$
Put
$$
   d=c-a=k+g,\qquad \beta=(c^g,\omega),\qquad M=|\alpha|,
                  \qquad H=p+r+g+d .
$$
Thus $|\omega|=ak+M,\ |\beta|=bd+M$. Parts that are absent have value zero.

## 1. Result

**Theorem.** Along every sequence with $a\to\infty$,
$$
     c>b\ \text{even},\qquad
           1+\#\{i\le a:\lambda_i\ne c\}=a^{o(1)}
                          \quad\Longrightarrow\quad S\le T
$$
eventually. The exceptional rows can have arbitrary lengths. In fact the [quantified version](Power.md) permits up to $a^{10^{-20}}$ exceptions. This includes the case where the largest part occurs on all but a subpower number of rows and is even and larger than $b$.

We prove the following estimate for small total excess, and combine it with [an estimate for large total excess](LargeReverse.md).

**Proposition.** Along every sequence with $a\to\infty$ and
$$
                H+M=a^{o(1)},\qquad d\longrightarrow\infty ,
                                                                    \tag{1}
$$
we have $S\le T$ eventually. In fact along the terms with $S>0$ the ratio $T/S$ exceeds every fixed power of $a$ eventually.

**Deduction of the theorem.** Suppose the stated conclusion fails along a sequence. The [polynomial-gap bound](../corner-response/Proof.md#1-statements) gives $g=a^{o(1)}$. Also $ak\le r(b+k)$, so $k=a^{o(1)}$. The [fixed-distance polynomial theorem](../fixed-rank-polynomials/Proof.md#the-result) gives $\lambda_{a-j}=a^{o(1)}$ as an upper bound at each fixed distance $j$ from the bottom. In particular $\omega_{500}\ge a/20$ eventually. If $M\ge a^\epsilon$ along a subsequence for a fixed $\epsilon>0$, then $H\le M^{1/100000}$ and $\log a\le M^{0.003}$ eventually. The [large excess estimate](LargeReverse.md#1-statement-and-notation) gives $T\ge\exp(M^{0.95})S$, impossible. Thus $1+M=a^{o(1)}$. For any fixed $m$ the first $m$ deficits $\omega_i$ are asymptotic to $a$, so $ak+M\ge (m-o(1))a$. This forces $k\to\infty$, contrary to the proposition.

The proof of the proposition does not use either of these earlier reductions. No numerical onset is given. The sign from $c$ is essential to the multiplications below. The [comparison up to the mean](../sparse-changes/Proof.md) has different hypotheses. The unrestricted conjecture remains open here.

## 2. The two symmetric algebras

Use positive letters $X$ of dimension $n$ and negative letters $Y$ of dimension $p$. Define
$$
  E_j(X,Y)=\bigoplus_{v\ge0}\operatorname{Sym}^{j+v}X
                                           \otimes\operatorname{Sym}^vY.
$$
Elements of a monomial basis of $E_j$ are called atoms. They are the generators of the polynomial algebra $\operatorname{Sym} E_j$. Its ordinary degree counts sites. We call an element harmonic when the operators $\partial_{x_i}\partial_{y_l}$ on single atoms, extended by derivations, kill it. Products of harmonic highest vectors are harmonic highest vectors, and multiplication by any nonzero one is injective.

Use $(j,n)=(k,r)$ for the source and $(d,g+r)$ for the target. Then
$$
\begin{split}
 S &= \dim\{\text{harmonic highest vectors of type }(\omega,\alpha)
                                     \text{ in }\operatorname{Sym} E_k\},\\
 T &= \dim\{\text{harmonic highest vectors of type }(\beta,\alpha)
                                     \text{ in }\operatorname{Sym} E_d\}.
\end{split}                                                         \tag{2}
$$
The sizes force site counts $a,b$ respectively. To see the formulas, twist the site representation of type $\lambda$ by $\det^{-c}$ and dualize. The positive labels become the reversed deficits, and the negative label is $\alpha$. This takes the relevant site weight to $(k^a)$ or $(d^b)$, preserving permutation invariants since $c$ is even. Now use the [rational Cauchy calculation](../mixed-center/Mixed.md) and [the harmonic realization](../harmonic-products/Algebra.md#1-harmonic-realization). The respective rank sums $p+r,p+r+g$ fit in the numbers of sites. Each argument can be restricted to finite total degrees.

For a cut $h\ge g+1$ in the positive labels put $\theta=\beta_{>h}$. The first $h$ positive letters in the target and the first $h-g$ in the source are called the core. In either algebra, a ground atom has only core letters. The other atoms involve the remaining positive alphabet $Z$ or the negative alphabet $Y$. Grouping them by their degrees $(u,v)$ on these alphabets gives copies of
$$
             \operatorname{Sym}^u Z\otimes\operatorname{Sym}^vY
                    \quad (u+v>0),
$$
each copy indexed by a core monomial of degree $j+v-u$. We call these copies modes.

Write
$$
        N(i,j)=\binom{i+j-1}{j},
        \qquad m_j(\gamma)=[s_\gamma]h_{|\gamma|/j}[h_j]
                          \quad(j\mid |\gamma|,\ j>0).
$$
Let $s=\#\{i:\beta_i\ge a^{0.4}\}$. We have $s\ge d$ eventually, since the mass after the first $d-1$ parts is at least $bd-(d-1)c=a^{1+o(1)}$, distributed among at most $H$ rows. In fact $\beta_d\ge a^{1-o(1)}$. We can now split the proof.

* If $N(s,d)=a^{o(1)}$, [the first argument](Narrow.md) transfers the entire space of short types over the ground variables. A determinant clears the cross equations at a cost of exactly the first short part on each intermediate letter.
* If $N(s,d)\ge a^\epsilon$ for a fixed $\epsilon>0$, [the second argument](Wide.md) first forces a large lower bound on $T$. When $S$ is also large, each sufficiently rich source list can encode many target lists. In this argument [the tail construction](Tail.md) is needed only for one nonzero vector.

These suffice by passage to subsequences. Indeed any sequence of positive-source terms with $T/S\le a^C$ for fixed $C$ either has $\log N(s,d)/\log a\to0$ or has a subsequence with this ratio bounded away from zero.

## 3. Ground multiplicities with a prescribed minimum row

We record a common estimate. Let $h,d=a^{o(1)}$, $d\ge17,\ h\ge2$, and let $\gamma$ be a partition with $h$ parts, $\gamma_1\le 2a$, $\gamma_h\ge a^\eta$ for fixed $\eta>0$, and $d\mid|\gamma|$. Fix positive constants $\rho,\tau$ with $\rho+\tau<\eta$. If the nonnegative integer $L$ satisfies
$$
                    L\le N(h,d)-h,\qquad L\le a^\rho ,
$$
then
$$
               \log m_d(\gamma)\ge
                       \tau L\log a-O(h^3\log a).                  \tag{3}
$$

Here and in the appendices all terminating decimals denote exact numbers. Use the [relative estimates and prefix correction](../symmetric-tensor-evaluation/Weights.md). Put $R=100(h+d)$. Cut after every strict drop of size at least $\gamma_i/(4h)$, and in each block set
$$
                q_j=\lfloor R^{-30}\gamma_{h_j}\rfloor
$$
where $h_j$ is the last index of block $j$. Within each block the largest part is at most twice the smallest, by multiplying the successive ratios. Thus $q_j\ge R^{24}$, consecutive $q_j$'s decrease by at least $q_j/(10h)$, and each cut has size at least $4q_j$, eventually. Take $w_i=\gamma_i-q_j$ on the block and reduce $w_1$ by the least nonnegative residue of the sum modulo $d$. The sorted entries $w_i^\downarrow$ still differ from $\gamma_i-q_j$ by at most $d$, since the latter entries are decreasing.

In the symmetric ground algebra take a family of monomial lists of weight $w$. Assume each nonpure atom $x$ in each list has multiplicity at most
$$
                          R^{-160}w_i\quad (x_i>0).                 \tag{4}
$$
If there are $D$ distinct lists, then
$$
                       m_d(\gamma)\ge D\exp(-O(h^3\log a)).        \tag{5}
$$
Indeed their span satisfies the trace estimate of Sections 1 and 2 of the cited appendix, with $m=R^{140}, K=R^{160}$ and $\delta=R^{-60}$. The bound for $\mathcal A_m$ is at most $h^2(d+1)^2(2R^{-160}+R^{-140})\le\delta^2/16$, and $m\ge100h^2/\delta^2$. Hence a projection of rank at least $3D/4$ has types $\sigma$ with
$$
             |\gamma_i-\sigma_i-q_j|
                       \le 5\delta w_i^\downarrow+d\le q_j/R^{22}.
$$
There are at most $(1+2ah)^h$ labels and their dimensions are at most $(1+2ah)^{\binom h2}$. Choose a type of largest multiplicity among the good ones, and apply the prefix correction of Section 3 of that appendix. This proves (5).

For (3) choose $L$ distinct nonpure atoms, independently giving each any multiplicity from zero through $\lfloor a^\tau\rfloor$. They use at most $d L a^\tau=o(\gamma_h)$ letters in total. Fill the remaining sums by pure powers as far as possible on each letter. The remainders have sum divisible by $d$, below $hd$. Group them in the order of the letters into atoms of size $d$. Condition (4) holds eventually since $\tau<\eta$. Recording the remainder vector costs at most $d^h$ choices, and then the list recovers all the original choices after subtracting the remainder atoms and ignoring pure powers. Formula (5) proves (3).

# Degree profiles for the ordinary Foulkes comparison

Local research draft, 13 December 2026. Over the complex numbers. Independent mathematical review and formal verification are pending.

Let $a<b$ be positive integers and let $\lambda$ be a partition of $ab$. Write $S$ and $T$ for the coefficients of $s_\lambda$ in $h_a[h_b]$ and $h_b[h_a]$, respectively. Put $n=a+1$, and remove the first row to obtain the tail $\rho$. The comparison on the diagonal is equality.

## Proposed results

**A. Two long rows in the tail.** If $\rho=(a+2,a+1)$ or $(a+2,a+2)$, then $S\le T$ for every valid padding. For $a\ge8$ the proof compares $T$ to the unrestricted centered source. Together with the earlier local second-width draft this would cover all shapes with at most three rows at $\lambda_2=a+2$. The argument here for the two stated families is independent of that earlier proof.

**B. A uniform estimate with growing rank.** Suppose
\[
 n\ge10^8,\qquad s=\sqrt n,\qquad
 \rho=(W,Z,\nu),\qquad W=a+k,\qquad k\ge1,\qquad
 0.9n\le Z\le W,\qquad k+|\nu|\le\frac{s}{100}.
\]
Write $f^\nu$ for the number of standard tableaux of shape $\nu$, including $f^\varnothing=1$. Then
\[
                         T-S\ge f^\nu\exp(2.66s).
\]
For instance, for all sufficiently large $n$ one can take $k=\lfloor s/200\rfloor$, $Z=W$ and $\nu=(1^{\lfloor s/200\rfloor})$. One can also take $b=a+1$. Both the number of rows and the excess of the second row over $a$ are unbounded in this example. This is an absolute multiplicity difference. It makes no assertion that the source is positive for each shape.

The basic ingredient is a lower bound for the space gained upon adding a centered site. The unrestricted ordinary conjecture remains open here.

## 1. A criterion without a prescribed comparison map

Use $r=\ell(\rho)$ letters and $j$ vector arguments, called sites. Work with polynomials symmetric in the sites and invariant under simultaneous translation. They are identified with polynomials on the locus where the sites sum to zero, by subtracting the mean. Write $U_j(\rho)$ for their space of highest vectors of letter type $\rho$. Cauchy decomposition gives
\[
 I_j(\rho)=\dim U_j(\rho)=\dim(\mathbf S_\rho\operatorname{Std}_j)^{\mathfrak S_j},
\]
where $\operatorname{Std}_j$ is the sum-zero subspace in the permutation representation.

The subspace with degree at most $c$ at each site, tested on independent inputs before centering, has dimension $[s_{(jc-|\rho|,\rho)}] h_j[h_c]$ for a valid padding. Homogenize each input to degree $c$ with a new first letter. The raising operators into this letter become the simultaneous derivatives upon dehomogenizing. The other highest conditions are exactly those on the transverse letters.

Restriction from $j$ centered sites to $j-1$ by adjoining zero is onto. Extend a polynomial to unrestricted sites by centering and express it in positive-degree polarized power sums. Products of sums give orbit sums over distinct indices by successively subtracting repeated-index terms. Use the same power sums on $j$ centered sites. Equivariance and semisimplicity allow taking the prescribed type. Thus
\[
 D_j(\rho):=I_j(\rho)-I_{j-1}(\rho)
\]
is the multiplicity of $\rho$ in the kernel of this restriction.

The site degree condition on $U_b(\rho)$ can be tested at one site by symmetry. In $\operatorname{Std}_b$ the perpendicular splitting at that site consists of $\operatorname{Std}_{b-1}$ and the line spanned by its projected coordinate vector. Changing one independent input and then centering moves along that line. The weights above $a$ measure the degree excess. By branching to the line and its complement and taking the $\mathfrak S_{b-1}$ invariants, the loss in dimension is bounded by
\[
 L_b(\rho)=\sum_{\substack{\rho/\mu\ {\rm horizontal}\\|\rho|-|\mu|\ge a+1}} I_{b-1}(\mu).
\]
The weight projections need only land in the smaller symmetry group. In particular the sum gives an upper bound even if projection onto the indicated components is not surjective.

Since $I_b\ge I_n$ and $S\le I_a$, we have the general inequality
\[
                   T-S\ \ge\ D_n(\rho)-L_b(\rho).                \tag{1}
\]
There is no restriction $W\le b$ in (1).

## 2. Profiles that remain independent after centering

A degree profile is a multiset of $n$ positive degrees of total size $|\rho|$, with multiplicities $m_d$ for degree $d$. The corresponding symmetric polynomials before centering have character $\prod_d h_{m_d}[h_d]$.

**Lemma.** If $n\ge r+1$, then
\[
 D_n(\rho)\ \ge\
 [s_\rho]\sum_{\substack{\text{positive profiles}\\
                  \text{largest degree occurs at least }r+1\text{ times}}}
                \prod_d h_{m_d}[h_d].                            \tag{2}
\]

**Proof.** Each profile vanishes when any one site is zero. It remains to prove simultaneous injectivity when restricting the indicated direct sum to the centered locus.

Suppose a nonzero sum restricts to zero. Put $p=n-r-1$. Order the multidegree vectors of its nonzero multihomogeneous components lexicographically. By site symmetry the least one is weakly increasing. Denote its first $p$ entries by $\alpha$. Its last $r+1$ entries are equal. Moreover no different multidegree in the sum can have the same first $p$ entries. In fact each profile leaves at least one copy of its largest degree in the last $r+1$ slots. If a smaller entry than this maximum has been left there, then at least one maximum was put in the first $p$ slots. Sorting that component would strictly improve the lexicographic minimum. Thus the last entries are all equal and their common value is forced by total degree.

Substitute $t_i X_i$ at the first $p$ sites. Start with arbitrary last $r+1$ vectors of sum zero and subtract $\sum_{i\le p}t_iX_i$ from the final vector. This preserves total centering. Take the coefficient of $t^\alpha$. All shifts in the last slot add nonnegative exponents. Consequently only the chosen multidegree contributes and its last arguments are unshifted. It vanishes for arbitrary first vectors and all sum-zero last blocks.

A generic list of $r+1$ vectors in $\mathbb C^r$ has a dependence with every coefficient nonzero, since any $r$ of them are independent. Rescaling the vectors separately therefore puts this block on its sum-zero locus. By multihomogeneity the component vanishes on a dense open set and so vanishes identically, a contradiction. This includes $p=0$. Taking the highest type gives (2). $\square$

**A version for high rank.** Use all profiles with repeated maximum. For a given profile let $p$ be the multiplicity of its largest degree $d$. In each product replace the top factor $h_p[h_d]$ by its Schur summands with fewer than $p$ rows. Their sum, with the other factors left intact, gives a valid lower bound in (2), even for $r\ge p$. Choose the lexicographically least component as before and leave the $p$ last sites for that component. Any competing component with the same prefix has the same remaining total $pd$. If its remaining degrees are not all $d$, permuting a smaller one to the first position of the suffix would contradict lexicographic minimality. Thus the coefficient is again isolated even as $p$ varies. On any $(p-1)$-dimensional subspace of the letter space, rescaling shows that the selected multihomogeneous polynomial vanishes on every list of $p$ vectors in that subspace. The kernel of restriction to all such subspaces is invariant under letter changes and has no summand of length less than $p$. Indeed, a highest vector of that length uses just the first $p-1$ letters and cannot vanish on the coordinate subspace for those letters. This argument is applied to the final sites with the earlier inputs arbitrary, before tensoring their characters. This refined bound is simultaneous over all profiles. It is not needed for A or B.

## 3. A two-row count inside a profile

We give the elementary multiplicity estimate used below. In dimension two, use the difference of the row lengths as the $\mathrm{SL}_2$ highest weight. At fixed total degree it determines the partition. Tensoring a representation of weight $x$ with a one-row factor of degree $d$ allows each highest weight $x+d-2f$ for $0\le f\le\min(x,d)$ once, by Pieri.

Use a block of $q$ sites of degree $t+1$, followed by groups of $m_j$ sites of degree $j+1$ for $3\le j<t$. Set $u=\sum m_j$, $P=\sum j m_j$. Add $m$ sites of degree two and $m_0$ of degree one. Let the number of sites here be $n'=q+u+m+m_0$. The intended two-row shape is $(W',Z')$. Total degree requires
\[
 E=W'+Z'-n',\qquad m=E-P-qt,\qquad m_0=n'-q-u-m .
\]
Suppose the counts are nonnegative, $q\ge3$, $t\ge7$, $m_j\le12$ for all $3\le j<t$, and
\[
 m\ge|\kappa|,\qquad \kappa=q+Z'-n',\qquad m_0+W'-Z'\ge1.       \tag{3}
\]
Then this profile contributes at least
\[
                  \frac{\prod_{3\le j<t}(2m_j+1)}{2u+1}         \tag{4}
\]
copies of the two-row shape in the unrestricted product of characters.

Indeed take the one-row summand of the top block and of every group indexed by $j$. These occur by ordinary multiplication of polynomials. From the initial highest weight $q(t+1)$ use the groups in decreasing $j$, with $0\le f_j\le2m_j$ and $\sum f_j=u$. Each step respects the initial highest weight bound
\[
                      2m_j\le q(t+1)\quad\text{for every }j.     \tag{5}
\]
Thus each path is legal, since $(j+1)m_j-2 f_j\ge0$. Their number is the central coefficient of $\prod_j(1+x+\cdots+x^{2m_j})$, which is at least its average coefficient (4). Symmetric unimodality follows by multiplying intervals, or by successively decomposing symmetric unimodal sequences into nested intervals.

The resulting highest weight is $Q=q(t+1)+P-u$. We need highest weight $R=m_0+W'-Z'$ before tensoring with the last one-row factor of degree $m_0$. One has $Q-R=2\kappa$. The degree-two group has highest weights $2m-4i$ for $0\le i\le\lfloor m/2\rfloor$. This follows by taking powers of the determinant of the binary quadratic times its leading coefficient and checking dimensions. Choose $i=\lfloor(m-|\kappa|)/2\rfloor$. This gives highest weight $|Q-R|$ or $|Q-R|+2$, so highest weight $R$ is attainable, since both $Q$ and $R$ are positive. The last factor then gives highest weight $W'-Z'$. Different paths count multiplicities. Two-row coefficients are unchanged by extension to more letters.


## 4. A supply of profiles

We use $4M$ indices $j=3,\ldots,4M+2$. In four consecutive bands of $M$ indices, restrict $m_j$ to have respective maxima $12,3,1,1$. Give each assignment weight $\prod(2m_j+1)$. The sum of all weights is $208^{2M}$, since $\sum_{m=0}^c(2m+1)=(c+1)^2$ and $13\cdot4\cdot2\cdot2=208$. Under the corresponding probability distribution the mean of $m_j$ in a band of maximum $c$ is $c(4c+5)/(6(c+1))$. Thus
\[
              \mathbb E P=\frac{2447}{208} M^2+\frac{6125}{208} M .
\]
The means in order are $106/13,17/8,3/4,3/4$. Also $2u+1\le34M+1$. If at least $1/30$ of the weight has legal first- and second-degree counts, (2) and (4) give the lower bound
\[
                         \frac{208^{2M}}{30(34M+1)}              \tag{6}
\]
provided the top block has the required size and all profiles are distinct. We verify these points in each application.

For the ordinary partition numbers we use
\[
                          p(v)\le e^{\pi\sqrt{2v/3}} .
\]
Indeed at $x=e^{-y}$ the logarithm of the partition product is $\sum_{i\ge1}1/(i(e^{iy}-1))\le\pi^2/(6y)$, with $i$ a positive integer index. Optimize the bound for its $v$th coefficient over $y>0$.

## 5. The two three-row families

Write $W=n+1$, $Z=n+\epsilon$, $\epsilon\in\{0,1\}$ and $N=Z+1$. In the branching bound in (1) the possible remaining shapes are $(Z)$, $(Z,1)$ and, only if $Z<W$, $(Z+1)$. Write $j=b-1$. By Pieri the sum of the last two invariant dimensions, allowing both, is the invariant dimension of $\operatorname{Sym}^Z(\operatorname{Std}_j)\otimes\operatorname{Std}_j$. Adding $I_j((Z))$ replaces the last factor by the permutation representation. Its invariant dimension equals the dimension of degree-$Z$ symmetric polynomials in $j-1$ variables. In fact restriction of $\operatorname{Std}_j$ to the point stabilizer is the permutation representation on $j-1$ letters, and equivariant maps out of the permutation module are determined by the value at the fixed label. Consequently
\[
                        L_b(\rho)\le p(Z).
\]

Take $q=3$, $n'=n$, $(W',Z')=(W,Z)$. Here $E=N$ and $\kappa=3+\epsilon$. For $t\ge7$ it suffices that $P+3t+4\le N$. Indeed $m\ge4$ and $m_0=n-N+P-u+3t-3\ge1$. The top group has three sites as required by (2).

If $N\ge8750$, put $M=\lfloor\sqrt{N/14}\rfloor\ge25$ and $t=4M+3$. The expectation of $P+3t+4$ is
\[
        \frac{2447}{208} M^2+\frac{8621}{208} M+13
          \ \le\ \frac{29}{30}\,14M^2\ \le\ \frac{29}{30}N.
\]
Divide by $M^2$ to check the first inequality at $M=25$. Markov's inequality gives the weight fraction used in (6). Distinct assignments produce distinct degree profiles. The logarithm of (6) is larger than $\pi\sqrt{28/3}(M+1)$ for $M\ge25$. Indeed $2\log208>10.67$ and $\pi\sqrt{28/3}<9.60$, and $1.07M-9.60-\log(30(34M+1))$ is positive at 25 and increasing thereafter. Thus $D_n(\rho)>p(Z)$.

### The finite ranges

The following are finite integer checks in this proof. The files in the same directory give the code and the complete output summaries.

* For $167\le N<8750$, use all $7\le t\le170$ satisfying $3t+4\le N$ and all $0\le m_j\le12$ for $3\le j<t$. With $R=N-3t-4$, compute
\[
 B_t=\sum_{i=0}^{R}[x^i]\prod_{j=3}^{t-1}\sum_{m=0}^{12}(2m+1)x^{jm}.
\]
The sum over $t$ of the ceilings of $B_t/(2\lfloor R/3\rfloor+1)$ is a lower bound, since $u\le R/3$, multiplicities are integers and different $t$ have different top degrees. The program **profile.py** checks it is at least $p(N-1)$ throughout. At $N=167$ the numbers are $189757014892$ and $189334822579$. At $N=166$ the bound is insufficient.
* For $n\ge9$ and $N<167$, compute $D_n$ exactly using **binary.py**. Write $H_j$ for the uncentered symmetric character on $j$ sites in two letters. Newton's identities give
\[
 H_0=1,\qquad jH_j=\sum_{i=1}^j\frac{H_{j-i}}{(1-x^i)(1-y^i)}.
\]
Multiply $H_j$ by $(1-x)(1-y)$ to remove the mean. The multiplicity $I_j(W,Z)$ is the coefficient at $(W,Z)$ minus that at $(W+1,Z-1)$ by the two-letter Weyl formula. Subtract the adjacent $j$ values. The comparisons $D_n\ge p(Z)$ hold for both families throughout this range. The program also checks down to $n=4$ and records all exceptions there.
* For $3\le a\le7$, compute the actual two plethysms at $b=a+1,a+2$ in three letters using **small.py**. Enumerate multisets of degree-$d$ monomials of cardinality $j$ for $\operatorname{Sym}^j(\operatorname{Sym}^d)$ and apply the three-letter Weyl alternant. The 18 valid comparisons are in **small.txt**. All pass. For $b\ge a+2$ the source is constant for the fixed tail since no site degree exceeds $W$ by Pieri. The target cannot decrease on increasing $b$, by multiplication with the first highest generator in the polynomial ring $\operatorname{Sym}(\operatorname{Sym}^a)$. For $a\le2$ the source vanishes by length.

This proves A subject to the displayed finite checks.

**Arithmetic detail.** In binary.py, the coefficients of powers of $y$ are stored as base-$2^{256}$ digits, through both indices 168. For every $j\le168$ the uncentered coefficients are bounded by those of $\prod_{p+q>0}(1-x^py^q)^{-1}$, as sites of degree zero just pad the multiset. Its log value at $x=y=e^{-1/8}$ is at most $16\zeta(2)+64\zeta(3)<128$ by $1/(1-e^{-i/8})\le1+8/i$. Thus every retained coefficient even before the division by $j$ is smaller than $168\exp(128+336/8)<2^{256}$. Partial sums in Newton's identity are nonnegative. No packed row carries across digits, and exact division is digitwise by the identity.

## 6. Proof of B

### Creating the lower rows

Write $h=|\nu|$, $l=\ell(\nu)$ and $M=\lfloor s/4\rfloor$. We have $s\ge10^4$ and $k+h\le s/100$. Use $q=l+3$, $t=4M+3+h$ and the four bands of Section 4. Reserve $h$ additional sites at the distinct degrees
\[
                     4M+4,\ldots,4M+3+h .
\]
They lie strictly between the band degrees and the top degree. Their total $F$ is at most $0.011n$, since each degree is at most $1.011s$.

For each standard tableau of $\nu$ remove the numbered boxes in descending order, one per step. At the same step remove the rest of the prescribed degree from the first row if that row will still be at least as long as the second, and otherwise from the second. Use the reserved degrees in a fixed order throughout. These are horizontal strips since the long-row removals use columns beyond $\nu_1$, and both upper rows remain at least $0.889n$ long. The two-row endpoint $(W',Z')$ is independent of the tableau and satisfies
\[
      0.889n\le Z'\le W'\le W,\qquad W'+Z'=W+Z+h-F.
\]
Each occurrence of this shape in the remaining product contributes at least $f^\nu$ occurrences of $\rho$ by reversing the distinct Pieri chains. The character factors for the reserved sites are single complete symmetric functions because their degrees are distinct and do not occur elsewhere. This is essential for counting all the chains.

Put $n'=n-h$, $E=W'+Z'-n'$ and retain the profiles with $P\le0.76n$. The mean in Section 4 is at most $0.737n$, using $M\le s/4$ and $s\ge10^4$. Their weight fraction therefore exceeds $1/40$. Check the counts in (3) as follows.
\[
 \begin{aligned}
 &E\ge0.889n,\qquad qt\le0.011n,\qquad m=E-P-qt\ge0.118n,\\
 &|\kappa|=|q+Z'-n'|\le0.112n,\\
 &E-n'\le 2(k-1)+3h\le 0.03s,\\
 &m_0=n'-E+P-u+q(t-1)\ge1.
 \end{aligned}
\]
For the last line $P\ge u$ and $t-1\ge s-2$. Indices between the last band and $t$ have multiplicity zero during the two-row calculation. The reserved sites are restored afterwards. Distinct band assignments remain distinct after this operation. The top block has $l+3=r+1$ sites. Hence (2), (4) and the count in Section 4 give
\[
            \log\frac{D_n(\rho)}{f^\nu}\ge 2M\log208-\log(40(34M+1))
                                 \ge 2.665s .
\]
For the numerical inequality use $2\log208>10.675$, $M\ge s/4-1$ and $\log(40(34M+1))\le\log(360s)$. The resulting margin is positive at $s=10^4$ and increasing.

### Bounding the cost of the cap with the same tableau factor

We need the following general estimate. Let $\mu=(A,\eta)$, and let $0<x,y<1$. Then for every number of sites $j$,
\[
 \frac{I_j(\mu)}{f^\eta}\ \le\
 x^{-A}y^{-|\eta|}
 \prod_{d\ge1}(1-x^d)^{-1}
 \prod_{d\ge0,\ e\ge1}(1-x^d y^e)^{-1}.                         \tag{7}
\]

Indeed use the unrestricted symmetric polynomials before centering and retain the highest conditions on all but the first letter. Their degree in the first letter is $A$ and their remaining type is $\eta$. Classify the monomial factors at each site by the degree pair $(d,e)$ in these two groups of letters. For positive $e$ and multiplicity $m_{de}$ the character in the remaining letters is $h_{m_{de}}[h_e]$. Each product over the pairs is a subrepresentation of the full tensor power of degree $|\eta|$ by symmetrization, so its $\eta$ multiplicity is at most $f^\eta$ by Schur--Weyl duality. Pairs $(d,0)$ with $d>0$ carry only the scalar representation, and $(0,0)$ pads out the number of sites. Forgetting the bound on the total number of positive pairs gives the two generating products. All coefficients are nonnegative, proving (7).

By interlacing every remaining $\mu$ in (1) has the form $(Z+i,\eta)$, with $i\ge0$, $\eta/\nu$ a horizontal strip of length $j'\ge0$, and $i+j'\le k-1$. In fact $\rho_1\ge\mu_1\ge\rho_2$ and $\rho_{l'+1}\ge\mu_{l'+1}\ge\rho_{l'+2}$ for each $l'\ge1$. The sum over all horizontal additions of size $j'$ satisfies
\[
             \sum_{\eta/\nu\ {\rm horizontal},\,|\eta|-|\nu|=j'} f^\eta
                   =\binom{h+j'}{j'} f^\nu
\]
by taking the coefficient of a squarefree monomial in $s_\nu h_{j'}$ and applying Pieri. Dropping other restrictions only increases the sum.

Take $c=\pi/\sqrt6$, $x=\exp(-c/s)$ and $y=1/100$. In (7) the logarithm of the first product is at most $cs$ as in Section 4. That of the second is at most
\[
             \frac{y}{(1-y)^2(1-x)}
               \le \frac{y}{(1-y)^2}(1+s/c)\le0.009s
\]
by $-\log(1-u)\le u/(1-u)$. We have $Z+i\le W\le n+k$, so $x^{-(Z+i)}\le \exp(cs+c/100)$. Also $|\eta|\le h+k\le s/100$. Summing over the at most $k^2$ choices of $(i,j')$ and bounding the binomial coefficient by $2^{h+k}$ gives
\[
 L_b(\rho)\le f^\nu k^2\, 200^{h+k}
                   \exp(2cs+c/100+0.009s)
             \le f^\nu\exp(2.64s).
\]
For the last inequality $2\log k\le2\log s\le0.002s$ and $2c<2.566$. Combining with (1) proves B, since $\exp(2.665s)-\exp(2.64s)>\exp(2.66s)$ in the stated range.

## 7. Scope

The lower bound in (2) uses only one set of profiles, and (1) discards the benefit of the degree cap on the source. That loss can be material even in very small examples. The proof does not cover arbitrary lower diagrams, arbitrary gaps between the two long rows or the unrestricted ordinary comparison. It assumes no property of the canonical Foulkes--Howe map.


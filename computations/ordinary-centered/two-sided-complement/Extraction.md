# Extracting two partitions on opposite sides of a rectangle

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. This is a character calculation for ordinary multiplicities. Independent mathematical review and formal verification are pending.

## 1. A movable choice of width

Fix positive integers $b,s$ and a decreasing list $\rho$ of $b$ integers of sum $bs$. Let $\theta$ be the positive part of $\rho$, and $\kappa$ the absolute values of its negative entries in reverse order. Put $N=|\kappa|$, $L=\kappa_1$, with $L=0$ for the empty partition. Write $\rho^*=\rho+(L^b)$, a partition. Use $\epsilon=1$ for symmetric and $\epsilon=-1$ for exterior powers, writing $F_\epsilon^u$. We wish to compute
$$
 D_\epsilon(b,s;\rho)=
       [F_{\epsilon(-1)^L}^{\,b}(\operatorname{Sym}^{s+L})]_{\rho^*}.      \tag{1}
$$
Brackets indicate multiplicities in sufficiently many variables. In particular if $b>a$, $\lambda\vdash ab$ of length at most $a$ and $q=a+s>b$, take
$$
 \epsilon=(-1)^q,\quad g=b-a,\qquad
 \rho_i=q-\lambda_{b+1-i},\quad \rho^-=(\rho_{g+1},\ldots,\rho_b).
$$
Then
$$
 [s_\lambda]h_b[h_a]=D_\epsilon(b,s;\rho),\qquad
 [s_\lambda]h_a[h_b]=D_\epsilon(a,s-g;\rho^-).                      \tag{2}
$$
This is the [complement formula](../mixed-complements/Proof.md) (M), §1, at actual width $q+L=\max(q,\lambda_1)$. The same Cauchy argument works at any width at least $\lambda_1$. The excess partition $\kappa$ records **all** boxes to the right of column $q$.

Choose $n\ge1,k\ge0$. In the positive part set
$$
 \tau=(\theta_i)_{1\le i\le n},\qquad
 \nu=((\theta'_j-n)_+)_{1\le j\le k},\qquad
 \zeta=((\theta_{n+i}-k)_+)_{i\ge1},\qquad B=|\zeta|.
$$
Pad partitions by zeros. Assume
$$
        \tau_n>k+B+2N,\qquad
        \nu_k>B\ \ (k>0),\qquad
        b-n-\ell(\kappa)>B\ \ (L>0).                                \tag{3}
$$
Let $U,V$ have alphabets $x,y$ and dimensions $n,k$. Use spaces $Z,R$ with alphabets $z,r$ and dimensions at least $\max(1,\ell(\zeta)),\max(1,\ell(\kappa))$, respectively. In the following formulas $V$ is odd and the others are even. Let $P_j(U|V)$ denote the super symmetric power with ordinary character, zero for $j<0$, and put
$$
 \begin{aligned}
 W&=P_s(U|V),\\
 A&=\bigoplus_{\substack{0\le l\le B,\ 0\le h\le N\\l+h>0}}
          P_{s+h-l}(U|V)\otimes\operatorname{Sym}^l Z
                         \otimes\operatorname{Sym}^h R,\\
 \mathcal K&=F_\epsilon^b(W\oplus A)
        =\bigoplus_p F_\epsilon^{b-p}W\otimes F_\epsilon^p A .
 \end{aligned}
$$
The outer powers use the sign rule. Only degrees up to $B,N$ in $Z,R$ matter, so we need only $p\le B+N$. Denote by $\mathcal K^+$ its typical part in $U|V$ as defined in M §2. Thus we keep the hook Schur functions $HS_\xi(x,y)$ with $\xi_n\ge k$ at each pair of $Z,R$ types. Each fixed $p$ admits this positive decomposition since each site is a direct sum of super symmetric powers with ordinary auxiliary factors. One may split the sites according to the counts $l,h$ and apply the permutation algebra argument of M §2 separately.

For two alphabets $u,v$ write
$$
 D(u,v)=\prod_{i,j}(1-u_i v_j),\quad
 E(u,v)=\prod_{i,j}(1+u_i v_j)^{-1},\quad P(x,y)=E(x^{-1},y)^{-1}.
$$
The superscript $-1$ on an alphabet takes entrywise reciprocals. All auxiliary series are expanded at $z=r=0$.

**Two-sided extraction.** Under (3) the answer in (1) is
$$
 [s_\tau(x)s_\nu(y)s_\zeta(z)s_\kappa(r)]
 \ \frac{\mathcal K^+}{P(x,y)}
   D(x^{-1},z) E(y^{-1},z)
   D(x,r) E(y,r) D(z,r).                                           \tag{4}
$$
Here characters and representations are identified. The quotient before the corrections is an ordinary positive character by M (4). Each $D$ gives an alternating sum of exterior powers of the tensor of its two spaces. Each $E$ gives an alternating sum of symmetric powers. In particular (4) has no denominator in $x,y$ after typical cancellation apart from Laurent monomials from the dual factors. For $k=0$ every type is typical and $P=1$.

## 2. Remove the almost full columns

The proof has three parts. We first apply M (5) with more odd letters. We then switch to the missing letters in those columns and replace the typical projection by the one in the smaller alphabet. Finally we transpose the new auxiliary Schur type.

Use an odd alphabet $Y$ of size $L$ with variables $u$, listed before $y$. Write $w=u^{-1}$ and $\mathbf d(u)=\prod u_i$. Put
$$
 \mathcal G=F_{\epsilon(-1)^L}^{\,b}
          \left(P_{s+L}(U\oplus Z\mid Y\oplus V)\right),\qquad
 \widehat{\mathcal G}=\mathbf d(u)^{-b}\mathcal G .
$$
Use $\mathcal G^{\rm big}$ for the typical part with respect to $U\mid Y\oplus V$ after branching off $Z$, and use a hat for the same determinant twist. Both hatted characters are polynomials in $w$. Indeed, any one odd letter appears at most once per site, and the typical part is a direct summand for the ordinary block groups.

Cut $\rho^*$ at $n$ rows and $L+k$ columns. The new row label is $\tau+(L^n)$, the new column label below it is
$$
    \Big( b-n-\kappa'_L,\ldots,b-n-\kappa'_1,\nu_1,\ldots,\nu_k \Big),
$$
and the southeast part is still $\zeta$. The row and column separations required to prove M (5) are precisely $\tau_n+L>L+k+B$ and the last chosen column height below the cut greater than $B$, when there are chosen columns. These follow from (3). That algebraic identity uses none of the concentration or scale hypotheses from the subsequent estimates.

In extracting this column label in the $L+k$ odd letters, use the two smaller groups and multiply by $D(w,y)$. This is the factor between the blocks in the Weyl denominator $\prod_{i<j}(1-u_j/u_i)$ with the full ordered list in place of $u$. For a decreasing integer target, multiplying a character by that denominator and extracting the target monomial selects exactly its highest weight multiplicity by the alternant formula. This works also on Laurent polynomials. For the first block extract $\mathbf d(u)^{b-n}s_{\kappa'}(w)$. Also,
$$
     P(x,u)^{-1}=\mathbf d(u)^{-n}\mathbf d(x)^L E(x,w).
$$
The factor $\mathbf d(x)^L$ accounts for the row shift. The twist $\mathbf d(u)^{-b}$ remains after also removing the column shift. Substituting these expressions in M (5) gives exactly
$$
 [s_\tau(x)s_\nu(y)s_\zeta(z)s_{\kappa'}(w)]
 \ \frac{\widehat{\mathcal G}^{\rm big}}{P(x,y)}
   D(x^{-1},z) E(y^{-1},z)
   E(x,w) D(y,w) E(z,w).                                            \tag{5}
$$
In particular $E(z,w)$ comes from the old correction on the deleted odd letters and must be retained even when $k=0$. The quotient by $P(x,y)$ is already regular by M (4).

## 3. Changing the typical projection

In the smaller alphabet $U|V$ the full character $\widehat{\mathcal G}$ has a positive hook Schur expansion. To see it directly, rewrite a site using
$\bigwedge^{L-h}Y=\det(Y)\otimes\bigwedge^h Y^*$. Its parity changes by the common $L\bmod 2$ and by $h\bmod2$ on the indicated factor. A common parity reversal on all sites interchanges symmetric and exterior powers. Indeed the transposition signs before and after reversal differ by $(-1)^{1+d_i+d_{i+1}}$ for adjacent factors of original parities $d_i,d_{i+1}$. The terms $d_i+d_{i+1}$ are removed by conjugating on tensors by $(-1)^{\sum i d_i}$. Thus
$$
 \widehat{\mathcal G}
 = F_\epsilon^b\left(\bigoplus_{l\ge0,\ 0\le h\le L}
      P_{s+h-l}(U|V)\otimes\operatorname{Sym}^l Z\otimes\bigwedge^h Y^*
                          \right),                                \tag{6}
$$
where $\bigwedge^h Y^*$ has parity $h\bmod2$. Let $\widehat{\mathcal G}^{\rm small}$ keep the typical hook Schur functions in this expansion, taking the $Y^*, Z$ types as coefficients.

The character $\widehat{\mathcal G}^{\rm big}$ consists only of smaller typical types. Indeed each large typical term before branching in $u,y$ is
$$
   \mathbf d(u)^{-b} P(x,y)P(x,u)\,s_\alpha(x)s_\omega(u,y)
$$
up to an auxiliary $Z$ factor, with $\alpha_n\ge k+L$. In $P(x,u)$ factor out $\mathbf d(u)^n\mathbf d(x)^{-L}$. The shifted row label is still at least $k$ in every coordinate. The remaining factor $\prod_{i,j}(1+x_i w_j)$ is polynomial in $x$ with a positive Schur expansion by exterior Cauchy. Therefore after extracting the common $P(x,y)$ every ordinary row label has last part at least $k$, and each term reassembles into a smaller typical type by M (4). Coefficients may first be viewed as Laurent characters in $w$.

On the other hand all ordinary row types of $\widehat{\mathcal G}-\widehat{\mathcal G}^{\rm big}$ have last part less than $k+L$, by the skew branching formula of M §2 on a large atypical type. The same upper restriction holds on the row labels in its smaller hook Schur expansion, even if some coefficients have signs. Indeed, in $HS_\xi$ the largest $x$ degree gives the pair of Schur labels formed by the top $n$ rows and the transposed lower part. All other $x$ labels are contained in the top rows. A violating term of maximal top degree therefore cannot cancel in the ordinary Schur expansion. Different hook labels have different leading pairs.

It follows that after division by $P(x,y)$ the difference between the small and large typical parts has only row labels with last part below $k+L$. The factor $E(x,w)$ in (5) can increase that part by at most $N$, since the required $w$ degree is $N$. Tensoring by a polynomial dual in $D(x^{-1},z)$ cannot increase the last part, by adjunction and the containment rule for tensor products. Thus (3) permits replacement of $\widehat{\mathcal G}^{\rm big}$ by $\widehat{\mathcal G}^{\rm small}$ in (5).

## 4. Transposing the missing letters

Now work in symmetric functions of $w$ through degree $N$. Lift (6) by allowing all $0\le h\le N$ with exterior powers in this formal alphabet. Specializing to $L$ letters recovers the required terms, including after the typical projection, since the projection takes place in $x,y$. The coefficient of $s_{\kappa'}(w)$ is unchanged by specialization as $\ell(\kappa')=L$. The empty case uses just degree zero.

Apply the involution $\omega:p_j(w)\mapsto(-1)^{j-1}p_j(r)$, which transposes Schur labels. It turns $E(x,w),D(y,w),E(z,w)$ into $D(x,r),E(y,r),D(z,r)$ respectively, by expanding the logarithms. In (6) it turns the graded exterior factor into the ordinary symmetric factor in $\mathcal K$ even inside the outer power. Indeed a cycle of length $i$ on an $h$ block contributes a factor
$$
                (-1)^{(i-1)h} e_h(w_1^i,w_2^i,\ldots)
      \ \longmapsto\ h_h(r_1^i,r_2^i,\ldots),
$$
where $e_h,h_h$ denote the elementary and complete symmetric functions. This follows on each power sum monomial from $ij-1=(i-1)j+(j-1)$. The sign from $P_{s+h-l}(U|V)$ is unchanged. Cycles give the whole outer power by averaging permutations. Thus $\omega$ takes the small typical part to $\mathcal K^+$, proving (4). $\square$

## 5. A source bound without signed corrections

In (2) suppose $n>g$. Write $\tau^-=(\tau_{g+1},\ldots,\tau_n)$, and form $W^-,A^-,\mathcal K^-$ using $n-g$ even letters, degree $s-g$ and outer order $a$. All the lower partitions $\nu,\zeta,\kappa$ are unchanged. Then
$$
 D_\epsilon(a,s-g;\rho^-)
 \le
 [s_{\tau^-}s_\nu s_\zeta s_\kappa]\mathcal K^-.                    \tag{7}
$$
There is no typical projection or division on the right.

Indeed start with the actual label $(\rho^-)^*$. In the large alphabet construction, split off the southeast part $\zeta$ in $Z$ by skew branching. Its factor is $s_\zeta$. The remaining hook gives the row label $\tau^-+(L^{n-g})$ and the column label of §2, unchanged since $a-(n-g)=b-n$. On splitting that column label into the first $L$ and the last $k$ entries the corresponding tensor product occurs once by the highest vector. In $P(x,u)$ choose all factors $u_j/x_i$, and in $P(x,y)$ choose the constant term. These choices give a summand by their extremal degrees. After the determinant twist we obtain exactly the type $(\tau^-,\nu,\zeta,\kappa')$ in the full character. All terms are positive here. Transpose the last alphabet as in §4 to obtain (7).

The underlying $A^-$ embeds in $A$ by multiplying in every summand by one copy of each of the first $g$ even letters. This preserves parity, the $GL(Z)\times GL(R)$ action and weights on the old letters. In particular it preserves the full diagonal weight when each of the new letters is assigned value one. This observation will be used only to compare multiplicities and traces.

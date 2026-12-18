# Foulkes multiplicities by pairs and triples

18 December 2026. A proof proposal in characteristic zero, pending independent review. The argument for (1) is self-contained apart from standard representation theory. Sections 5 and 6 use an extra term to give strict comparisons.

## 1. A finite comparison

**Proposed theorem.** For integers $b\ge a\ge2$ and $\lambda\vdash ab$,
\[
                ab-\lambda_1\le2a+1\quad\Longrightarrow\quad
                     [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].    \tag{1}
\]
There is no lower bound on the height and no asymptotic qualification. We prove a stronger comparison of individual increments when $a\ge5$.

Write $\lambda=(ab-|\mu|,\mu)$ and $V$ for the space of letters in $\mu$. Use $V_s=\operatorname{Sym}^s V$. For $a<n\le b$ put $D=|\mu|-n$. Use zero for missing parts. Put
\[
 M_{j,c}=[s_{(jc-|\mu|,\mu)}]h_j[h_c],\quad
 K_n=M_{n,a}-M_{n-1,a},\quad C_n=M_{a,n}-M_{a,n-1}.
\]
Thus $K_n$ and $C_n$ measure the increases in outer and inner degree at fixed tail. For $a\ge5$ the preceding first rows are legal since $|\mu|+\mu_1\le4a+2\le a^2$. We prove
\[
 K_n\ \ge\ [s_\mu]\ h_n\sum_{l\ge0}h_l\left[\sum_{d=2}^{a-1}h_d\right]
                      \ =\ C_n.                                  \tag{2}
\]
Here $D\le a\le n-1$. For $D<0$ the middle term vanishes and $K_n\ge0$ by multiplication by the pure initial generator. The equality is proved in Appendix A. Summing $K_n-C_n$ gives (1).

More generally the left inequality of (2) works profile by profile, simultaneously for every multiset of degrees $2\le d_1,\ldots,d_l\le a-1$ with sum $D$ satisfying
\[
 s=n-2l-\#\{i:d_i\ \text{odd}\}\ \ge\
       \max\big(\{0\}\cup\{d_i-\mathbf1_{d_i\ {\rm odd}}:1\le i\le l\}\big).
                                                                    \tag{3}
\]
In this generalization, restrict the middle expression to the indicated profiles, assume $|\mu|+\mu_1\le a^2$, and draw no conclusion about the rest of $C_n$. For $D\le n-2$, (3) follows from
\[
 s=n-D+\sum_i(d_i-2-\mathbf1_{d_i\ {\rm odd}}).
\]
Every summand on the right is nonnegative. Section 3.1 handles the additional case $D=n-1$.

## 2. Evaluation after removing one power per site

Call a vector argument a site. Let $F$ be a site-symmetric polynomial of degree between one and $a$ at every site, representing zero in the quotient of Appendix A. Substitute $v_i=z_i u_i$ and divide by $\prod_i z_i$. The result lies in
\[
              (z_i^a:1\le i\le n)
                 +\left(\sum_i z_i (u_i)_h:1\le h\le\dim V\right).
                                                                    \tag{4}
\]
Indeed the multipliers of the linear relations have positive degree on every site, which permits the division. Group some sites into disjoint blocks $B_j$. Set $z_i=c_i t_j$ on $B_j$ where $\sum_{i\in B_j} c_i u_i=0$. Set every other $z_i$ to zero. The remaining $u_i$ at these zero positions are still free evaluation vectors. By (4), the coefficient of $\prod_j t_j^{d_j}$ vanishes whenever $0\le d_j<a$ for all $j$.

For a profile in (2) or (3), start with $f$ in $V_n\otimes\bigotimes_i V_{d_i}$, symmetric in equal-degree positions. Transfer one power from the donor of degree $n$ to each position. The operators $E_{i0}$ replace a letter at the donor by the same letter at position $i$. They commute. Polarize the remaining donor into $n-l$ singletons and symmetrize all sites. This defines the linear map to the quotient. Equivalently, up to a nonzero normalization, multiply the symmetric multilinear polarization of $V_n$ on the $n$ sites by the orbit sum of the extra powers $d_i$ on distinct sites. The steps preserve the letter action. Distinct $d_i$ give distinct degrees $d_i+1$ at the nonsingletons.

First restrict to (3). Suppose a nonzero sum of inputs maps to zero. Choose a nonzero input with the greatest $l$. Assign its degrees to $l$ blocks, of size two for even $d_i$ and three for odd $d_i$. The number of unassigned sites is exactly $s$. Take the coefficient in (4) after substitution with these positive exponents $d_i$.

Every block needs a nonsingleton. By maximality, each has exactly one and the unassigned positions are singletons. The degree of each nonsingleton must be its prescribed exponent plus one. Thus only the selected profile contributes, up to permutations already accounted for by symmetry. In particular there is no cancellation from a profile with a different number of odd degrees. The test has the same positive combinatorial normalization for every choice of which site in each block carries the extra degree.

## 3. Testing the last odd degree

On an even block use two identical directions $u_i$ and coefficients $(1,-1)$. On an odd block other than a possible last one use three identical directions and coefficients $(1,1,-2)$. The sums of the $d_i$th powers of these coefficients are $2$ and $2-2^{d_i}$ respectively, both nonzero. The extra singletons evaluated at the block direction transfer one additional box on a pair and two on a triple. Evaluating $j$ polarized slots of a symmetric power of degree $p$ at the same direction is the $j$th transfer divided by $p(p-1)\cdots(p-j+1)$.

Consequently each such block acts up to nonzero scalar by $E_{i0}^{t_i}$ on the original input, with $t_i=2$ or $3$. We may put these powers in any order. The power $E_{i0}^{t_i}$ from bidegrees $(p,d_i)$ is injective when $p-t_i\ge d_i$, by the two-position $\mathfrak{sl}_2$ strings. If all degrees are even, the final donor degree $s$ suffices. If some degree is odd, save any one odd block until last. The donor after each of the other blocks still has degree at least $s+3$, which suffices by (3). The free singleton directions give the full polarization of the remaining donor.

For the last odd degree $d$, the donor has degree $s+3\ge d+2$. Apply the original single transfer, leaving
\[
                   V_p\otimes V_{d+1},\qquad p=s+2\ge d+1 .
\]
It is injective. With at least two letters the image has exactly the types of at most two rows with second part $0\le j\le d$, by Pieri and the source degrees. We check that the last block evaluation detects all these types, leaving other variables as independent coefficients.

Use three directions $u_i=(1,t_i)$ in the first two letters, and let $c=(t_2-t_3,t_3-t_1,t_1-t_2)$, so $\sum c_i u_i=0$. Give the remaining $p-2$ singletons direction $(1,T)$. On a highest polynomial with diagonal value
\[
                 (v_1w_2-v_2w_1)^j v_1^{d+1-j} w_1^{p-j}
\]
in the extra position $v$ and donor $w$, the test gives, up to an overall nonzero constant,
\[
  \frac1{\binom pj}\sum_{i=1}^3 c_i^d
         [z^j](1+(T-t_i)z)^{p-2}
                       \prod_{h\ne i}(1+(t_h-t_i)z).              \tag{5}
\]
For $j\le p-2$ the coefficient of $T^j$ is $\binom{p-2}{j}\sum_i c_i^d/\binom pj$. It is nonzero at $(t_1,t_2,t_3)=(0,1,-1)$. For $j=p-1$ we must have $d=j$, an odd integer at least three. Use the same triple and take $T=1$. The first summand before dividing is $-2^d(d-1)$, the second zero, and the third strictly negative. Thus the test is nonzero also on this last type. For one letter only the $j=0$ test is needed and all directions can be one.

The joint kernel over all balanced choices of directions is invariant under the letter group. Each tested type has multiplicity one in the two positions, so (5) proves injectivity on their sum. The preceding transfers were injective too, contradicting the required vanishing. When $l=0$ there are just the $n$ free singleton directions. This proves (3) and hence (2) when $D\le n-2$.

### 3.1. The extra box

We need an auxiliary statement with $m\ge4$ sites, no degree cap and excess $m-1$. Take the map of Section 2 on all profiles of this excess, including the single degree $m-1$. After division by $\prod z_i$, evaluate on all choices $\sum_i z_i u_i=0$. We claim the joint test is injective. This includes evaluating the undivided polynomial on any $m$ vectors summing to zero by taking all $z_i=1$.

For $m=4$ there is only the profile $(3)$. For $m=5$ the profiles are $(4)$ and $(2,2)$, and Appendix C checks their joint test directly. Assume now $m\ge6$. Test a pair of identical directions with coefficients $(1,-1)$ and ask for excess two on the pair. Exactly one position on it must have excess two. The other $m-2$ sites, with arbitrary balanced variables, now test excess $m-3$ there. For every profile with a two, the input to this smaller test is obtained by singling out a two and transferring two donor letters to it. The resulting block direction is an independent variable. The transfer is injective since $m-2\ge2$, and the residual profile determines the original one. By induction, no such profile occurs in a relation.

Next test three identical directions with coefficients $(1,1,-2)$ and ask for excess three. Exactly one position has that excess. The same proof applies with $m-3$ sites and a transfer of three. Whenever this is needed $m\ge7$, since a partition of five into parts at least three cannot contain a three. In particular $m-3\ge4$.

Every remaining profile with two or more parts now satisfies (3). In fact $s=1+\sum_i(d_i-2-\mathbf1_{d_i\ {\rm odd}})$, and each summand is at least two. The maximal-support test of Sections 2 and 3 removes such profiles, since an input on a single extra position cannot affect that test.

For a single degree $d=m-1\ge3$, including the base $m=4$, the initial transfer is injective. Apply (5) with $p=d$. The cases $j\le d-2$ follow as before, since $\sum c_i^d=2^d+2(-1)^d\ne0$. At $T=1$ the numerators for $j=d,d-1$ respectively are
\[
        -2^d+(-1)^d 2^{d-1},\qquad
        -(d-2)2^d+(-1)^d(d+1)2^{d-2}-2\mathbf1_{d=3}.
\]
Both are negative. This completes the induction.

Return to $D=n-1=a$ with $n=a+1\ge6$. The degree $a$ profile is excluded in (2). Repeat the first pair and triple tests and give the remaining sites a common additional scaling variable. Both block exponents, the selected excess and its complement, are strictly below $a$, so (4) gives exactly the uncapped test on the remaining sites. This removes twos and threes. All other profiles satisfy (3), proving (2).

## 4. Small degrees and examples

Write $S$ and $T$ for the left and right multiplicities of (1). The diagonal gives equality. Height greater than $a$ gives zero source. For $a=2$ the two-row comparison is equality by counting partitions in a rectangle and transposing them before taking successive weight differences. For $a=3,4$ the degree cap argument of Appendix A covers $\mu_1\le a$. Indeed $|\mu|+\mu_1\le a\mu_1$ at height at most $a$.

For each $a<m\le2a+1$ list every partition $\nu$ of size at most $2a+1-m$, largest part at most $m$ and length at most $a-2$. Set $\mu=(m,\nu)$. Run $b$ from $a+1$ to $m$, skipping $ab-|\mu|<m$. The counts are
\[
\begin{array}{c|r|r|r|r}
 a&\text{cases}&S=T&S<T&S>T\\ \hline
 3&18&18&0&0\\
 4&46&35&11&0
\end{array}
\]
To reproduce the counts, compute a weight by counting multisets of the indicated outer size of nonnegative exponent vectors of the indicated inner size with that weight as sum. Take the alternating sum at $\lambda+\delta-\pi\delta$ over permutations $\pi$ with signs, where $\delta=(r-1,\ldots,0)$ on $r=\ell(\lambda)$ letters. For $b>\mu_1$ the source is constant by the degree cap and the target is nondecreasing by multiplication by the pure initial form. This completes (1).

For example, take $a=7$, $n=8$ and $|\mu|=14$. The permitted excess degrees are $(6),(4,2),(3,3),(2,2,2)$. For $(3,3)$ the remaining donor size is $s=2$, which requires the last triple test. The following exact multiplicities illustrate the possible surplus in (2).
\[
\begin{array}{c|r|r|r}
   \mu & C_8 & K_8 & K_8-C_8\\ \hline
   (8,6)&4&12&8\\
   (8,4,2)&3&22&19\\
   (8,2,2,2)&1&6&5
\end{array}
\]

## 5. One double at arbitrary height

The same block tests give an additional independent family on bounded profiles. Suppose $a\ge100$, $1\le H\le a/100$, $a<n$ and $|\mu|+\mu_1\le a^2$. Then
\[
 \begin{split}
 K_n\ge [s_\mu]\sum_{l=0}^H
         \left(h_{n-l}+s_{(n-l-1,2)}\right)
                  h_l\left[\sum_{i=3}^{H+1} h_i\right] .
 \end{split}                                                       \tag{6}
\]
In the Schur term the low sites are a single double and $p=n-l-1$ singletons. The first summand dominates $h_n h_l[\sum_{d=2}^H h_d]$ by a single transfer to each site as in Section 2. This works for every height.

Use the full spaces in (6) before quotienting. Choose the largest number of nonsingletons occurring in a proposed relation. Test any profile without a double at this maximum on blocks for its excess degrees $d_i$ exactly as before, using identical directions within each block. The coefficient requires one nonsingleton in each block, and every prescribed excess is at least two. Thus it ignores all profiles with a double. At most $2H$ further singleton transfers are needed on these blocks. Even afterwards the donor has at least $n-3H$ letters, so these transfers are injective starting at the full degrees $d_i+1$.

For a profile with a double at the maximum use the same blocks for all high positions and another triple for the double, asking for excess one there. Only this profile can contribute. For the high positions we transfer from the first slot of $(p,2)$, taking representatives modulo the image of $E_{*0}$ as in Appendix B. The donor first part after these transfers is at least $n-3H-1$, and no high degree exceeds $H+3$. Thus the projected transfers are injective. The extra triple takes two more singleton arguments for evaluation.

To verify that the actual evaluation uses this quotient, let $p'$ be the remaining first part. For a polynomial $B$ of degrees $(p',2)$ the test on the triple is the polarization
\[
          \sum_{i=1}^3 c_i B(u_i,u_i;u_h,\ h\ne i,\ w_1,\ldots,w_{p'-2})
                   \qquad\left(\sum_i c_i u_i=0\right).
\]
If $B=E_{*0}L$ for degrees $(p'+1,1)$, the $i$th evaluation is $p'+1$ times the value of $L$ at $u_i$ in the linear slot and at all three $u_h$ and the $w$'s in the symmetric slots. The sum vanishes by the relation. The test therefore ignores the components removed by projection, since the preceding transfers commute with $E_{*0}$. It detects the remaining type $(p',2)$ by (5) with $d=1$, $j=2$ and $p=p'$. Indeed with $t=(0,1,-1)$ and $T=0$ the numerator is $-2-2(2+3(p'-2)+\binom{p'-2}2)$, which is nonzero. With one letter the double component is absent. This proves joint independence and (6).

In (6) one can instead use the entire input of (3) for the first summand. At the maximal number of nonsingletons, use the tests in Sections 2 and 3, allowing the final noncollinear triple. They still ask for excess at least two in every block and therefore ignore every term containing a double. The double test then works unchanged. In particular the second summand of (6) can be added to the full $C_n$ in (2) when $|\mu|\le2a$.

## 6. A strict comparison near the boundary

Suppose $a\ge10^6$, $b>a$ and $t=\lfloor\sqrt a/10\rfloor$. Take any partition $\nu$ of height and width at most $t$ with $\nu_1\ge2$. Then for
\[
            \lambda=(ab-2a,\,2a-|\nu|,\,\nu)
                           \qquad T-S\ge 2^t .                    \tag{7}
\]
If the parts of $\nu$ are even, $S>0$ as well. Both the number of rows and their lengths below the second row may tend to infinity.

Take $n=a+1$, $H=\lfloor a/100\rfloor$, $h=\ell(\nu)$. Use the second summand of (6). Its $l$ high sites have degrees $d_i+1$, so the excess degrees $d_i$ must sum to $a-2$. Require $h$ distinct degrees $t+1,\ldots,t+h$. For each $0\le i<t$ put $v=4t+4i$ and independently use one of
\[
                        (v,v+3),\qquad(v+1,v+2).
\]
The two choices have the same sum. Distinct choices give distinct multisets. Complete the total with copies of $3t$ and $3t+1$. Indeed the sum used before completion is at most $14t^2$ and $100t^2\le a<100(t+1)^2$. If the remaining amount is $3tq+r$ with $0\le r<3t$, then $3t\le q\le35t$. Use $r$ copies of $3t+1$ and $q-r$ copies of $3t$. All the excess degrees are at most $8t$, and $l\le38t\le H$. The $h$ prescribed degrees remain unique.

Start with the two-row donor $(n-l-1,2)$. Use the first prescribed site to extend row two to $\nu_1$, then use successive prescribed sites to add rows $\nu_2,\ldots,\nu_h$. At each step put the unused boxes of that site in the first row. These are horizontal strips since the donor first part exceeds $t$ and the rows of $\nu$ decrease weakly. All remaining groups contribute their one-row type. Pieri thus gives a copy of $\mu=(2a-|\nu|,\nu)$ for each of the $2^t$ profiles. The joint independence above and the other nonnegative increments prove (7).

If $\nu$ is even, the whole tail $\mu$ is even. Pair equal columns of height at least two in $\lambda$ and form a squared initial determinant for each pair on distinct sites within the pair. Assign sites cyclically through the pairs. There are $(|\mu|+\mu_1)/2\le2a$ assignments, so each site has degree at most four. Pad to degree $b$ by the initial letter. Averaging over sites gives a highest vector of shape $\lambda$, nonzero on generic real inputs with positive initial coordinates. This proves $S>0$.

## 7. The next degree and two forced relations

Here is an exact reduction for $|\mu|=2a+2$, $a\ge5$. For increments at $r\ge a+2$ we have $D=|\mu|-r\le a$ and $D\le r-2$. The proof of (3) applies. The cost formula in Appendix A still deletes exactly the single part $a$ at $D=a$, because the remaining cap is at least $a$. Thus only the first increment needs a further argument.

Put $n=a+1$ and $P=[\text{degree }n]\sum_{l\ge0} h_l[\sum_{i\ge2}h_i]$. Let $U$ be the character in degree $2n$ of the quotient of Appendix A on $n$ sites with no upper cap. The cap can be replaced by any bound $c\ge 2n$, since all sites have positive degree. The quotient argument of Appendix A applies with $(n-1)c\ge4n$, the inequality needed for the lifting step. We claim
\[
                 K_n-C_n=[s_\mu]\left(U-h_n P+
                               e_2[h_n]+s_{(n,n)}\right),           \tag{8}
\]
where $e_2$ is the elementary symmetric function.

To verify (8), use the Weyl expression in Appendix A. For the outer increment, removing the empty sites leaves exactly $n$ positive sites. In $U$ a site exceeding $n-1$ has degree $n$ or $n+1$. After multiplication by $W$ the terms to discard are
\[
   h_{n+1}h_{n-1}+h_n(h_{n-2}h_2-h_1h_{n-1})
                     =h_{n+1}h_{n-1}+h_n s_{(n-2,2)} .
\]
For the inner increment first take one site of degree $n$. The remaining $n-2$ sites have residual total degree $n$ and cap $n-1$. Relative to $P$, the cap deletes $h_n$. The count restriction deletes
\[
         h_n+h_{n-2}h_2-h_1h_{n-1}=h_n+s_{(n-2,2)} ,
\]
from $n$ or $n-1$ positive sites. These deletions are disjoint. Two sites of degree $n$ contribute $h_2[h_n]$ separately. Subtracting the inner increment from the outer one and using Pieri gives (8).

The profile map of Section 2 now runs from the module of character $h_n P$ to the quotient of character $U$. Two submodules are necessarily killed. To see the first, identify the profiles of $P$ with centered symmetric polynomials on $n$ sites in degree $n$. The profile orbit sums span by eliminating linear sites using the centering relation. Their dimensions agree by the uncapped Weyl calculation in Appendix A, since the count is unrestricted in this degree. Equivalently, the symmetric polynomials on independent sites split as the polynomials in their mean times the centered ring, and removing the mean multiplies the character by $W$.

The multilinear polarization $e(v)$ on the sites of a form $v\in V_n$ gives a copy of $V_n$ in this centered ring. The map on this copy and the donor is multiplication of two such polarizations. Indeed any linear relation from centering has a multiplier positive at all sites after multiplication by the donor. Hence the alternating square of $V_n$ is killed.

A second copy of $V_n$ in $P$ comes from the one-site power sum. These copies are independent, as seen by using three scalar values $1,1,-2$ and zeros elsewhere. In the donor times the power sum, the rectangular component $(n,n)$ vanishes. Its highest polynomial is $[xy]^n$ for the first two-coordinate determinant $[xy]$. After polarization in $x$, evaluating $y$ at any site makes one determinant vanish. Thus the direct sum of both forced submodules has precisely the correction character in (8).

If these exhaust the kernel, the comparison follows at this degree. This is sufficient only. Further kernel could be compensated by unused quotient dimension. The finite computation on two letters finds just these forced relations for $4\le n\le10$. The general kernel and the unrestricted ordinary conjecture remain open here.

## Appendix A. The two multiplicity estimates

For the increments assume $|\mu|+\mu_1\le a^2$ and $n>a$. The initial description of the multiplicities applies whenever the displayed first row is legal. Write $m=\mu_1$ and $R=\dim V\ge\ell(\mu)$. A site means a vector argument. To obtain $M_{j,c}$, dehomogenize each of the $j$ sites in a new initial letter. Raising into this letter is simultaneous differentiation in the other letters. Hence $M_{j,c}$ is the multiplicity of type $\mu$ in symmetric translation-invariant polynomials of degree at most $c$ at every site. This follows also by homogenizing back, since the initial weight is $jc-|\mu|$.

Every such polynomial of type $\mu$ without a cap has degree at most $m$ at each site by Pieri. Thus the source is constant for $b\ge m$ at fixed $a,\mu$, whenever the first row is legal. The target is nondecreasing in $b$ by multiplication by the pure initial generator, which commutes with raising. In particular $m\le a$ gives comparison from $b=a$ if $|\mu|+m\le a^2$.

For $C_n$ use $W=\prod_{i=1}^R(1-x_i)$ on the alphabet $X=(x_1,\ldots,x_R)$ of $V$. Extracting the first row by the Weyl formula gives
\[
            M_{j,c}=[s_\mu(X)] W h_j[1+h_1(X)+\cdots+h_c(X)].
\]
Indeed set the initial variable to one by homogeneity. Its crossing Weyl factors give $W$ and those on $X$ extract the remaining Schur coefficient. This identity is used only at legal first rows.

Through degree $|\mu|=n+D$ with $D\le a-1<n$, the change from cap $n-1$ to $n$ requires exactly one site of degree $n$, contributing $h_n$. After that factor, the size and count restrictions on the remaining sites have no effect through degree $D$. Every positive site costs at least one box and empty sites supply the rest. The unrestricted symmetric algebra on positive sites has character
\[
       \left(\sum_{i\ge0}h_i(X)\right)
                    \sum_{l\ge0} h_l\left[\sum_{d\ge2}h_d(X)\right].
\]
The first factor cancels $W$. This proves equality in (2) for $D\le a-1$. If $D<0$ there is no possible contribution.

If $D=a$ then $n=a+1$ and the residual cap $n-1=a$ still excludes no term. The only loss from the count of $a-1$ remaining sites consists of $a$ singletons, with character $h_a$. This correction occurs in top residual degree, so only the constant term of $W$ affects it. Subtracting $h_a$ from the unrestricted residual expression is exactly the deletion of the single part $a$ in (2).

For $K_n$ use $n$ labeled sites with degrees between one and $a$ at each. Quotient by the sums
\[
                  \sum_{h=1}^R\left(\sum_{i=1}^n(v_i)_h\right)G_h,
\]
where the $G_h$ themselves have positive degree at every site and terms above the cap are dropped. Take invariants under permutations of the sites. We claim that the multiplicity of type $\mu$ in this quotient is exactly $K_n$.

The lifting step uses the argument of [Xuyang Peng, Asymptotic Foulkes' conjecture in every fixed dimension, Lemma 2.2](https://hexagonmath.org/pdf/2612.01518v1#page=5). We recall it to specify the range and the quotient.

Let $x_0$ be the initial letter, $\mathcal P=\operatorname{Sym}(\operatorname{Sym}^a(\mathbb C x_0\oplus V))$ and $z=[x_0^a]$ its initial generator. At outer degree $n$ in $\mathcal P/(z)$ the site degrees after dehomogenizing are $1,\ldots,a$. The raising operators $E_{0h}$ act by simultaneous differentiation, dropping constants at a site. In the labeled monomial norm with squared norm $\prod_i\alpha_i!$ for multi-indices $\alpha_i$ in the $V$ letters, their adjoints are the multiplications in the displayed relations with overflow discarded. Averaging is exact, so the orthogonal complement to these images inside the symmetric subspace is the joint kernel. The inner product is unitary for the letter group, so this computes the isotypic multiplicities of the quotient.

The joint kernel in the quotient lifts from $\mathcal P$ at type $\mu$. For this last assertion use instead the unitary metric from all the letters including $x_0$, and work in $\mathcal P_{n-1}$ tensored with exterior forms on $V$. Write $\epsilon_i$ for exterior multiplication and $\iota_i$ for its adjoint. The differential $\partial=\sum_i E_{0i}\epsilon_i$ is equivariant in $V$. On one-cochains its Laplacian is
\[
           \sum_i E_{i0}E_{0i}+ E_{00}
                        -\sum_{i,j} E_{ji}\epsilon_i\iota_j.
\]
This follows by commuting raising and lowering operators. Including the exterior degree, the middle term is $(n-1)a-|\mu|+1$. By the quadratic Casimir on the tensor product, the last sum before its minus sign acts by $\mu_i-i$ when a single box is added to polynomial type $\rho$ in row $i$ to make $\mu$. Indeed this is half the difference between the eigenvalue at $\mu$ and the sum of those at $\rho$ and $(1)$, for $c_R(\xi)=\sum_i\xi_i(\xi_i+R+1-2i)$. The bound is $m-1$, so the Laplacian is positive under the stated area condition.

Lift a quotient cocycle equivariantly. Its differential is $z$ times a closed one-cochain. Positivity gives a primitive, so subtract $z$ times that primitive to obtain a cocycle in $\mathcal P_n$. The kernel on cocycles is $z$ times the cocycles of outer degree $n-1$. These two multiplicities are $M_{n,a}$ and $M_{n-1,a}$ by the highest weight condition, proving the assertion about $K_n$.

## Appendix B. Transfers with a two-row donor

We include the projected transfer used in Section 5. It is also used in the companion note on the height restriction.

Realize the Schur module $V_{(p,2)}$ in degrees $(p,2)$ of positions $0,*$ by imposing $E_{0*}=0$. Here $E_{ij}$ replaces a letter at position $j$ by the same letter at $i$, as a derivation. To send a box to an ordinary position $i$ of degree $d$, apply $E_{i0}$ and project orthogonally back onto the kernel of $E_{0*}$ in degrees $(p-1,2)$.

This operation is injective for $p\ge d+4$. Indeed in the factorial monomial norm the transfer before projection has squared norm at least $p-d$ times the input squared norm, by the commutator and adjunction. If $E_{0*}f=0$ then
\[
                       E_{0*} E_{i0} f=-E_{i*}f .
\]
The squared norm on the right is at most $2(d+1)\|f\|^2$, by the two-position $\mathfrak{sl}_2$ decomposition. On the nonkernel in degrees $(p-1,2)$ the squared singular values of $E_{0*}$ are at least $p-1$. In fact the smallest positive one comes from the string with highest degrees $(p,1)$ and equals $p-1$. Thus the squared norm lost is at most $2(d+1)/(p-1)$ times the input squared norm, strictly less than $p-d$.

These projected transfers commute in the sense that changing their order does not affect the final vector at fixed destination degrees. The kernel realization is the orthogonal model for the quotient by the image of $E_{*0}$ from the adjacent weight. The transfers commute with $E_{*0}$ and with each other, so they act on this quotient before choosing orthogonal representatives. Thus a uniform shift within any equal-degree group preserves its symmetry.

## Appendix C. The five-site calculation

This verifies the sole joint base case of Section 3.1 using seven small determinants. Write $[xy]$ and $[xyz]$ for determinants on the first two and three coordinates respectively. The domain is
\[
                  V_5\otimes(V_4\oplus\operatorname{Sym}^2 V_2).
\]
For each $0\le j\le4$ use the following two columns of type $(9-j,j)$.
\[
 F_j(x,y)=x_1^{5-j}y_1^{4-j}[xy]^j,\qquad
 G_j(x,y,z)=[t^2]F_j(x,y+tz).
\]
There are three more columns
\[
 L_k(x,y,z)=x_1^{5-k}[yz]^{2-k}[xyz]^k,\qquad 0\le k\le2.
\]
They have types $(7,2)$, $(6,2,1)$ and $(5,2,2)$ in that order. They lie in the $V_{(2,2)}$ sector in $y,z$, as seen by setting $y=z$. Together these give a basis of highest vectors by $\operatorname{Sym}^2 V_2=V_4\oplus V_{(2,2)}$ and Pieri. Columns requiring more letters than available are omitted.

Use the following three rows of evaluation data, completing each with the negative of the sum as fifth site.
\[
\begin{array}{c|rrrr}
 A&(-2,1,1)&(2,-1,-1)&(1,1,1)&(2,0,1)\\
 B&(-2,0,0)&(1,-1,1)&(-2,1,0)&(-1,0,-1)\\
 C&(1,-1,-1)&(1,-1,0)&(-2,1,0)&(-1,0,0)
\end{array}
\]
Polarize the $x$ variable on all five sites, summing over subsets of size $j$ or $k$ for the determinant factors and placing the $x_1$ factors on the complement. Sum the $y$ of $F_j$ over all sites and the $y,z$ of the other columns over unordered pairs. Thus, for instance, the $F_j$ entry on sites $u_i$ is
\[
 \sum_{h=1}^5 (u_h)_1^{4-j}
          \sum_{|I|=j}\prod_{i\in I}[u_i u_h]\prod_{i\notin I}(u_i)_1 .
\]
For $j\ne2$ take the determinant on rows $A,B$ of $F_j,G_j$. For $j=2$ include row $C$ and column $L_0$ last. The five determinants in order are
\[
                60456960,\quad -84464640,\quad -512234496,
                     \quad 2293632,\quad 180288 .
\]
On row $A$ the last two columns $L_1,L_2$ give $-816,162$. All are nonzero. The tested columns in each type are independent, proving the claim. The accompanying integer computation expands precisely these sums.

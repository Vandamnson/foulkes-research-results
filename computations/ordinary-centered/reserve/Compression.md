# Replacing long degree profiles by short ones

Local proof draft, 14 December 2026. Characteristic zero. Independent review pending. Use [Reserve.md](Reserve.md) for notation and the two bounds (4) and (9).

Let $r=\ell(\rho)$, $s=\ell(\delta)$ and assume $c>0$. Fix an integer $L$ satisfying (3) and (5) with $p>d$, where $p$ is the block size there. In particular $L\le b/2$ and $b\ge2d$, hence $a\ge b/2$. Define
\[
      T_0=\max(2,\lceil 4c/L\rceil),\qquad
      B=\sum_{j=2}^{T_0}\binom{r+j-1}j\binom{s+j-1}j .             \tag{10}
\]

**Theorem B.** For sufficiently large $b$ the ordinary comparison holds if
\[
                        L\ge b^{9/10},\qquad B\le b^{1/10}.        \tag{11}
\]
The number $L$ restricts the profiles used in the target only. In particular the amount $c$ need not be bounded by a constant times $a$.

Two consequences, with no numerical onset, are as follows.

* For every $\epsilon>0$ there is $\gamma_\epsilon>0$ such that $d\le(1/2-\epsilon)b$, $\lambda_a\ge\epsilon b$ and $r,s\le\gamma_\epsilon\log b$ suffice. This includes gaps between one and a fixed fraction of $b$. Indeed take $L=\lfloor\epsilon b/4\rfloor$ for $0<\epsilon<1/2$. Then (3) holds, since $E_d(L)\le\max(d,L)+1$ and $w\le(1-\epsilon)b$. If necessary take the next even block size strictly above $d$ in (5). There is linear room for this. As $c\le rb$ we have $T_0=O_\epsilon(r+1)$, and the bound $\binom{n}k\le2^n$ gives $B\le\exp(O_\epsilon(r+s+1))$. Decrease $\gamma_\epsilon$ to obtain (11).
* For fixed $r,s\ge1$ there exists $\eta>0$ such that $d\le b^{1-\eta}/4$ and $\lambda_a\ge b^{1-\eta}$ suffice. Take $L=\lfloor b^{1-\eta}/4\rfloor$. Now $T_0=O_{r,s}(b^\eta)$ and $B=O_{r,s}(b^{\eta(r+s-1)})$. Taking $\eta<\min(1/10,1/(10(r+s-1)))$ works.

## 1. The short profiles

For odd $b$ the source vanishes in (11). In the exterior algebra on the one-site space $M_0$ of Section 3 of Slices, a nonzero monomial uses $a$ distinct generators. At most $c/(T_0+1)\le L/4$ sites have degree above $T_0$ in either alphabet. The number of available generators at lower degrees is $1+rs+B=o(b)$ since $rs\le2\sqrt B$. This cannot supply $a\ge b/2$ distinct generators.

Let $b$ be even. The ordinary copies in (9), those from the 1 in the parentheses, pay for all profiles of length at most $L$ in (4). Only the copies supplied by the consecutive pairs will be used below. The fact that these are independent of the first copies is important, since otherwise the same target label may be counted a second time.

For an omitted profile of length greater than $L$, call its factors of degrees above $T_0$ the retained part, with profile $\pi$. Let $E$ be the aggregate degree of the discarded factors in each alphabet. Then
\[
        \ell(\pi)\le L/4,\qquad 3L/2\le E\le c.                  \tag{12}
\]
Here $\ell(\pi)$ counts all factors with repetition. For fixed $\pi$, $E$ is fixed, and the discarded representations over all possible profiles are contained in the symmetric algebra on the $B$-dimensional space in (10). Only bidegree $(E,E)$ is needed. Its dimension is at most $(c+1)^B$ by the monomial basis.

Write $V_\pi$ for the representation of the retained factors, with multiplicities $m_\pi(\alpha,\beta)$ in the product group on $X,Y$. Set
\[
       K_\pi=\sum_{\substack{\alpha\subseteq\rho\\\beta\subseteq\delta}}
                                      m_\pi(\alpha,\beta).
\]
The total omitted contribution for this $\pi$ is at most
\[
                              (c+1)^B K_\pi .                     \tag{13}
\]
Indeed containment is necessary by Littlewood–Richardson. For each irreducible from the retained part, projection of a highest vector in its tensor product with another representation onto the first factor's highest line is injective on highest vectors. If a nonzero highest vector had no such component, take a maximal first-factor weight in its support. A simple raising in the first factor could not be cancelled by a second-factor raising from a higher first weight. Thus the component would already be highest in the first factor, a contradiction. This proves (13) for the product group as well.

## 2. Many distinct replacements

Put $J=2\lceil100 B\rceil+3$, an odd integer. We have
\[
       c\le rb\le 2b^{1.05},\qquad
       J=O(b^{1/10}),\qquad J\ge 2\max(r,s).
\]
The first inequality uses the degree-two term of $B$. We will use $J$ distinct integers of total sum $E$, in the interval $[v/2,2v]$ with $v=\lfloor E/J\rfloor$, avoiding every degree in $\pi$, and containing two consecutive integers. These are degrees greater than one for large $b$. The resulting profile has length at most $L$ by (12).

Here is an explicit count. The set of forbidden degrees in that interval has size at most $2c/v$. Write $h=E-Jv$, $0\le h<J$. Select a triple
\[
            v+x,\quad v+x+1,\quad v-2x-1+h,
                \qquad v/10\le x\le v/8 .
\]
For large $b$ these are distinct and in the interval. Each forbidden value rules out at most three choices. Since $c/v=o(v)$ and $J=o(v)$ uniformly by (11) and (12), choose one legal triple. Supply the remaining $J-3$ terms by distinct pairs $v-y,v+y$, $1\le y\le v/20$, excluding collisions with the triple or forbidden degrees. At least $v/40$ choices of $y$ are available for large $b$. Different subsets of choices give distinct multisets. Thus there are at least
\[
                \left(\frac{E}{100 J^2}\right)^{J/3}             \tag{14}
\]
different replacements, since $\binom{n}k\ge(n/k)^k$, $(J-3)/2\ge J/3$ and $v\ge E/(2J)$. We may choose the triple deterministically for each retained part.

Each replacement has a consecutive pair of singleton degrees, where singleton here means multiplicity one. In the representation of the new profile the $J$ factors give independent one-row factors in each alphabet. Every term counted by $K_\pi$ contributes at least once to the desired label. To see this, $s_{\rho/\alpha}$ has a constituent on $r$ letters by filling its rows with their indices. Each such label dominates the sorted list of $J$ degrees, because every degree is at most $2v\le E/r$, and the sum of the first $i\le r$ parts of the label is at least $iE/r$. Thus by Kostka dominance the one-row product contains that label, and Littlewood–Richardson gives $\rho$. Use the same argument independently for $\delta/\beta$ on $s$ letters. The two choices are independent precisely because the added degrees are distinct from one another and from the retained degrees. In particular the extra copy in (9) has multiplicity at least $K_\pi$.

## 3. Controlling collisions

A resulting profile can have several origins. Uniformly in all origins every new degree is at least $L/(4J)$ by (12), so there are at most $4cJ/L$ factors of the resulting profile that could be new. Deleting $J$ factors determines $\pi$ and then $E$ and the replacement multiset. Thus the number of origins is at most
\[
                              (4e c/L)^J                          \tag{15}
\]
whenever any origin exists. Give each origin that reciprocal fraction of the one extra copy supplied by (9). This is a numerical comparison of multiplicities, so fractional bookkeeping is harmless.

For sufficiently large $b$, $E/(100 J^2)\ge b^{0.69}$ and $4e c/L\le b^{0.16}$. Consequently (14) divided by (15) is at least $b^{0.07J}$, larger than $(c+1)^B$ by the choice of $J$. Every $\pi$ now receives enough to pay for (13). Together with Section 1 this proves Theorem B.


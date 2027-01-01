# A logarithmic obstruction for the scalar count at support one

Let $K$ grow, set $N=K+E$, $q=K$, and take $\nu=(q)$. Thus $a=N+1$ and $B=a+1+K$. Assume $E\ge2$. The following uses the notation $R,L,C_e,A_e$ of [the scalar comparison](../missing-site/Scalar.md), writing $R,L$ for its $\mathcal R,\mathcal L$, with $R$ the centered degrees $0,\ldots,K-1$, $L$ the sum of power ideals at thresholds $K+E+2-t$ in degrees $0\le t\le K$, and $C_1$ the corresponding sum at thresholds $K+2-t$ on $N+1$ sites. The lowest thresholds in $C_1$ may be replaced by the full centered degree spaces, as in the proof starting the filtration at four or higher. Assume all thresholds actually used as ideals are at least three.

**Proposition.** For any fixed $0<c<\sqrt6/(2\pi)$ and $E=\lceil c\sqrt K\log K\rceil$, infinitely many $K$ violate the individual support inequality
$$
 \langle C_1,A_1(N+1)\rangle_{N+1}+\langle L,A_1(N)\rangle_N
              \le\langle R,A_1(N)\rangle_N .
$$
In particular an argument using this inequality at every support cannot reach a fixed $E\ge C\sqrt K$ cutoff. Here $q$ is large, unlike the [failure of the unrestricted increment](Proof.md) at each fixed transverse partition. This is a failure of the specified support estimate, without any implication that one cannot mix supports.

## 1. The scalar cost

Write $p(j)$ for the partition numbers, $p_{\le d}(j)$ for those with all parts at most $d$. For $m=N,N+1$, the support-one transverse module $A_1(m)$ is the permutation representation. Indeed it is spanned by $q$th powers of the centered coordinate forms on $m$ sites. Eliminating one coordinate by the sum relation leaves the other pure powers and the $q$th power of their sum. The mixed term in the latter proves independence since $m\ge3$, $q\ge2$.

Pairing a centered scalar module with $A_1(m)$ amounts to taking invariants of the subgroup fixing one label. In degree $t\le K$ the full centered scalar contribution is $p(t)$, since restricting the centered representation gives the permutation module on $m-1\ge K$ labels.

For the quotient by $d$th powers, with $d\ge3$, this contribution is
$$
        [z^t](1-z^d)\prod_{i=1}^{d-1}(1-z^i)^{-1}
                              \le p_{\le d-1}(t).
$$
Indeed before centering the fixed label gives the factor $(1-z^d)/(1-z)$, and the other labels have exponents at most $d-1$ with no effective length bound. The simultaneous sum is injective from degree $t-1$ by the elementary binary strings since $2t-1\le m(d-1)$. This gives the factor $1-z$ on imposing the sum relation. In the omitted thresholds with no quotient the upper bound still holds.

For any positive integer $F$ we have
$$
               \sum_{u=0}^K p_{\le u+F}(K-u)\le p(K+F).
$$
Conjugate the partition to one of length at most $u+F$, pad by zeros and add one to each part. The total becomes $K+F$ and the length recovers $u$. Applying this to the two complements from $C_1,L$ at $u=K-t$ gives
$$
\begin{aligned}
 \langle C_1,A_1(N+1)\rangle+\langle L,A_1(N)\rangle
       &\ge 2\sum_{t=0}^K p(t)-p(K+1)-p(K+E+1),\\
 \langle R,A_1(N)\rangle&=\sum_{t=0}^{K-1}p(t).
\end{aligned}
$$
Thus the proposed inequality would require
$$
                              \sum_{t=0}^K p(t)\le2p(K+E+1).
$$

## 2. Growth contradiction

Suppose this last inequality holds for every sufficiently large $K$ at $E=\lceil c\sqrt K\log K\rceil$. Given a large integer $x$ take $K=x+\lfloor\sqrt x\rfloor$, $x'=K+E+1$. Monotonicity implies
$$
             p(x')\ge\tfrac12\sqrt x\,p(x),\qquad
                \sqrt{x'}-\sqrt x\sim\tfrac c2\log x.
$$
Choose a real number $\eta$ strictly between $\pi\sqrt{2/3}$ and $1/c$. For all sufficiently large $x$ this forces
$$
              \log p(x')-\log p(x)\ge\eta(\sqrt{x'}-\sqrt x).
$$
Iterating contradicts the elementary bound $\log p(y)\le\pi\sqrt{2y/3}$. To see this bound, for $s>0$ estimate
$$
 \log p(y)\le sy+\sum_{j\ge1}\frac1{j(e^{js}-1)}
                \le sy+\frac{\pi^2}{6s}
$$
and optimize in $s$. This proves the proposition. $\square$

# Extracting a low position on a large plateau

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Use $\Delta S=S-S^-$ and $\Delta T=T-T^-$ as in the [fixed-tail comparison](../fixed-tail-increase/Proof.md) (M), the kernel formula of [moving equal degrees](../degree-shift/Comparison.md) (DS), and the [small-area comparison](Gap.md). The results here await independent mathematical review and formal verification.

## 1. Statement

Let $b=a+g>a$, $M_1=\mu_1=a+s$, $d=|\mu|$, $h=\ell(\mu)$, and $\lambda=(ab-d,\mu)$. Take $\mu$ to have first part zero when empty. Use $N=ab-d-M_1$ and $A=\log(2a)$.

**Proposition.** Under
$$
 a\ge2^{160},\qquad 1\le g\le s\le a,\qquad
 d\ge 2^{-36}a^2,\qquad
             N\ge 2^{47}a^{3/2}A^{3/2},                             \tag{1}
$$
one has
$$
                            \Delta T\ge128\Delta S .                  \tag{2}
$$

Thus, combining this result with Gap §1, for $a\ge2^{160}$ and $\mu_1\le (1+2^{-26})a$ the ordinary difference is nondecreasing at **all** steps satisfying $N\ge2^{47}a^{3/2}A^{3/2}$, without restrictions on height, $g$ or $d$. We use the zero source increment when $b>\mu_1$. If the bound on $N$ already holds at $b=a+1$, ordinary positivity follows at all subsequent gaps by telescoping. With $d\ge 2^{-36}a^2$ the same conclusions hold up to $\mu_1=2a$.

The change from DS §4 is to extract a largest low degree in the source. We will have many low sites near a common value $w$, so this extracted degree lies in a short interval. We can now form two high degrees even when the cutoff exceeds $a/2$, including when $g=1$. The cost of recovering the extra degree will be logarithmic in $a$.

## 2. Spread and profile bounds

Suppose $h\le a-1$, since otherwise $\Delta S=0$. Set $r=b-1$, $G=(N+s)/r=a-d/r$. Then $G\ge2^{46}\sqrt a\,A^{3/2}$, $M_1/r\le2$ and $s+G\le2a$. Thus
$$
                  (G+1)^2\ge16(1+M_1/r)(s+G)\log b .
$$
If $W_r\ge1000r\log b$ in M §3, its proof gives $\Delta T\ge b^{100g}S/2\ge128\Delta S$ as required. That proof needs only these two inequalities on $W_r,G$.

Otherwise pad $\mu$ to $r$ parts and take the median $w=\mu_{\lceil r/2\rceil}$. Then
$$
 E=\sum_{i=1}^r|\mu_i-w|
       =\sum_{j=1}^{M_1}\min(\mu'_j,r-\mu'_j)
       \le (M_1/r)W_r\le 2^{11}a A .
$$
The equality counts boxes missing or in excess of the common width $w$. For any ordered degree list $\nu$ of total $d$, of length at most $r$, contributing to $\mu$, Pieri gives dominance by $\mu$. After zero padding, we have
$$
          \sum_i(\nu_i-w)_+\le E,\qquad
                     \sum_i(w-\nu_i)_+\le E .                       \tag{3}
$$
Indeed the positive excess is the maximum of decreasing prefix sums minus the prefix length times $w$. The deficit satisfies the same comparison by equality of total degrees. The positive excess bound also holds for any list of specified one-row factors with additional polynomial spectators, by the same prefix argument.

Use
$$
 D_0=a-w,\quad J=2^{49} A,\quad C=2^{14} A,\quad
 P=2^{14}a A/D_0,\qquad c=w+\lfloor C\rfloor .
$$
As $|rw-d|\le E$, we have $w\ge 2^{-37}a-2^{11}A\ge 2^{-38}a$ and $D_0\ge G-2^{11}A\ge 2^{45}\sqrt a\,A^{3/2}$. The cutoff on $a$ makes both estimates immediate and the ratios improve thereafter. Hence
$$
       g\le r-h\le E/w\le J,\qquad
       D_0\ge8192 P J C,\qquad c<a .                                 \tag{4}
$$
In particular $P,J,C\ge1$ and each is at most $D_0/8192$. In any contributing profile, at most $P$ positions have degree larger than $w+D_0/8$ by (3). There can be many more sites above $c$, which will stay in place well below the degrees used for the new pair.

## 3. The extracted degree

We have $d+M_1\le aw+2E+2a\le ac$ because $(g-1)w\le E$ and $\lfloor C\rfloor\ge C/2$. Use DS (6) at $i=b$:
$$
 \begin{aligned}
 \Delta S&\le\sum_{q,\alpha}[V_i W_\alpha L_{q,c}]_\mu,
 &j=1+q+\ell(\alpha)\le a,\qquad &c<v\le i\ (v\in\alpha),\\
 \Delta T&=\sum_\beta [W_\beta L_{i-\ell(\beta),c}]_\mu,
 &\ell(\beta)\le i,\qquad &c<v\le a\ (v\in\beta).
 \end{aligned}                                                       \tag{5}
$$
Here $V_i=\operatorname{Sym}^i V$, $W_\alpha$ uses symmetric groups within degrees, and $L_{q,c}$ is the joint kernel on positive sites of degrees through $c$, dropping derivatives out of degree one. Use $\ell$ for the number of entries and brackets for Schur multiplicities.

On any contributing input $j\ge h\ge a-J$ by Pieri. There are at most $E/C\le a/8$ positions above $c$, counting the donor, since they have excess greater than $C$. Hence $q\ge a-J-a/8\ge a/2$.

Filter $L_{q,c}$ by the largest site degree $p$. On the associated grade at $p$, extract the component of degree $p$ in one prescribed site. This gives an injection
$$
                 \operatorname{gr}_p L_{q,c}
                              \hookrightarrow V_p L_{q-1,p}.
$$
Indeed symmetric tensors supported through degree $p$ with zero such component are supported through degree $p-1$. The derivative on the selected position cannot contribute at degree $p$, so the remaining component is in the stated kernel. This argument includes $p=1$ with its discarded derivative. If the input grade contributes to $\mu$, there is an ambient profile with all $q$ low degrees at most $p$. By (3),
$$
             q(w-p)_+\le E,\qquad w-C\le p\le w+C .                 \tag{6}
$$
This is the bound allowing inexpensive recovery.

## 4. Forming two new high degrees

Write $D_0=D$ locally. Choose an integer threshold $u\in[a-D/16,a]$ with no entry of $\alpha$ in $(u,u+g]$. By the count in §2 at most $gP$ integers are forbidden, leaving at least $D/17$ choices by (4). Lower all entries above $u$ by $g$, preserving their distinct levels and multiplicities. Denote the new list by $\alpha'$ and the total decrease by $\delta\le gP\le D/8192$.

Choose an integer $v$ and set
$$
             w+D/4\le v\le w+3D/8,\qquad
                      x=j+p-v,\qquad X=x+\delta .
$$
Then $c<v<x\le X<u$. Indeed (4), (6) give
$$
          a-J-C-3D/8\le x\le a+C-D/4 .
$$
Require $v,X\notin\alpha'$. Both exceed $w+D/8$ and the shifted positions end above $u$. Therefore at most $2P$ values are excluded, leaving at least $D/8-1-2P\ge D/9$ choices. Put $\beta=\alpha'\sqcup\{v,X\}$.

From the distinguished donor $V_i$ create $i-j$ linear brackets on $L_{q-1,p}$ as in DS §4. This leaves $V_j$ and $L_{q-1+i-j,p}$. The operation preserves the projected derivative equations, and is injective by the two-position strings after fixing the nonlinear factors, since the old linear count is at most $q-1<j$. Include the new kernel in $L_{q-1+i-j,c}$.

Transfer $v-p$ letters from $V_j$ to the extracted $V_p$, obtaining $V_x V_v$. This is injective since $v\le j$. Transfer $g$ further letters from each old degree above $u$ into $V_x$ as in DS §4. Every donor ends above $u$ while the receiver ends at $X<u$. Thus each transfer is injective by the strings. The transfers into the same receiver commute and preserve the symmetry of every old group. The two new positions are distinct and have no old copies. Since $q-1+i-j=i-\ell(\beta)$, the indicated target of (5) is obtained.

## 5. Reversal

At a contributing $\beta$, record $u$ in at most $D/15$ ways and $X$ in at most $P$ ways. Every position above $u$ is an old shifted one, so these determine $\delta$ and $x$. Record $j$ in at most $2J$ ways and $p$ in at most $3C$ ways. Then $v=j+p-x$ is known. Removing $v,X$ and raising the positions above $u$ by $g$ recovers $\alpha$, then $q=j-1-\ell(\alpha)$. This recovers the input and assignment, including the extracted grade, with no multiplicity factor.

Each input grade has at least $(D/17)(D/9)$ assignments. Summing the individual multiplicity inequalities and dividing by this lower bound gives
$$
       \Delta S\le
       \frac{(D/15)P(2J)(3C)}{(D/17)(D/9)}\,\Delta T
            \le \frac{61.2}{8192}\Delta T
            \le \frac1{128}\Delta T .
$$
Only the counts are used between assignments, so no disjointness assumption is needed. This proves (2). $\square$

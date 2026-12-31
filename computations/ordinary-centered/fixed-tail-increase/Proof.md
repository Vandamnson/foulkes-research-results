# Fixed-tail monotonicity near the second-row threshold

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. The arguments use several earlier research drafts. Independent mathematical review and formal verification are pending.

## 1. What is being compared

Fix an integer $a\ge2$ and a tail $\mu$ of size $d$, height $h$ and first part $q$, with $q=0$ for the empty tail. At order $b\ge a$ the label is $\lambda=(ab-d,\mu)$. Call this order legal if $ab-d\ge q$. Write
$$
 \begin{gathered}
 f(v,w)=[s_{(vw-d,\mu)}]h_v[h_w],\qquad
 S=f(a,b),\qquad T=f(b,a),\qquad D_b=T-S,\\
     S^-=f(a,b-1),\qquad T^-=f(b-1,a),\qquad
     \Delta S=S-S^-,\qquad \Delta T=T-T^- ,
 \end{gathered}
$$
assigning zero to an illegal label. For $b>a$ set
$$
        g=b-a,\qquad s=q-a,\qquad N=ab-d-q=\lambda_1-\lambda_2 .
$$
In particular $N\ge a$ means the preceding order is legal. We ask if increasing the order by one and adding $a$ boxes to the first row can decrease the ordinary Foulkes difference.

**Theorem 1 (proposed).** Suppose $a\ge2^{40000}$, $b>a$, $N\ge a$. If $b\le q$ assume $sg\le a^{1/25}$. Then
$$
                \boxed{\quad D_b\ge D_{b-1},
                       \qquad \Delta T\ge\Delta S .\quad}            \tag{1}
$$
These are two equivalent ways to state the conclusion. There is no condition on height, parity or the size of the first row beyond legality of both orders.

Consequently, for $a\ge2^{40000}$, if
$$
                           q\le a+a^{1/50},                         \tag{2}
$$
then $D_b$ is nondecreasing throughout the legal orders $b\ge a$. Indeed at a step with $b\le q$ one has $sg\le s^2\le a^{1/25}$. More generally monotonicity holds up to and including any chosen final order $b$ if $s>0$ and $s\min(g,s)\le a^{1/25}$.

**Theorem 2 (proposed).** The comparison (1) holds also under
$$
       a\ge 2^{48},\qquad 1\le g\le s\le a,\qquad
                      N\ge2^{25} a s\log(2a).                      \tag{3}
$$
All logarithms are natural. This estimate for a long first row uses no small-power condition on $sg$.

**A quantitative comparison.** Put $X=\min(N,a^2/N)$, $Y=\min(N,a)$ for positive $N$. When $a\le N$, $X\ge2^{50000}$ and $1\le g\le s$ with $sg\le X^{1/25}$, the [complementary argument](Near.md) gives, for $h\le a-1$,
$$
 \Delta S \le
 \left((1+X^{-.33})\frac{g!}{m_g}\left(\frac N{a^2}\right)^g+
              10Y\,Y^{-30 X^{.04}}\right)\Delta T,\qquad
      m_g=\sum_{r=0}^g(-1)^r\binom gr\frac{g!}{(g+r)!}\ge1/3.        \tag{4}
$$
In particular $\Delta T\ge X^{.7}\Delta S$. At gap one the leading coefficient is $2N/a^2$. The proof weights assignments by an elementary symmetric function of the degree excesses. The proof of (1) below does not require (4).

**Other finite criteria.** [The small-area argument](Small.md) and [its all-height extension](Angles.md) give further conditions for (1). For example take $a\ge2^{40}$, $1\le g\le s\le2^{-26}a$, $d\le2^{-36}a^2$, $gd\le a^2/10000$. Every preceding gap through the diagonal satisfies the corresponding inequality, so the ordinary comparison follows. The all-height extension uses a projection onto the largest second part in a putative relation among transfer images. Its overlap estimate applies to the actual translation kernel.

### Relation to other results

Mingchang Liu's [*A reduction of the uniform asymptotic Foulkes conjecture to five comparisons*, Theorem C](https://hexagonmath.org/pdf/2612.06971v1#page=2) studies the same monotonicity question. Its unconditional assertion concerns bounded $b-a$ and tails of size $o(a^2)$ with $q\ge c a^2/(\log a)^2$ and $d-q$ between a positive multiple of $a$ and $o(a^2/(\log a)^2)$. Theorem 1 here works close to $q=a$, allows growing gaps, and includes tails of quadratic size. We use neither the conditional conclusion of that paper nor its asymptotic estimates in the proofs. See [the earlier comparison](../growing-excess/Proof.md), §7, for overlap of **positivity** results with available asymptotic criteria. We make no priority claim.

## 2. Proof of Theorem 1 and the first legal order

Both increments are nonnegative. A fixed-tail cap increase enlarges a centered polynomial space, and adding a site is injective by multiplying by a constant bracket, as in [transfers to linear sites](../singleton-angles/Proof.md), §1. If $h\ge a$ the source is zero by Pieri. If $b>q$, the cap $b-1$ already imposes no restriction on the source by horizontal Pieri. Thus only $h<a$ and $1\le g\le s$ require work.

At $a\le N\le a^{1.041}$, [the growing-excess bound](../growing-excess/Proof.md), (2), gives
$$
                            \Delta T\ge a^{a^{1/25}} S .
$$
For $N\ge a^{1.041}$ use Theorem 2 below. Indeed $s\le a^{.04}$ and $2^{25}\log(2a)\le a^{.001}$ at $a=2^{40000}$ since $40001\log 2<2^{15}$. The ratio $a^{.001}/\log(2a)$ increases thereafter. This proves (1) subject to (3).

### What remains at a fixed tail

For $a\ge2^{40000}$ under (2), set
$$
                b_0=\max\{a,\lceil(d+q)/a\rceil\},
           \qquad N_0=ab_0-d-q .
$$
If $b_0=a$, then $D_{b_0}=0$ and (1) proves the ordinary comparison at every legal order. If $b_0>a$, it suffices to establish the comparison at **one** order $b_0$ for this tail. For $h<a$ we have $d\le(a-1)q$ and thus $a<b_0\le q$. The growing-excess bound already gives $D_{b_0}\ge0$ whenever
$$
         N_0\ge\max\left(2^{40000},\, (s(b_0-a))^{25}\right).
$$
Indeed $N_0<a$, so its parameter is $N_0$ and the preceding label is illegal. Smaller $N_0$, including $N_0=0$, can require a separate initial comparison. The same argument works through a prescribed final order under the more general product condition after (2). These reductions do not establish the unrestricted ordinary conjecture.

## 3. Long first row and large spread

For the rest of the proof of the long-row estimate assume $a\ge2^{48}$, $1\le g\le s\le a$, $N\ge2^{25}as\log(2a)$ and $h\le a-1$. Put $c_j=\mu'_j$ and $L=\lfloor a/32\rfloor$. Write $r=b-1$, $G=(N+s)/r$ and let $W_r$ be the sum of the $r$ largest values of $\min(c_j,r-c_j)$. Since $r<2a$, $G\ge2^{24}s\log(2a)$, whence
$$
   (G+1)^2\ge16(1+q/r)(s+G)\log b
$$
by $q/r\le2$ and $s\le G$. If $W_r\ge1000r\log b$, [the complementary degree estimate](../dual-count/Reduction.md) §1 (15) yields both $T>b^{100g}S$ and $T\ge R_r/(2b!)$ where $R_j=\dim\mathbf S_\mu\mathbb C^j$. Since $h\le a-1\le r-1$, $\mu$ itself interlaces the same shape padded to rank $r$. Thus [the random flags argument](../centered-flags/main.tex) §6 gives $W_{r-1}\ge W_r-2r\ge360(r-1)\log b$ and $T^-\le2R_{r-1}/(b-1)!$. Section 9 there gives
$$
    \log(R_r/R_{r-1})\ge\frac1{2r}\sum_i \min(\mu_i,r)\ge W_r/(2r)\ge500\log b .
$$
Hence $T^-\le4b^{-499}T$, giving $T-T^-\ge\tfrac12 b^{100g} S\ge S-S^-$.

## 4. Restriction to one fewer site

Let $D=\sum_{j>a} c_j$. Independently of any spread assumption, $h\ge D+s+g$ implies the comparison for legal consecutive orders.

Write $U_j$ for the type-$\mu$ highest space of symmetric translation-invariant polynomials on $j$ vector sites. Let $F_{j,t}$ impose degree at most $t$ at each site, so its dimension is $f(j,t)$ at a legal label, as in [the column covering proof](../all-height-excess/Cover.md). Appending one zero on centered configurations gives a surjection $U_b\to U_{b-1}$ by §1 there. Its restriction to $F_{b,a}$ is still onto. Indeed, otherwise the lifted nonzero functional kills every tuple using more than $b-1$ labels in the coordinate test and every tuple omitting every label at least $s$ times in the difference test. In §2 of that proof a maximal union has $u\le b-1$. Thus $f=u-h+1\le a+g-h\le a-D-s$ and the remaining slots number $q-f\ge D+2s$. The same determinant exchange and quotient by the outside labels work, with all $s$ shortest slots still present. For at least two outside labels use the spanning lemma of §3 there on the remaining slots and split their outside bases as in §4 there. For exactly one outside label fix the $s$ tallest remaining slots as inside differences, then use the same spanning lemma on the remaining slots, numbering at least $D+s$. In either case the difference test gives the contradiction.

In the symmetric algebra on one-site brackets, multiplication by $[1]^{g-1}$ embeds $U_a$ in $U_{b-1}$ and preserves the exact largest site degree. Indeed the translation derivatives kill $[1]$, and adding constant brackets takes distinct bracket monomials to distinct bracket monomials. It therefore induces
$$
          U_a/F_{a,a}\hookrightarrow U_{b-1}/F_{b-1,a}.
$$
Since $F_{a,a}\subseteq F_{a,b-1}$, it follows that
$$
 T-T^-\ge\dim U_{b-1}-\dim F_{b-1,a}
       \ge\dim U_a-\dim F_{a,b-1}\ge S-S^- .
$$

## 5. Long first row and small spread

Use $d\le 2a+1$ directly by [pairs and triples](../sparse-increments/Blocks.md) (2). Assume now $d>2a+1$, $W_r<1000r\log b$ and $h<D+s+g$. In particular, with $m=c_{a+1}\ge1$, we have $h<3sm$. For $j\le a+1$, $r-c_j\le (r/m)\min(c_j,r-c_j)$. The sum of the minima through $a+1$ is at most $(1+1/r)W_r$ since $r\ge a$. Thus
$$
   N\le\sum_{j=1}^{a+1}(r-c_j)
      =N+q+g-1+\sum_{j>a+1}c_j
      \le1000r(r+1)\log b/m.
$$
Consequently $h<12000a/2^{25}<L/4$. In particular, every column has height below $r/2$. Therefore $W_r\ge rd/q$ by averaging, so $d<1000q\log b$. Since $N\le 2a^2$, $s\le a/(2^{24}\log(2a))$ and $q\le1.5a$. Hence
$$
       d<1500a\log(2a)\le 2^{-31}a^2,\qquad
       gd<1500\cdot 2^{-24} a^2 < a^2/10000.
$$
Here $a/\log(2a)$ increases and the first bound holds at $2^{48}$.

Write $E=d-q$. If $E\ge\max(2^{31},1024s^2)$, the [small-area corollary](Small.md) in §1 there now gives the comparison. This already suffices for Theorem 1, since $s\le a^{.04}$ and $d>2a+1$ then imply $E\ge a+2-s\ge\max(2^{31},1024s^2)$.

For the full long-row statement it remains to treat smaller $E$. Still $E\ge a+2-s\ge a/2$, so we must have $E<1024s^2$, giving $s\ge2^{18}$. Take $c=\lceil640d/a\rceil$. Then
$$
 c\le 642+2^{20}s^2/a\le642+s/(16\log(2a))\le2s .
$$
Here $640(1+s/a)+1\le642$ uses $s\le a/(2^{24}\log(2a))$. Thus $B=s+\max(s,c)\le3s\le a/2^{24}$. Apply [the second small-area criterion](Small.md), §6. This proves the long-row comparison in every case. $\square$

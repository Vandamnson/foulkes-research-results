
# Removing the height dependence from the two-column bound

Research draft, 13 December 2026. Independent review pending. This is a continuation of [Two-columns.md](Two-columns.md), abbreviated TC. Use all of its notation. In particular $\nu=(2^n,1^{m-n})$ has $m$ rows and $n$ parts equal to two. Set
\[
                   l=\min(a,y+n),\qquad y=b-m-1.
\]

**Theorem.** There are absolute constants $\epsilon>0$, $a_0$ such that for $a_0\le a<b$ and $1\le n\le m\le a-2$ the ordinary Foulkes comparison at every $(A,B,\nu)\vdash ab$ holds whenever
\[
                         n\sqrt l\le\epsilon a.
\]
In particular $n\le\epsilon\sqrt a$ suffices at every height. When $y=O(n)$ the sufficient bound can reach a small constant times $a^{2/3}$. The boundary $m>a-2$ is automatic by the source length bound. No onset is computed.

## 1. Choice of orientation for the shifts

It suffices to work along sequences with $a\to\infty$, $n\sqrt l=o(a)$. Indeed a sequence of failures with constants shrinking to zero would meet these assumptions. By TC we can restrict to $n\to\infty$ and $d\ge2$, passing to subsequences. If $y$ is bounded below by a positive multiple of $a$, then $n=o(\sqrt a)$ and TC applies again. We may therefore suppose
\[
     y=o(a),\qquad l=y+n=o(a),\qquad b\sim m\sim a.
\]
Here $n=o(a)$ follows already from $n\sqrt l=o(a)$. Put $S_*=a\sqrt l$.

For each term $z^C R(z)$ in TC (2)–(3), let $w_R=R(1)>0$, counting each term separately. We have
\[
             C\ge-O(nl),\qquad \sum w_R C=0 .                    \tag{1}
\]
In (2) the shift is nonnegative. In (3) expand $pr-ab=-(k-1)a+O(n(y+n))$ using $b=a+d$. The other summand in $C$ is $(n-1)a+O(n(y+n))$, leaving $(n-k)a+O(nl)$. The equality in (1) follows by differentiating the full symmetric sum at $z=1$, since each rational $R$ is regular and invariant under inversion there. Consequently
\[
 \frac{\sum w_R |C|}{S_*\sum w_R}=O(n\sqrt l/a)=o(1).            \tag{2}
\]
Use the inverted expression $\sum z^{-C}R(z)$ for the full polynomial from now on. In this orientation the shifts are bounded **above** by $o(S_*)$ throughout, and have size $o(S_*)$ on a fraction $1-o(1)$ of the mass by (2). More precisely take a threshold $\eta S_*$ with $\eta\to0$ and the left side of (2) equal to $o(\eta)$.

## 2. Uniform Gaussian estimates

In each term every rectangle has one side $a+O(l)$ and the other $O(l)$. At least one shorter side is comparable to $l$ uniformly. For TC (2) their sum is
\[
                x+y+n-1-2h\ge\max(y,n-1)
\]
since $h\le\min(n-1,x)$ and $y\ge x$. For TC (3) the sum is
\[
                x+y+n+k-3-2h .
\]
Since $h\le k-2$ it is at least $y$. Also $h\le x+j\le y$ and $k\ge h+2$ make it at least $n-1$. There are at most five rectangles.

Thus the proof of TC (5)–(7) applies with $L_t=\min(l,1/t)$, $M_t=\min(a,1/t)$, $\sigma_0\asymp S_*$, for $t=o(1)$ with $t\sigma_t\gtrsim1$. In particular none of these bounds depends on the magnitude of a negative shift on the inverted side. The degree $D$ of the rational factor in the notation of TC satisfies $D=\deg V+O(a)$.

## 3. Near equal top rows

Suppose $s/S_*$ remains bounded. Use TC (9) with $t=1/S_*$. On the mass $|C|\le\eta S_*$, the entire argument of TC (10) holds unchanged with $-C$ in place of $C$. Each such term contributes at least $c w_R u/S_*^3$ eventually, where $u=(s+1)/2$ and $c>0$ is uniform along the sequence.

For every term, including the rest, the absolute contribution to the same averaged integral is at most $C_1 w_R u/S_*^3$. Indeed on the integration line the shift has modulus $\exp(-C/(2S_*))\le \exp(o(1))$ by (1). The unshifted $R$ at $\theta=0$ divided by $w_R$ is bounded by the expansion of TC (10) with shift zero. The Gaussian bound on the small arc, the polynomial bound on the hyperbolic factor and TC (7) control the integral as before. The exceptional mass is $o(\sum w_R)$ so the total is positive eventually.

## 4. Away from equal top rows

Suppose $s/S_*\to\infty$. We can use the inverted orientation without a preliminary test on the original groups. In (4) of TC put
\[
                       K=(D-C-s)/2 .
\]
If $K<0$ the contribution is zero. If $K\to\infty$ for a sequence of terms, then $\mu_0-K=(s+C+\deg V-D)/2$ is positive and much larger than $S_*$ by (1). The full saddle calculation of TC Section 2.2 applies and the contribution is strictly positive eventually. In particular $\mu_t=K$ still implies $t=o(1)$ even if $K$ tends to infinity slowly.

It remains to handle bounded $K\ge0$. Work through degree $K$ in $q$. Write $j_i$ for the short rectangle sides, so every Gaussian can be replaced by $1/(q)_{j_i}$, since the other side tends to infinity. In TC (2), $[m-n+1]_q/[a]_q$ can be replaced by one. The first difference thus comes from
\[
                     (1-q^d)\prod_i(q)_{j_i}^{-1}.
\]
A side tending to infinity supplies the factor of size $d$ if $d\le K$. Otherwise the numerator can be ignored. In TC (3), $m-n+1\to\infty$, and the corresponding expression is
\[
                 \frac{(1-q)(1-q^{r-p})}{(1-q^k)(1-q^{k-1})}
                                      \prod_i(q)_{j_i}^{-1}.
\]
There are at least two nonempty short sides. In fact $v=y+k-j-1-h\ge y-j+1>0$ and either $h>0$ or $u=x+j-h>0$ in that formula. If $r-p=1$, two parts of size one therefore cancel the numerator. If $2\le r-p\le K$, a side tending to infinity supplies both required part sizes. If $r-p>K$ only the size one is needed. In every case all coefficients through $K$ are nonnegative.

These alternatives are uniform in the sense needed for summation. If a negative contribution survived along a subsequence, select one such term at each index, then pass to a further subsequence with bounded $K$ or $K\to\infty$. Both have just been excluded. This proves the theorem.

The use of (2) relies on a one-sided estimate of size $o(S_*)$ for every inverted shift. When $n$ and $y$ are both proportional to $a$, the bound $O(nl)$ no longer has this property. The argument leaves that range open.


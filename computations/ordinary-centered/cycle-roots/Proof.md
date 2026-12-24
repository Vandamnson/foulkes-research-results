# A power of the degree for both long rows and long columns

Research draft of 24 December 2026, in characteristic zero. This is a proposed proof using earlier project results. It awaits independent review, including review of those inputs.

## 1. Statement

For a partition $\lambda\vdash ab$ pad both it and its transpose $\lambda'$ by zeros, and put
$$
             S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem 1.** Fix $0<\epsilon<1$. For all sufficiently large $a$ and all $b\ge a$, put $k=\lfloor a^{\epsilon/10^{31}}\rfloor$. Then
$$
       \boxed{\quad\max(\lambda_{k+1},\lambda'_{k+1})\le a^{1-\epsilon}
                                 \quad\Longrightarrow\quad S\le T .\quad}    \tag{1}
$$
The bound allows both $k$ unrestricted rows and $k$ unrestricted columns. The remaining diagram has no additional restriction on its area.

**Theorem 2.** With $k=\lfloor a^{\epsilon/10^{60}}\rfloor$, the conclusion also holds if some integer $0\le r\le(1-\epsilon)a$ satisfies
$$
        \lambda_{k+1}\le r+a^{1-\epsilon},\qquad
        \lambda'_{r+k+1}\le a^{1-\epsilon},\qquad
        a-\lambda'_r\le a^{1-\epsilon}\quad\text{when }r>0.                  \tag{2}
$$
Only the last inequality is conditional on $r>0$.

Here and throughout, sufficiently large may depend on $\epsilon$. These powers are chosen for explicit inequalities in the proof. There is no estimate of the onset. Compare [the previous simultaneous bound](../middle-columns/Proof.md#1-the-assertion) of $\lfloor(\log\log a)/240\rfloor$ in place of either $k$. The [previous result counting distinct lengths](../middle-columns/Proof.md#12-a-consequence-for-the-number-of-distinct-parts) has different hypotheses. In (1) and (2) repeated long parts count with their multiplicities.

### 1.1. A family with no large gap in lengths

Take $\epsilon=1/4,\ b=a+\lfloor\sqrt a\rfloor,\ s=\lceil\sqrt{2a}\rceil$. Below row two use the self-conjugate diagram obtained from an $s$ by $s$ square by extending its first rows and first columns to lengths
$$
              v_j=\lfloor(a-2)2^{-j}\rfloor,\qquad
                  0\le j\le J=\lceil .06\log_2 a\rceil
$$
in order starting at the first. These lengths exceed $s$ eventually. Take row two of length $\lfloor a^2/\log a\rfloor$ and fill row one to total degree. The area below row two is $O(a)$ by the geometric sum. The height is $a$, the last part is one, and both $\lambda_{k+1}$ and $\lambda'_{k+1}$ are at most $s+2$ eventually since $k\gg\log a$. Thus (1) applies. The exponent in (1) is very small, so even this last domination is only an asymptotic statement.

The earlier simultaneous side condition at its smaller rank fails for every fixed positive side exponent, since the length at that index is still $a^{1-o(1)}$. Allowing its initial rectangle does not repair this because only the first column has height $a-o(a)$. Also every [allowed gap interval](../middle-columns/Proof.md#11-a-criterion-using-only-the-sizes-present) contains some $v_j$ eventually. Its lower endpoint is at least $a^{.95}$, its upper endpoint is $o(a)$ uniformly by the lower bound on $a^\sigma$ in that criterion, and their ratio tends uniformly to infinity. Successive displayed lengths have ratio at most three. The number of distinct parts has order $\log a$. Finally the [earlier small Durfee square and interval tests](../unrestricted-interval/Proof.md#1-statement) do not cover this family. The square side is at least $s$. For any interval of width $o(s)$ below $o(s)$ initial rows, if its lower endpoint is at most $s/2$, the rows through the square contribute $\gtrsim a$ excess boxes. Otherwise the bottom rows of length one contribute $\gtrsim a$ missing boxes. This comparison concerns those particular sufficient conditions.

## 2. Reduction to one change of degrees

Suppose there are failures with $a\to\infty$. Take $b>a$ and $\ell(\lambda)\le a$ by diagonal equality and Pieri. Use $\Lambda=\log a$, $B=\lambda_2$, $q=\lambda_3$, $R=a^2/B$, $M=1+\log R$, $g=b-a$. We use [the size reduction and choice of a decreasing step](../middle-columns/Proof.md#2-sizes-and-a-step), checking where the larger $k$ enters.

The relative gap and second-row bounds there give $g=o(a)$ and $B=o(a^2)$. The absolute row bound gives $q=O(a^{3/2})$. With $r=0$ in (1), in either case the area after row two is at most $kq+a(r+a^{1-\epsilon})$, giving $\lambda_1\ge(\epsilon/2)a^2$ for large $a$. The first-row estimate, redistribution, third-row estimate and variation bound used there now depend only on this first-row condition and failure. They give, with $r_*$ a median of the lengths from row three through row $b$,
$$
 \begin{gathered}
      \lambda_1\sim a^2,\qquad R\to\infty,\quad R\lesssim\Lambda^2,\qquad
                 a/M\lesssim q\lesssim a R^2,\\
    r\le r_*\le r+k,\qquad r_*\le a^{.81},\qquad
        g r_*\le\sum_{i=3}^b|\lambda_i-r_*|\lesssim aR^3 .                    \tag{3}
 \end{gathered}
$$
The bounds relative to $r$ use just the column hypotheses and $b\sim a$. The notation $\lesssim$ allows a constant independent of $a$.

Split the inner decrease $g$ as evenly as possible among $\lceil g/R^2\rceil$ positive steps, raising the outer degree by one at each step and adjusting only the first row for the total degree. Finish with pure outer increases, which cannot decrease the multiplicity by multiplication with a highest vector. Each first row is asymptotic to $a^2$. There has to be a strictly decreasing step
$$
         (n-1,f+e)\ \longrightarrow\ (n,f),\qquad
          n>a,\quad f\ge a,\quad f\sim a,\quad n-a=o(a/R),\quad
                       1\le e\lesssim R^2 .                                  \tag{4}
$$
All row lengths from the second onward stay unchanged. Relevant column heights below are unchanged too.

## 3. A single cutoff at that step

Choose
$$
 \sigma=\epsilon/10^5\ \text{in (1)},\qquad
 \sigma=\begin{cases}
   \epsilon/10^{32}&n-a\le a^{1-\epsilon/10^{32}}/2,\\
   \epsilon/10^5&\text{otherwise}
 \end{cases}
 \quad\text{in (2)}.
$$
Write
$$
 \eta=\sigma/10^{22},\quad\theta=\sigma/10^{25},\quad
         N=a^\theta,\quad \tau=a^{-\eta},\quad U_*=a^{1-\sigma}.
$$
We choose $H\in[U_*,2U_*]$ at distance at least $30\tau U_*$ from every $\lambda_i$ for $i\ge3$ and every $\min(\lambda'_j,n-\lambda'_j)$.

Indeed rows from $k+1$ on are at most $r+a^{1-\epsilon}=o(U_*)$. Columns beyond $r+k$ have height $o(U_*)$. In (2) with the smaller $\sigma$, the first $r$ columns have missing count through $n$ at most $U_*/2+a^{1-\epsilon}$. With the larger $\sigma$ in (2), (3) gives $r\lesssim a^{\epsilon/10^{32}}R^3=o(N)$, so we can include them all in the excluded points. In each case $k=o(N)$. The excluded neighborhoods have total length $o(U_*)$ since $\tau N=o(1)$.

Retain the first $t$ rows of lengths above $H$, absorb the first $c$ columns with $n-\lambda'_j<H$, and retain the following $m$ columns with $\lambda'_j>H$. Row three exceeds $H$ by (3). By the choice just made $3\le t\le N$ and $0\le m\le N$. We have $c\le r_*\le c+m$ since columns through $r_*$ have height at least $(b-2)/2$ and later columns have height at most $2+(b-2)/2$. All $t$ rows extend through column $c+m$. Put
$$
 h_j=\lambda'_{c+j}-t,\quad
 \gamma=((\lambda_i-c-m)_+)_{i=t+1}^n,\quad
 \xi=((c-\lambda_i)_+)_{i=n,\ldots,t+1},\qquad D_+=|\gamma|,\quad D_-=|\xi|.
$$
Drop zero parts. For $b(\nu)=\max(\nu_1,\ell(\nu))$ and $b(\varnothing)=0$, these data have
$$
 \begin{gathered}
     \lambda_t,\ h_j,\ n-h_j\ \ge (1+10\tau)H,\qquad
       b(\gamma),b(\xi)\le(1-10\tau)H,\qquad D_++D_-\lesssim aR^3 .           \tag{5}
 \end{gathered}
$$
Indeed $30\tau U_*\ge15\tau H$ absorbs the cost $t$ in a retained height. The widths use $\lambda_{t+1}$ and $c\le a^{.81}$, the lengths use the height of column $c+m+1$ and the missing count of column $c$ if present. The area bound follows from (3). At the old endpoint remove the first row of $\xi$ of length $c$ if $c>0$, since $n>a$.

As in [the two-diagram division](../middle-columns/Proof.md#31-large-and-small-diagrams), choose
$$
   d\in\{\sigma/10^6,\sigma/10^{12},\sigma/10^{18}\},\qquad
   \begin{cases}
   D_i\ge a^{1-d}&i\in\mathcal B,\\
   D_i\le a^{1-10^5d}&i\in\mathcal S .
   \end{cases}                                                               \tag{6}
$$
The three omitted open ranges are disjoint, and there are two signs. Keep the same large and small designations throughout, even during the row removal. Each large size stays at least $\tfrac12 a^{1-d}$. We have $d\ge10^4\eta$ and $\eta=1000\theta$. Constants and limits can be taken separately on each of the finitely many choices of $\sigma,d$.

## 4. The real minimum

We use [the real calculation for long rows and columns](../middle-columns/Radii.md), henceforth called the real calculation. Here are the notation and the checks on its use. Put
$$
 F=f-c,\quad M_i=\lambda_i-c,\quad M'_2=M_2,\quad
                  M'_i=M_i+t-i\quad (3\le i\le t).
$$
Use scalar letters $\mathcal T=(1,x=x_2,x_3,\ldots,x_t)$ with $x=e^{-s/a}$, $x_i=e^{-\beta_i}$ and $\alpha=s/a=\beta_2$. Use count $z=e^w$, column variables $y_j=e^{v_j}$ and marks $p_i$ in logarithmic coordinates for $i\in\mathcal B$, with $p_i=0$ otherwise. For $I\subseteq[m]$ let $z_I=z\prod_{j\in I}y_j$ and $\epsilon_I=(-1)^{c+|I|}$. For $u=(u_2,\ldots,u_t)\ge0$ integral use $x^u=\prod x_i^{u_i}$ and $H_l=\sum_{|u|\le l}x^u$, zero at negative $l$. Put
$$
 \begin{aligned}
 P_F&=\prod_I\prod_{|u|\le F-|I|}(1-\epsilon_I z_I x^u)^{-\epsilon_I},\\
 A_F&=\sum_I z_I\sum_{i,j\ge0,\ i+j>0}H_{F-|I|+j-i}
                                          \frac{p_+^i p_-^j}{i!j!},\\
 \mathcal F&=x^{-M'}z^{-n}y^{-h}p^{-D_{\mathcal B}}P_F e^{A_F}.
 \end{aligned}                                                               \tag{7}
$$
Use $0^0=1$ and only large coordinates in the target monomial. The real domain has nonnegative scalar prices, with $z_I<1$ on symmetric subsets ($\epsilon_I=1$). Other subsets are called exterior.

The two inputs to coercivity in [the exterior estimate](../middle-columns/Proof.md#4-the-margin-at-every-exterior-choice) still hold. More explicitly, let
$$
    \mathcal C_t=\min_{\pi_i>0}
       \left(\sum_{i=2}^t\lambda_i\pi_i+\sum_u(1-\pi\cdot u)_+\right),
                  \quad E_*=a\Lambda^{-60},\quad D_{\rm L}=\sum_{i\in\mathcal B}D_i.
$$
For exterior $I$ put $j_0=c+|I|$ and $b_j=n-h_j$ on $I$, $h_j$ otherwise. Then
$$
 n-\sum b_j\le\mathcal C_t+D_{\rm L}-E_*,\qquad
 \sum M'_i\pi_i+\sum_{|u|\le F-|I|}(1-\pi\cdot u)_+
        \ge \min(\mathcal C_t,2a)-o(E_*)                                      \tag{8}
$$
for nonnegative prices. For the first inequality an initial segment minimizes $\sum b_j$. In that case
$\sum_{i=t+1}^n|\lambda_i-j_0|=D_++D_-+\sum b_j-t|I|$. The [odd-width obstruction to failure](../unrestricted-interval/Proof.md#3-a-test-using-every-positive-excess) applies since $j_0=o(a)$. As in the exterior estimate its combination with the identity costs at most $tj_0+\sum_{i\in\mathcal S}D_i=o(E_*)$, with the additional term $-(n-a)(j_0-1)\le0$. For the second inequality the supporting masses used there still fit the cap, since the square of every supported degree is $O(B+tq)=o(a^2)$. Reduce the mass to at most $2a$ and then by a relative $O((c+t)/H)$ to account for $M'$ using (5). This costs $o(E_*)$ since $c\le a^{.81}$.

Consequently $\mathcal F$ has the unique interior minimum $P_0$ of [Lemma 1 of the real calculation](../middle-columns/Radii.md#1-a-positive-product), with later prices increasing and column logs decreasing, weakly. Use
$$
 \begin{gathered}
  I_0=\{j:v_j>0\},\quad w_0=\log z_{I_0},\quad W=\max(0,w_0),\qquad X=1/\alpha,
  \qquad \rho=p_++p_-,\\
  L_\infty=\left(\sum_I z_I\right)(1-x)^{-1}
               \prod_{i=3}^t(1-x_i)^{-1}e^\rho,\qquad
  L_{\pm,F}=\sum_I z_I\sum_{i,j\ge0} H_{F-|I|+j-i\mp1}
                                           \frac{p_+^i p_-^j}{i!j!}.
 \end{gathered}
$$
Here $I_0,W,X,L_\infty$ refer to $P_0$ even as the variables move. At this point
$$
 \begin{gathered}
 a/R\lesssim(1+W)X\lesssim a/\sqrt R,\quad W<\Lambda^{65},\quad
       \beta_3\gtrsim R^{-3},\qquad \beta_3\le W+O(1+\log M),\\
       \beta_i,\ |v_j|\le W+2\sigma\Lambda,\qquad
 a e^W/(\Lambda^{70})\le L_{\pm,F}\sim L_\infty\lesssim a e^W,\qquad
       p_i=D_i/L_{i,F}\quad(i\in\mathcal B),\\
              N_T\gtrsim a/R,\qquad
                         \alpha N_T\gtrsim (1+W)R^{1/10}.                     \tag{9}
 \end{gathered}
$$
The count $N_T$ is the $w$ derivative of $\log(P_F e^{A_F})$ excluding the unmarked symmetric terms with all later scalar exponents zero.

In applying [Sections 2–3 of the real calculation](../middle-columns/Radii.md#2-the-positive-maximum-cannot-be-arbitrarily-large), use $\sigma$ in place of its $\eta$ in the individual price and bit bounds, by (5). In the argument excluding $W\ge\Lambda^{65}$ this still gives $\beta_i/W\le2$, and $t(c+t)=o(a\Lambda^{-61})$. The first-weight tail and perturbation arguments there use $B+tq+D_{\rm L}=O(a^2/R)$, $tR^3=o(a)$ and $a^{-d}(tR^3+m+\rho)=o(1)$, all valid here. The exact first mark equations follow by removing one mark inside the factorial sums.

In particular the [perturbation and diagonal bounds](../middle-columns/Radii.md#31-perturbations-and-diagonals) apply with $F$ and $F+e$. We will also use coordinates replacing $w$ by $w_0=w+\sum_{j\in I_0}v_j$, keeping $I_0$ fixed. For changes bounded by $10a^{-d}$ in each such coordinate the same argument works since the subset log cost is $O((1+m)a^{-d})$. More precisely at arbitrary phases with those real displacements, writing $\alpha'=\Re(s)/a$,
$$
 \begin{aligned}
  \left(\sum_I |z_I|\right)\prod_{i=3}^t(1-|x_i|e^{\alpha'})^{-1}
          \exp((|p_+|+|p_-|)e^{\alpha'})
   &\lesssim(1+W)R e^W,\\
  \mathcal E &= C e(1+W)R e^W\exp(-\alpha'(F-m)),\\
   \mathcal E\exp(\alpha' r_0)&=o(1)\qquad(0\le r_0\le F-N_T/3).                \tag{10}
 \end{aligned}
$$
In $\mathcal E$, $e$ is the integer of (4) and $C$ any fixed constant. The extra log of $P_{F+e}e^{A_{F+e}}$ relative to $P_F e^{A_F}$ has modulus at most $\mathcal E$ for sufficiently large $C$, by determining the scalar exponent on the new diagonals. This estimate concerns added factors only.

## 5. What changes in the complex calculation

There are two problems when (5) replaces the much wider separation in the previous proof.

* A crossing factor can be close to the side of a diagram of large area. [The permutation estimate](Characters.md) controls short cycles up to the actual side length and [the coefficient calculation](Marks.md) inserts the crossing factors before integrating out the factorials.
* Some later scalar or column directions have smaller curvature than the total error bound. [The angle and stationary point estimates](Angles.md) control the error separately in each such direction.

With those estimates [the alternating integral comparison](Sign.md) gives strict increase at (4). This contradicts its choice, proving both assertions. $\square$

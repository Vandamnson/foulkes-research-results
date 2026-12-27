# Repeated arguments in the determinant lift

Research draft of 27 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. The argument awaits independent review and formal verification.

## 1. A test at one common argument

Let $b=a+g$, $a\ge3$, $g\ge1$. Fix a partition $\lambda$ of $ab$ with exactly $a$ parts. Put
$$
   U=\sum_{i=2}^a(\lambda_i-1),\qquad
   c=\min(b-1,\lambda_2-1),\qquad
   P_k=\sum_{i=2}^{k+1}(\lambda_i-1).
$$
In the ordinary comparison we use symmetric polynomials of degree $b$ in $a$ arguments for the source. Work on highest vectors in $a$ letters. Divide each source vector by the determinant of the arguments to obtain an alternating polynomial $F$ of degree $b-1$ in each argument. Denote its type by $\mu=\lambda-(1^a)$.

Test the multilinear form associated to $F$ by
$$
            F\big(u^{b-1},\,u^g v_2^{a-1},\ldots,u^g v_a^{a-1}\big).   \tag{1}
$$
Products in the arguments are symmetric products. This is the test obtained by setting $g+1$ arguments equal in a determinant lift, as recalled in Section 2.

**Theorem 1.** If (1) loses a nonzero highest vector, then $c\ge a$. Put
$$
          r=c-a,\qquad M=\left\lfloor\frac{U}{a-1}\right\rfloor,
          \qquad A_k=\frac{3^k-1}{2},\qquad H_k=\frac{A_k-k}{2}.
$$
For every $1\le k\le a-1$ we must have
$$
   \boxed{\quad P_k\ge kc-r A_k-M H_k,\qquad
                U\ge kc-r A_k-M H_k+a-1-k .\quad}                    \tag{2}
$$
In particular any of $c<a$, a failure of (2), or
$$
       U<\frac{kc-r A_k+a-1-k}{1+H_k/(a-1)}                          \tag{3}
$$
for some $k$ when $c\ge a$, suffices for injectivity of (1) and hence for
$$
                        [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
Here $h_j$ is a complete symmetric function and the coefficients are stable Schur multiplicities. Section 4 gives a stronger finite test using the successive row sums.

**Corollary 2.** If $a/g\to\infty$, then for each fixed $\epsilon>0$ test (1) is injective for all sufficiently large $a$ whenever
$$
                    U\le(1-\epsilon)a\log_3(a/g).                   \tag{4}
$$
In particular at $g=1$ this gives a range growing as $a\log_3 a$ for a test at two equal arguments, in either parity.

This continues [the change of origin](../affine-boundary/Proof.md#7-a-collision-by-a-change-of-origin). The earlier $U<3a-4$ criterion at $g=1$ used a single missing degree. To iterate we need an interval of missing degrees. The argument below works on every multidegree of the same polynomial, keeping one low site available for each application.

**Scope.** The [matching construction](../alternating-recovery/Matchings.md#1-the-comparison) gives the ordinary inequality on a larger asymptotic area range when $a/g\to\infty$, of order $a^2/g$. It uses a second operator together with the determinant lift. The result here concerns the single evaluation (1). It gives no improvement of that asymptotic ordinary bound and makes no assertion of injectivity for the canonical Foulkes–Howe map. The unrestricted ordinary conjecture remains open in this work.

## 2. Why the test suffices

For clarity we give the reduction. In $a$ letters the full-height source highest vectors are divisible by the determinant, by the matrix Cauchy decomposition. Indeed every highest bideterminant of the stated weight uses a full column. Division changes the permutation symmetry to alternation and removes the determinant character. Conversely multiplying an alternating highest vector of the indicated degree and weight by the determinant gives a source vector.

Given $b$ covectors $w_i$, for each subset $I$ of size $a$ form $R=\prod_{j\notin I}w_j$ in the symmetric algebra. Sum
$$
                  \det(w_I)\ F\big((R\,w_i^{a-1})_{i\in I}\big)       \tag{5}
$$
over the subsets. Use the same ordering in both factors. Both change sign on transposing two selected arguments. The sum is symmetric, has degree $a$ at every slot, and restores the determinant character. Set $g+1$ of the arguments equal to $u$, leaving $a-1$ free. A surviving term must select exactly one of the equal arguments. All $g+1$ such terms agree, giving $g+1$ times (1) times the determinant of $u,v_2,\ldots,v_a$. Thus injectivity of (1) on the stated highest space gives the ordinary comparison.

Suppose a nonzero $F$ on that space is killed by (1). Choose a first letter and put all first coordinates equal to one. Write $z_1,\ldots,z_a$ for the remaining coordinates and $f$ for the resulting polynomial. It has total degree $U$ and is invariant under simultaneous translations of the $z_i$ by the first-letter raising equations. Hence
$$
                q(z_2,\ldots,z_a)=f(0,z_2,\ldots,z_a)
$$
is nonzero and determines $f$. The polynomial $q$ is alternating in the remaining sites, and it vanishes when any of them is zero. All its site degrees in every monomial are positive. Each site has degree at most $b-1$. A projection to any multidegree commutes with the group on the transverse letters, and a nonzero projection is highest of type $(\mu_2,\ldots,\mu_a)$ for that group. By Pieri, the sum of the $k$ largest site degrees is at most $P_k$. Indeed the first $k$ symmetric powers, taken in that order, produce a diagram with at most $k$ rows, and further strips only enlarge it. In particular every degree is at most $c$.

Now take $u$ equal to the first coordinate covector in (1). On the other slots this amounts to taking $g$ derivatives in the first coordinate of each, up to fixed nonzero factors. An individual monomial survives precisely when every site has at least $g$ first letters. Surviving monomials stay distinct by homogeneity. Thus every monomial of $q$ has some transverse degree at least $(b-1)-(g-1)=a$.

Finally, for any two sites among the $a-1$, call their variables $x,y$ and denote the others by $z$. Exchanging the origin with the site $y$ and translating gives
$$
                     q(x+y,y,z)=-q(x,-y,z-y),                        \tag{6}
$$
where $y$ is subtracted from every site in $z$. The crucial feature is that the left translates only $x$ and the right translates only the other sites.

## 3. A constraint on consecutive degrees

The next lemma only uses (6), positive site degrees and the cap $c$. Sort the site degrees in each nonzero multihomogeneous part as
$$
                       d_1\ge\cdots\ge d_{a-1}\ge 1.
$$
These numbers may vary between parts.

**Lemma 3.** Suppose $1\le k\le a-2$ and $d_k\ge T$ on every part, for a fixed integer $T\le c$. On each part separately,
$$
                    d_k+d_{k+1}+d_{a-1}\ge 3T-c .                   \tag{7}
$$

**Proof.** Choose a nonzero part, and label a site of degree $D=d_k$ by $x$ and a different site of degree $m=d_{a-1}$ by $y$. Break ties in the sorted list to do this. Write $B=d_{k+1}$, allowing $B=m$. The remaining sites have $k-1$ designated large degrees and all other degrees at most $B$. Suppose
$$
                    D+B+m+c<3T .                                   \tag{8}
$$
Put $R=c-T$, $L=D+m$ and $h=T-R-1$. The key inequalities are
$$
                L-h\le T-B,\qquad h\ge m,\qquad L-h<T .              \tag{9}
$$
The first follows by integrality in (8), the second follows from $D\ge T$, and the last uses $B\ge1$.

Project (6) to the given multidegree in the remaining sites $z$, leaving their full vector spaces as coefficients. The pair $x,y$ has total degree $L$. Denote by $p(x,y)$ the projection of the original $q$. Its component of $x$-degree $D$ is nonzero. Every component of $p$ of $x$-degree from $h$ through $T-1$ is zero. Otherwise the $y$-degree is at most $L-h<T$, and the fixed $z$ degrees have at most $k-1$ sites reaching $T$ since $B<T$ by (9). This contradicts $d_k\ge T$.

Look at the right side of (6) after projection, at these same $x$-degrees. No monomial can contribute. Before translating, the $x$-degree is still below $T$ and the $y$-degree is positive and at most $T-B<T$. At least one of the sites outside the $k-1$ designated large sites in $z$ must therefore have started with degree at least $T$. To reach its prescribed degree at most $B$, at least $T-B$ letters must move to $y$, which already had a letter. This violates (9). If there are no such additional sites, the count of large degrees already gives a contradiction.

It follows that $p(x+y,y)$ is zero in all $R+1$ successive $x$-degrees from $h$ through $T-1$. Terms of $p$ of $x$-degree below $h$ cannot reach these degrees. The only possible inputs have $x$-degree $t$ with $T\le t\le c$.

We give the linear algebra ruling out the specified component at $D$. Under the two-slot group the polynomial space of degree $L$ is a sum of strings
$$
                  \det^j\otimes\operatorname{Sym}^{L-2j}\mathbb C^2 .
$$
This is the two-variable decomposition for the action mixing the two sites, with arbitrary multiplicity spaces. The determinant is fixed by the shear. A string containing the term at $D$ has $j\le\min(D,m)=m$. On such a string the matrix of the relevant part of the shear is
$$
                  \left(\binom{t-j}{s-j}\right)_{
                     h\le s\le T-1,\quad T\le t\le\min(c,L-j)} .    \tag{10}
$$
All row indices are legal by $j\le m\le h$ and $L-j\ge D$. If there are $N$ columns then $N\le R+1$. In the first $N$ rows take $\binom{t-j}{h-j}$ out of each column. Row $h+l$ has entries
$$
                      \frac{(t-h)^{\underline l}}
                                 {(h-j+1)\cdots(h-j+l)} .
$$
These are polynomials of successive degrees with nonzero leading coefficients evaluated at distinct integers, hence the minor is invertible. Every string that could contain the term at $D$ has that term zero, a contradiction. This proves (7). $\square$

## 4. Iteration

The last site has degree at most $M$. Since $d_k\le c$, the lemma propagates a uniform lower bound by
$$
                  T_1=a,\qquad T_{k+1}=3T_k-2c-M .                 \tag{11}
$$
Once the right side is nonpositive the lower bound is automatic. Thus for every nonzero multidegree
$$
                d_k\ge c-3^{k-1}r-\frac{3^{k-1}-1}{2}M .
$$
Sum the first $k$ entries and apply the prefix bound in Section 2. Adding the minimum one for each remaining site gives the bound on $U$. This proves (2). Replacing $M$ by $U/(a-1)$ and rearranging gives the sufficient criterion (3).

For (4) put $L=\log_3(a/g)$ and $k=\lfloor L-2\log_3 L\rfloor$ for sufficiently large $L$. Then $k\sim L$, $3^k\le a/(gL^2)$, $r\le g-1$, and $c\ge a$ whenever there is a kernel. Thus $r A_k=O(a/L^2)$ and $H_k/(a-1)=O(1/L^2)$. The right side of (3) is at least $(1-o(1))aL$. This proves Corollary 2.

**A finite refinement.** Start with $t_1=a$. After computing bounds through $k\le a-2$, set
$$
  b_i=\max(1,t_i),\quad
  M_k=\left\lfloor\frac{U-\sum_{i=1}^k b_i}{a-1-k}\right\rfloor,\qquad
  t_{k+1}=\max(1,3t_k-2c-M_k).
$$
If $M_k<1$ the kernel is already excluded. Otherwise $d_{a-1}\le M_k$ since each remaining degree is at least $d_{a-1}$. This proves the next bound by (7). At any stage one may exclude a kernel if $P_k<\sum_{i=1}^k b_i$ or $U<\sum_{i=1}^k b_i+a-1-k$. One can use the coarser cap $c=b-1$ throughout the lemma and iteration, since only an upper bound on the degrees is needed. For that fixed cap the successive lower bounds are nonincreasing as functions of $U$, by induction. Once a bound reaches one, all later bounds are one. For example the finite refinement at $a=1000$ gives injectivity for $U\le6179$ at $g=1$ and $U\le5321$ at $g=5$ by [integer calculation](bounds.py).

One can also retain (7) itself. For instance at $g=1$ it gives $d_2+d_{a-1}\ge a$ and $d_1=a$, so $U\ge3a-4$ for $a\ge4$ by counting the other $a-4$ sites. For $a=3$ the two occurrences of the last site coincide, giving $U\ge5$ directly.

**A lower bound on all degrees.** If every site degree in every part is at least $m_0\ge1$, the right side in (7) can be increased by $m_0-1$. Indeed under the new contradiction hypothesis we have $L-h\le T-B+m_0-1<T$ and $h\ge m$ since $B\ge m_0$. On the right of (6), shifting $T-B$ or more letters to $y$ is impossible because it starts with at least $m_0$. Nothing else changes. In (2) one can therefore use $M-m_0+1$ in place of $M$ and $m_0(a-1-k)$ for the last contribution to $U$. Take $m_0=\max(1,\lambda_a-1)$ by applying the prefix bound to the largest $a-2$ site degrees and subtracting from $U$.

## 5. An example requiring more than three steps in (2)

Let $r_0=6t$ with $t\ge7$ odd, $a=\binom{r_0}{2}/3$ and $1\le g\le\lfloor a/80\rfloor$. Thus $a$ is odd. In transverse coordinates use the list of $a$ monomials
$$
                   1,y,y^2,\ldots,y^{r_0},z_1,\ldots,z_{a-1-r_0}.
$$
Homogenize them to degree $b-1$ with the first letter and take their exterior product. The terms are distinct and every elementary raising kills a factor or repeats one, in the indicated alphabet order. The wedge is a nonzero highest vector. Its weight $\mu$ has second part $3a+r_0$, followed by $a-1-r_0$ ones and then zeros, with
$$
              U=4a-1,\qquad \mu_1=a(b-1)-U .
$$
Multiplying by a determinant supplies a positive source at $\lambda=\mu+(1^a)$ in $a$ letters.

Here $c=b-1$, $M=4$, and $r=g-1$. The first three indices of (2) do not exclude a kernel, since $P_k\ge 3a$ there and $kc-r A_k\le ka$. At $k=4$ the required lower bound on $U$ is
$$
                       5a-77-36(g-1)>4a-1 .
$$
Thus the test works on the full highest space. At $g=1$ this includes the example $a=287$, $U=1147$. In that example there are $244$ letters below the second row of $\mu$. The proof does not require a small degree outside a binary alphabet.

The iteration uses only the interval of excluded degrees and the first-coordinate evaluation. Neither mechanism shows that (1) can detect all types. For example its degree in $u$ is $b-1+g(a-1)$, so Pieri forces it to vanish if $\mu_1$ is smaller than this.

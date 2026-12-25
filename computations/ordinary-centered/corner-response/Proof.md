# The ordinary Foulkes comparison for gaps above a fixed positive power

Research draft of 24 December 2026, developed with OpenAI Codex. Work in characteristic zero. This is a proposed argument, including its earlier project inputs. Independent mathematical review and formal verification are pending. There is no numerical estimate here for the onset.

## 1. Statements

Write $\lambda\vdash ab$ and pad by zeros. In the ring of symmetric functions set
$$
                 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem 1.** For each fixed $0<\epsilon<1$, for all sufficiently large $a$ and every $b\ge a$, the inequality $S\le T$ holds whenever at least one condition in (1) holds.
$$
 \begin{gathered}
                     b-a\ge a^\epsilon,\\
         \#\{1\le j\le a:\lambda_j\le(1-\epsilon)a\}\ge a^\epsilon,\\
                     \lambda_1\ge\epsilon a^2.
 \end{gathered}                                                               \tag{1}
$$
In particular
$$
         \boxed{\quad h_b[h_a]-h_a[h_b]\ \text{is Schur-positive if }
                    b\ge a+a^\epsilon,\quad a\ge a_0(\epsilon).\quad}
$$

**Corollary.** Along any sequence of failures with $a\to\infty$ we have
$$
     b-a=a^{o(1)},\quad \lambda_1=o(a^2),\qquad
       \#\{1\le j\le a:|\lambda_j-a|\ge\epsilon a\}\le a^{o(1)}
$$
for each fixed $\epsilon>0$. The upper bound permits a bounded or zero count.

The [preceding proof](../strip-moments/Proof.md#1-statements) used (1) with an additional bound $a^{1/10^{30}}$ on the number of distinct lengths. Here the three assertions have no such condition. The corollary still permits diagrams close to a square with a fixed positive degree gap, including gap one. The unrestricted conjecture remains open in this work. We make no claim about injectivity of the canonical Foulkes–Howe map.

**Reduction to the third assertion.** Suppose some assertion fails along a sequence with $a\to\infty$. By diagonal equality and Pieri we have $b>a$ and $\ell(\lambda)\le a$. By [the relative-gap bound](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [the second-row bound](../quadratic-second/Second.md#1-result-and-outline) we have $b\sim a$ and $\lambda_2=o(a^2)$. Under either of the first two hypotheses, at least $a^\epsilon$ rows through row $b$ have length at most $(1-\epsilon)a$. For a fixed $j\ge3$ with $1/(j-1)<\epsilon$, [the absolute variation bound](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) gives a common size $u$ with
$$
                   \sum_{i=j}^b|\lambda_i-u|\lesssim_j a^{1+1/(j-1)} .
$$
It follows that $u\le(1-\epsilon)a+o(a)$. Rows two through $j-1$ together have size $o(a^2)$, so $\lambda_1\ge(\epsilon/2)a^2$ eventually. It suffices to exclude a sequence of failures with $\lambda_1\ge\delta a^2$ for any fixed $\delta>0$. This also proves the corollary once the third assertion is established. Indeed with $\lambda_1=o(a^2)$ one has $u\sim a$ by total size for every fixed $j$, and $1/(j-1)$ can be arbitrarily small.

## 2. Sizes and a step

Assume such a sequence of failures. Write $B=\lambda_2$, $q=\lambda_3$, $R=a^2/B$, $g=b-a$, $\Lambda=\log a$. Use [the earlier shape reduction](../middle-columns/Proof.md#2-sizes-and-a-step) in its version with a positive first-row share. With $r_*$ a median of lengths from row three through row $b$, we have
$$
 \begin{gathered}
    g=o(a),\quad \lambda_1\sim a^2,\qquad R\to\infty,\qquad R\lesssim\Lambda^2,
       \qquad a/(1+\log R)\lesssim q\lesssim aR^2,\\
    r_*\le a^{.81},\qquad
                 gr_*\le\sum_{i=3}^b|\lambda_i-r_*|\lesssim aR^3.              \tag{2}
 \end{gathered}
$$
Here and below the constants in $\lesssim$ are independent of $a$. The inputs after the two bounds already cited are [the area estimate](../binary-minors/Minors.md#1-the-first-row), [redistribution](../redistribution/Comparison.md#1-the-proposed-bound), [the third-row bound](../third-row/Third.md#1-results) and [the variation theorem](../thin-classes/Thin.md#1-the-comparison) with two leading rows and $p=2/3$. In particular the area from row three is at most $a^{9/5}\Lambda^5$, giving the median bound, and the last theorem bounds the variation scale squared by $O(R^3)$. These deductions use no size restriction on a list of parts.

Divide $g$ as evenly as possible into $\lceil g/R^2\rceil$ positive steps, each raising outer degree by one and decreasing inner degree by its step size, adjusting only row one to make the total correct. At the end raise outer degree to $b$ at inner degree $a$. These last changes weakly increase multiplicity by multiplying highest vectors by a pure power. All new first parts are asymptotic to $a^2$ by (2). Consequently a step of the following form must strictly decrease multiplicity.
$$
       (n-1,f+e)\ \longrightarrow\ (n,f),\qquad f\ge a,\quad f\sim a,\quad
                n>a,\quad n-a=o(a/R),\quad 1\le e\lesssim R^2.                \tag{3}
$$

## 3. Contradiction

We summarize the proof at (3), giving the dependencies in order.

1. With $H=a^{1-10^{-7}}$, draw a first cut through the row lengths, column heights and deficits at $1.05H$. Compute two signed second-degree coefficients at its positive minimum. [The cut calculation](Cut.md#2-choosing-the-three-thresholds) finds an interval of relative width of order $a^{-10^{-7}-10^{-29}}$ free of the **transformed** sizes. All three thresholds are obtained from the same interval, and the number of exceptional coordinates is at most $2a^{2\cdot10^{-7}}$. [The comparison of the minima](Cut.md#3-comparing-the-two-real-minima) shows that resolving the extra rows and bits separately changes the two corrections by less than the precision required. The exterior margin uses [the odd-width estimate](../unrestricted-interval/Proof.md#3-a-test-using-every-positive-excess).
2. Use the exact [two-alphabet coefficient formula](../cycle-roots/Marks.md#1-exact-extraction), with the conventions in [Cut, Section 1](Cut.md#1-notation-and-the-real-estimates). The negative diagram at the older endpoint loses its first row of size $c$ when $c>0$. The formula needs the two deviation lists before the retained columns are stripped to fit in the available rows, which holds by construction, and $h_j\gg t+m$ to cancel the poles. For the latter use $h_j\ge .9H$. No spacing assumption is needed for the identity. Introduce a common marker for the degree of all crossings in the residual alphabets, keeping the contraction unmarked.
3. [The character estimate](Response.md) computes the cost of a corner of signed content $v$ in terms of $A_i+(B_i^*/A_i)v$. The key is to normalize the distinguished-cycle recurrence on the full diagram and differentiate it in the first two site directions. [The finite-cap identities](Letters.md) give the same change of variable in the retained moments. Hence [the cut clears all required centers](Cut.md#4-separation-at-the-corrected-point). This uses the stationary point with the residual crossing factors omitted.
4. We cannot directly pass the fixed-variable character bound through the gamma integrals. [Lemma 2](Tail.md) instead removes the degrees above $K=\lceil a^{20\cdot10^{-7}}\rceil$ **after extracting the coefficient**. Its cost is at most $H_*\exp(-a^{17\cdot10^{-7}})$ at each endpoint in the common normalization. Here $H_*$ is the positive product at the new crossing-free minimum. The proof keeps the factorials for the actual lengths of successive removals and moves the real radii only on the weak axes near the cut.
5. [The localized calculation](Local.md) treats degrees through $K$ as an analytic multiplier. It preserves the sign in the paired coefficient integral even at equal lengths. In the same normalization the difference, new minus old, from these degrees is at least $H_*\exp(-a^{16.5\cdot10^{-7}})$ for sufficiently large $a$.

The last bound exceeds both error terms together. This contradicts the strict decrease at (3), proving Theorem 1. $\square$

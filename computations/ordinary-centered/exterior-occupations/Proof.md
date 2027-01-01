# Ordinary Foulkes comparison with an arbitrary common row length

Research draft, 1 January 2027. Characteristic zero. We work over $\mathbb C$. Independent mathematical review and formal verification are pending.

For $b\ge a$, put
$$
  S_\lambda=[s_\lambda]h_a[h_b],\qquad
  T_\lambda=[s_\lambda]h_b[h_a]\qquad(\lambda\vdash ab).
$$
If $\lambda$ has more than $a$ rows then $S_\lambda=0$ by Pieri. In all other cases use zeros to pad it to $a$ rows.

## 1. Statements

**Theorem.** For all sufficiently large $a$, uniformly in $b\ge a$ and $\lambda$, the ordinary comparison $S_\lambda\le T_\lambda$ holds whenever
$$
          \boxed{\qquad
          a-\max_{c\ge0}\#\{i\le a:\lambda_i=c\}
                         \ \le\ a^{10^{-20}} .\qquad}              \tag{1}
$$
There is no restriction on the location or parity of the common length or on the exceptional lengths. In particular an unbounded number of longer rows and an unbounded number of shorter rows are allowed simultaneously.

**Odd-length estimate.** Let $b=a+g>a$ and let $c>b$ be odd. Put $n=g+\#\{i\le a:\lambda_i\ne c\}$. If $n\le a^{10^{-12}}$ then, for all sufficiently large $a$,
$$
               T_\lambda\ \ge\ \exp(a^{0.99999}) S_\lambda.         \tag{2}
$$
In fact the proof gives a lower bound $\exp(c_0 a/n)$ on the ratio when $S_\lambda>0$, for some absolute $c_0>0$. No strict comparison is claimed for zero source.

These are asymptotic statements with no numerical onset. The exponent in (1) is small. Its role is to distinguish a fixed power of the rank from a fixed number of exceptional rows. Neither statement settles the unrestricted conjecture.

### Proof of the theorem from the odd-length estimate

The diagonal $b=a$ gives equality. If the result fails along a sequence with $a\to\infty$, the [polynomial-gap comparison](../corner-response/Proof.md#1-statements) gives $g=a^{o(1)}$. Choose a maximizing $c$ in (1).

* At $c\le b$, use [the common length bound up to the mean](../sparse-changes/Proof.md#1-statements), since $a^{10^{-20}}\le a^{1/200}/2$ eventually.
* For even $c>b$, use [the fixed power bound above the mean](../short-row-modes/Power.md).
* For odd $c>b$, $n\le a^{10^{-12}}$ eventually. Apply (2).

Each possibility contradicts failure. This proves (1) from (2) and those earlier research drafts. $\square$

## 2. Proof of the odd-length estimate

Here is the organization of the proof, with the arguments in the linked sections. Write
$$
 \begin{aligned}
    r&=c-a,\qquad d=c-b,\qquad n=p+h+g,\\
    \lambda&=(c+\alpha_1,\ldots,c+\alpha_p,c^{a-p-h},
                               c-\omega_h,\ldots,c-\omega_1),\\
    \beta&=(c^g,\omega),\qquad L=|\alpha|.
 \end{aligned}
$$
The labels $\alpha,\omega$ record strictly positive changes on either side of $c$. We have $|\omega|=ad+L$ and $|\beta|=br+L$.

The determinant twist on the site representation has sign on permutations. Consequently the source has an upper bound by subsets of distinct monomials with prescribed sums. The target is a space of highest vectors in an exterior power with incidence equations. [Mixed, Section 1](Mixed.md#1-statement) gives the precise model. We assume $S_\lambda>0$.

The main input is a lower bound obtained by choosing a probability law on monomial subsets of the target. The entropy of the law measures how many independent choices are available. A unitary integral measures how much of the distribution survives orthogonal projection onto highest vectors. Both estimates are needed, since counting a torus weight alone need not give a lower bound on its highest-weight multiplicity.

1. [Density, Sections 4–7](Density.md#4-the-projection-and-entropy-principle) gives the integral for one alphabet. A determinant expansion implements the product of independent Bernoulli occupations. Neighboring monomials force decay away from scalar matrices on the active columns. Exact averaging on the group of short rows removes the other block. The remaining phase cancels to first order because the mean weights were prescribed. The lower bound on the compressed trace and a lower-tail estimate for the information content give a lower bound on dimension.
2. [Mixed, Section 2](Mixed.md#2-the-density-estimate-on-two-groups) extends the argument to two alphabets. Operators creating a matched pair of letters control the second group in the decay estimate. For an admissible law of entropy $\mathcal H$, the resulting bound is $\exp(\mathcal H-2a^{0.8})$.
3. If $L\le a^{0.2}$, [Mixed, Section 3](Mixed.md) constructs auxiliary harmonic vectors by alternating cofactors. They impose the short types on separate sites, leaving the regular sites available for the [one-alphabet distribution](Density.md#3-active-bernoulli-occupations). All the contributing vectors satisfy the harmonic equations.
4. If $L>a^{0.2}$, [Mixed, Sections 4–6](Mixed.md#4-the-larger-positive-change) first removes the incidence equations with a small collection of auxiliary sites. To obtain the required probabilities it thins the old monomials by deleting matched letters. A common random addition restores the missing weight. Splitting some probability among neighboring patterns produces the entropy gain and the directional bounds for the integral at the same time.

[The fixed power estimates](FixedPower.md) check both constructions with $n\le a^{10^{-12}}$. The preliminary proofs in Density and Mixed are written with $n=a^{o(1)}$ for readability. The quantified estimates allow bounded $d$ whenever it meets the actual requirements of the construction.

Specifically both constructions gain at least $c_1a/n$ in entropy above $\log S_\lambda$ before losses $o(a/n^3)$, for an absolute constant $c_1>0$. Since $a^{0.8}=o(a/n)$, the dimension bound gives $T_\lambda/S_\lambda\ge\exp(c_0a/n)$ eventually. This implies (2) as $c_0a/n\ge a^{0.99999}$ eventually. $\square$

## 3. Scope of the reduction

Combining (1) with the [distance bound](../leading-rows/Proof.md#the-proposed-bound), any sequence of failures with $a\to\infty$ must have both
$$
       a-\max_c\#\{i:\lambda_i=c\}>a^{10^{-20}},\qquad
                  \sum_{i=1}^a|\lambda_i-a|=a^{1+o(1)}.
$$
These constraints are compatible. For example, two neighboring lengths can each occur on a positive fraction of the rows, together with a smaller number of extreme rows accounting for the area constraint. The methods here alone give no general comparison in that setting.

# A finite lower bound directly in Schur coefficients

Local research draft. Characteristic zero. Independent review pending. This bound uses the full space before contraction and is valid for **both** parities of $b$. It needs no hypothesis on the width of the deficit partition other than $\rho_1\le b$.

Use the notation and mixed model of [Reserve.md](Reserve.md), $a<b$, $\ell(\lambda)\le a$, $c>0$. Put $s=\ell(\delta)$, $t=d+r$, and take alphabets $Z,Y$ of sizes $t,s$. Let $B_m$ stand for $h_m$ when $b$ is even and $e_m$ when $b$ is odd. For a profile $\mathbf m=(m_0,m_1,\ldots)$ with $\sum m_j=b$ and $\sum j m_j=c$, define
\[
       J(\mathbf m)=
       [s_{(b^d,\rho)}(Z)s_\delta(Y)]
                 \prod_{j\ge0} B_{m_j}[h_{d+j}(Z)h_j(Y)] .
\]
This is an ordinary nonnegative multiplicity. Denote the count of occupied sites by $u=b-m_0$.

**Theorem D.** The target coefficient $T$ satisfies
\[
                     T\ \ge\ \sum_{\mathbf m\in\mathcal F} J(\mathbf m)
\]
for each of the following separate families.

1. $m_1=0$ and $2t+2u-1\le b$.
2. For any fixed $h\ge2$, all occupied degrees are at least $h$ and $u+t+\max(t,\lceil ut/(h-1)\rceil)\le b$.
3. The largest occupied degree has multiplicity at least $ts+1$.

Indeed, before taking the incidence quotient, group all sites by their $Y$ degree. The site-weight condition forces $Z$ degree $d+j$ at every site of $Y$ degree $j$. Symmetrizing or alternating under permutations gives exactly the indicated tensor product by projecting to a fixed assignment of degrees and using its stabilizer. Distinct profiles have disjoint multidegree orbits. After highest-type extraction, apply the corresponding lemma of [Restriction.md](Restriction.md) to the full sum at every generic fixed $Z$, with $D=Z$. In families 1 and 2 the bound is monotone in $u$, so use the largest $u$ present. In family 3 the polynomials have common total degree $c$. Each lemma gives independence on the incidence locus, hence in the quotient. The three estimates may be maximized. Adding them would require independence on a larger space.

The determinant argument of Reserve gives concrete summands of the first bound without having to calculate the full $J$. The third family can use slots of degree one, even when every site has positive degree. On its own it may give a small bound.

## A binary example

For $a=b-1$, $\rho=\delta=(c)$, $2\le c\le b$, the shape is $(b+c,b^{a-2},b-c)$ with a terminal zero dropped. For even $b$ the summand $J$ is
\[
                [z^c](1-z)
                  \prod_{j\ge0}{m_j+j+1\brack m_j}_z.
\]
Indeed the weight character of $\operatorname{Sym}^{m_j}(\operatorname{Sym}^{j+1}\mathbb C^2)$ at $(1,z)$ counts partitions in the indicated rectangle, and the two-letter Weyl denominator gives $1-z$. For odd $b$ use the exterior character, counting subsets of size $m_j$ of $\{0,\ldots,j+1\}$ by their sum. Family 3 here requires only three equal maxima. In particular at $c=b$ and $b$ even the uniform degree-one profile gives $J=1$, seen from the binary quadratic formula or the displayed coefficient.

[profiles.py](profiles.py) compares all three criteria to the exact target in this example. It also tests the multivariable restriction in Lemma 3 by exact modular evaluations with generic tuples. The largest repeated degrees in the tests may equal one.


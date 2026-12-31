# Encoding a plethysm coefficient on a face and one box below it

Research draft of 31 December 2026, developed with OpenAI Codex.
We work in characteristic zero and use the [original alphabet](Original.md).
Independent mathematical review and formal verification are pending.

## 1. The identity

Put $S(\lambda)=[s_\lambda]h_a[h_b]$ and
$T(\lambda)=[s_\lambda]h_b[h_a]$. Let $n\ge1$, $k\ge2$, and take
$$
 \begin{gathered}
  0\le j\le \binom{n+k-1}{k},\quad
  \kappa\vdash kj,\quad\ell(\kappa)\le n,\qquad
  \kappa_1\le \binom{n+k-1}{n},\\
  C_i=\binom{n+k}{n+i},\qquad
  M=2C_1,\qquad V=4C_2+C_1,\qquad E=2C_2,\\
  a=M+j,\qquad b>a,\qquad
  X=ab-a-V-nE-kj .
 \end{gathered}                                                     \tag{1}
$$
Pad $\kappa$ to length $n$. The bound on $\kappa_1$ is automatic
for positive coefficients below. A basis wedge uses each degree-$k$
monomial at most once. The total degree in one variable across all
such monomials is $\binom{n+k-1}{n}$.

For $i=0,1$ set
$$
 \lambda(i)=
 \left(X+1-i,\ V+1+i,\ E+1+\kappa_1,\ldots,E+1+\kappa_n,\
                           1^{a-n-2}\right).
$$

**Proposition.** At every $b>a$,
$$
 \boxed{\quad
 S(\lambda(0))=T(\lambda(0))
   = T(\lambda(1))-S(\lambda(1))
   =[s_\kappa]e_j[h_k].
 \quad}                                                           \tag{2}
$$

The first shape realizes the coefficient on a common face when
the coefficient is positive. Moving one box from the first row
to the second makes the same integer the **difference** of
multiplicities at the same parameters.

## 2. The two highest prices

Use a first odd letter $y$, followed by even letters $x,v$ and an
even alphabet $U$ of size $n$, in that order. Give them prices
$2k,0,-1,-2$ respectively. A slot of degree $c\in\{a,b\}$ using
$y$ has form
$$
         y x^{c-1-t-|\alpha|} v^t U^\alpha ,
                  \qquad t\ge0,\quad\alpha\in\mathbb N^n .
$$
It can occur only once. Each slot without $y$ may repeat, and
the only such slot of nonnegative price is $x^c$.

The positive slots are those with $t+2|\alpha|<2k$. Their number
is $M$, their total $v$-degree is $V$, and their product has exponent
$E$ on **each** letter of $U$. To see this, write
$D_r=\binom{n+r-1}{r}$ and sum over $0\le r<k$. The three counts
are respectively
$$
 \sum 2(k-r)D_r,\qquad
 \sum \binom{2(k-r)}2D_r,\qquad
 \sum 2(k-r)\frac{rD_r}{n}.
$$
Use $\sum D_r z^r=(1-z)^{-n}$ and
$\sum rD_r z^r/n=z(1-z)^{-n-1}$ to get (1).

Here $M\ge k(k+1)\ge 4k-2$ and $M\ge 2(n+2)$ by the first two
terms of the sum for $M$. In particular both inner degrees allow
all slots with $t+2|\alpha|\le 2k+1$. Also $V-E\ge C_1\ge\kappa_1$
and
$$
   V+nE+kj\le (2k-1)a,\qquad
   X\ge a(a-2k+1)\ge (2k-1)a\ge V+2,
$$
since $nE\ge2$. Hence both displayed shapes are partitions.

Let $P=2kM-V-2nE$ be the sum of the positive prices. It is the
maximum in either character. Take all positive slots and fill
unused positions with the pure power of $x$.

Consider the part of the two characters with $y$-exponent exactly
$a$. At price $P$ all positive slots occur, with $j$ further
slots containing $y$ from the tied layer $t+2|\alpha|=2k$.
The target uses $b-a$ pure powers in addition. The two characters
at this price and exponent agree. Corresponding lists use the
same $(t,\alpha)$, so their $v$- and $U$-degrees agree and total
degree fixes the $x$-exponent. At $v$-degree $V$ all the ties
have $t=0$, and their distinct $U$-monomials have degree $k$.
The common character there is
$$
         y^a x^X v^V (\det U)^E
                   \operatorname{ch}\bigwedge^j\operatorname{Sym}^k U .
                                                                    \tag{3}
$$

Now consider price $P-1$, still with $y$-exponent $a$. In either
list the deficit is the sum of the prices of missing positive slots
and the absolute prices of included negative slots. In particular
no $y$-slot worse than price $-1$ occurs. Every list on the source
side is matched by the same $(t,\alpha)$ on the target side with
$b-a$ pure powers, exhausting the part with no impure $y$-free
slot. All remaining target lists have exactly one $y$-free slot
$v x^{a-1}$ in place of a pure power. The other slots must attain
price $P$. At $v$-degree $V+1$ the difference is therefore (3)
multiplied by $v/x$. There is no factor $b-a$ since the pure powers
are indistinguishable.

## 3. Extracting the coefficient

For any contributing diagram $\gamma$, the maximum-price part of
its hook Schur character has $y$-degree $\ell(\gamma)$. It deletes
the first column, then the first two remaining rows with $x,v$.
The rest contributes the ordinary Schur character on $U$. Indeed
the prefix bounds of [Section 1](Original.md) must all be attained
at the three strict price drops. At each of these one-letter stages
this fills the indicated column or row uniquely.

At price $P$ this extracts exactly the Schur coefficients with
leading price $P$. The powers of $y,x,v$ and the Schur index on
$U$ distinguish the diagrams. Thus (3) gives the common coefficient
at $\lambda(0)$, and the difference vanishes on **every** diagram
of height $a$ and leading price $P$ in this alphabet.

At $P-1$ we have to exclude contributions from price $P$ diagrams.
Those of height $a$ have just cancelled. A shorter diagram cannot
give $y^a$. A taller one must lose at least $2k$ in price to give
$y^a$, by the first prefix bound. Therefore (3) multiplied by $v/x$
gives the difference at $\lambda(1)$ with no contamination. This
proves (2). At positive common multiplicity the face is proper, since
using pure powers alone gives score zero, strictly below $P$.

## 4. What is encoded

In particular **any** ordinary plethysm coefficient
$[s_\mu] h_j[h_c]$ with $c,j\ge1$ can be realized this way.
For $\ell(\mu)\le j$ one has
$$
        [s_\mu]h_j[h_c]=[s_{\mu+(1^j)}]e_j[h_{c+1}].
$$
Indeed in the slot description of [Section 1](Proof.md) tensoring
with the determinant raises every weight by one and twists the
permutation action by sign. See also
[Fischer and Ikenmeyer, Lemma 4.1](https://arxiv.org/pdf/2002.00788#page=6).
Set $k=c+1$, $\kappa=\mu+(1^j)$ and take $n=kj$. This meets (1)
since $\binom{n+k-1}{n}\ge n+1$. A coefficient with
$\ell(\mu)>j$ vanishes by Pieri, and zero is realized for example
at $(n,k,j,\kappa)=(2,2,1,(1,1))$.

This is an embedding of one coefficient into a difference. Applying
it separately to two coefficients constructs two different Foulkes
pairs. It gives no sign comparison between them.

### Exact values and strictness

Even at $b=a+1$ on the explicit nonnegative family $\lambda(1)$,
computing the exact difference is #P-hard. Deciding strict positivity
is NP-hard and deciding equality is coNP-hard. These statements
concern unary inputs as well.

Use the known hardness of $[s_\kappa] e_j[h_3]$ in
[Fischer and Ikenmeyer, Theorems 3.1 and 3.2](https://arxiv.org/pdf/2002.00788#page=5),
in the dual notation of that paper. For $j\ge1$ take $k=3$,
$n=3j+4$, so (1) applies to every $\kappa\vdash 3j$. We obtain
$$
 \begin{gathered}
  a=(n+2)(n+3)+j,\qquad
  \lambda(1)_2=(n^2+13n+34)/2\le a,\\
  d=ab-\lambda(1)_1=a+V+nE+3j=(7a+j)/2 .
 \end{gathered}
$$
This is a polynomial-size, value-preserving reduction with $a$
rows and $d<7a/2+\sqrt a/6$. The decision assertions follow by
preserving positivity and taking its complement, since (2) proves
nonnegativity on the image. We claim no corresponding upper bounds.
These results distinguish computing the size of a difference from
proving a weak inequality for the family. They do not give evidence
for a negative value.

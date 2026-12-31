# Lifting a separated profile and a spare site

Use the notation of [the main argument](Proof.md), §2. In particular $s\ge2$ is fixed, $A=O_s(a\log a)$, $C=\lceil a^{2/5}\rceil$ and $d=\lfloor C/3\rfloor$. We allow any fixed minimum $0\le t\le s$ and either convention for $F$. Brackets include the cochain letters in the type. We use [the marker reduction](../fixed-excess-ties/Promotion.md) (MR) for the derivative complex and the quotient resolution.

## 1. Lifting the image of the full kernel

Suppose $v=a+O_s(a^{3/5}\log a)$ and $c$ is any of $C,C-1,\lfloor C/8\rfloor$. Fix a type $\zeta$ of size $O_s(a\log a)$ and take a finite cap $c'\ge c$. Then
$$
 [L_{v,t,c'}]_\zeta\ \ge\
    \sum_{\substack{\beta:\,c<\beta_i\le c'\\ \ell(\beta)\le v}}
                        [W_\beta J_{v-\ell(\beta),t,c}]_\zeta .       \tag{1}
$$
Moreover one can replace the terms without an entry $c'$ by the entire multiplicity $[L_{v,t,c'-1}]_\zeta$ if $c'>c$.

Filter by the sum of the site degrees strictly above $c$, keeping sums at most a given integer. For the full floor-zero complex the associated graded pieces split by high profile $\beta$, with derivatives only on the remaining low sites. On contributing profiles
$$
             \ell(\beta)\le |\zeta|/c=o(a),\qquad
           (v-\ell(\beta))c>|\zeta|+\zeta_1 .
$$
The [capped Laplacian](../singleton-angles/Proof.md), §2.1, kills the positive cohomology on those low sites at every needed type, as in MR §2. The relevant types are contained in $\zeta$. By the long exact sequences of this finite filtration, every associated graded kernel vector of type $\zeta$ lifts to the full kernel with cap $c'$.

Project to minimum $t$. This is a cochain map and preserves each surviving high profile. On each graded piece lift a basis whose projections are independent in $W_\beta J_{v-\ell(\beta),t,c}$. The projected lifts still have independent leading parts. This proves (1). Leading parts containing $c'$ are independent even modulo the entire cap-$(c'-1)$ kernel by the same argument.

## 2. The short row in the quotient estimate

Use the same $v,c$ as in §1. For $t=0$ the quotient $Q_{v,t,c}$ is zero. For $t\ge1$, at any type $\eta$ of size $O_s(a\log a)$ we claim
$$
       [Q_{v,t,c}]_\eta \le
          \sum_{\ell,e}
          [F_*^\ell V_{t-1}\otimes F^u V_c]_{\gamma},\qquad
                              u=v-\ell .                           \tag{2}
$$
Here $1\le\ell\le\min(v,\ell(\eta))$, $0\le e\le t-1$, and we require
$$
  \gamma=(\eta_1-1,\ldots,\eta_\ell-1,e,\eta_{\ell+1},\ldots)
        \text{ a partition},\qquad |\eta|-tv=(c-t)u-e.
$$
In particular $u=O_s(a^{3/5}\log a)$. Equivalently remove the row $\ell+1$ of $\gamma$, even if it is empty, then add one to each of the first $\ell$ rows to obtain $\eta$.

Use the resolution of MR §2 with $P_c=\bigoplus_{0\le i\le c}V_i$, $U=\bigoplus_{0\le i<t}V_i$, and terms
$$
                    R_j=F_*^j U\otimes F^{v-j}P_c .
$$
By successive long exact sequences the quotient at degree zero is bounded by the sum over $j>0$ of the multiplicities of $H^j(R_j)$, with the cochain letters included. Indeed first take the short exact sequence from the kernel of $R_0\to F^v(P_c/U)$, then present that kernel from $R_1$ and continue. Each individual $R_j$ homogenizes in one extra letter to the restriction of
$$
  F_*^j \operatorname{Sym}^{t-1}(\mathbb C\oplus V)
      \otimes F^{v-j}\operatorname{Sym}^{c}(\mathbb C\oplus V).
$$
The differential uses $E_{0i}$ in this representation. The maps between different resolution terms need only commute with the derivatives. The homogeneous degree of this term is $D=(t-1)j+c(v-j)$.

Here are details of the cohomology test on an irreducible $\gamma$ of this homogeneous representation. They give an elementary proof of the portion of the parabolic cohomology formula that we use. Put $r=\dim V$. In cochain degree $i>0$ let $\mu$ be a type before the exterior letters, $\eta$ the type after, and $e=D-|\mu|=D-|\eta|+i$. Restriction and vertical Pieri give
$$
          \gamma_j\ge\mu_j\ge\gamma_{j+1},\qquad
          \eta_j-\mu_j\in\{0,1\},\qquad |\eta|-|\mu|=i .
$$
With compact invariant inner products $E_{0j}^*=E_{j0}$. Write $c_k(\nu)=\sum_j \nu_j(\nu_j+k+1-2j)$ for the quadratic Casimir. Twice the cochain Laplacian on this summand is
$$
         c_{r+1}(\gamma)-c_r(\eta)-(e-i)^2-r(e-i)+|\eta| .          \tag{3}
$$
Indeed expand the anticommutator using $[E_{0j},E_{k0}]=\delta_{jk}E_{00}-E_{kj}$. The term $2\sum E_{j0}E_{0j}$ contributes $c_{r+1}(\gamma)-c_r(\mu)-e^2-re+|\mu|$. The rest contributes $2ie-c_r(\eta)+c_r(\mu)+i(r+1-i)$.

Expression (3) is the difference of the squared norms of the lists
$$
    (\gamma_1+r,\ldots,\gamma_{r+1}),\qquad
    (e-i+r,\eta_1+r-1,\ldots,\eta_r).
$$
The first list majorizes the second. For a prefix of length $k$ of the sorted second list omitting the distinguished first entry, use $\eta_j\le\gamma_j+1$. For a prefix including it, compare the complementary tail using $\eta_j\ge\gamma_{j+1}$. The totals coincide. Thus a harmonic summand must have identical sorted lists by strict convexity. If the distinguished entry is inserted after $k$ of the $\eta$ entries, for $j\le k$ one has $\gamma_j=\eta_j-1$, forcing $\mu_j=\eta_j-1$. For $j>k$ one has $\gamma_{j+1}=\eta_j$, forcing $\mu_j=\eta_j$. Consequently $k=i$ and
$$
   \gamma=(\eta_1-1,\ldots,\eta_i-1,e,\eta_{i+1},\ldots,\eta_r).
                                                                    \tag{4}
$$
Finite dimensional harmonic representatives compute cohomology by orthogonal decomposition.

Apply this at $i=j=\ell$. The branching rule and vertical Pieri are multiplicity free, and (4) determines $\mu$ uniquely. Thus a given copy of $\gamma$ accounts for at most one copy of $\eta$. Its multiplicity in the homogeneous term is precisely the displayed multiplicity in (2), by stability in the dimension. Also $|\eta|=D+\ell-e$. As $e=\gamma_{\ell+1}\le\eta_1$, we have $cu\le D\le 2|\eta|$, whence $u=O_s(a^{3/5}\log a)$.

For an actual constituent, forget the grouping of the $u$ degree-$c$ factors and use Pieri. For some type $\tau$ of $F_*^\ell V_{t-1}$,
$$
           e=\gamma_{\ell+1}\le \tau_{\ell+1-u}
                \le\frac{(t-1)\ell}{\ell+1-u}<t
$$
eventually, as $\ell=a+o(a)$ and $u=o(a)$. This proves the claimed constant bound and finishes (2).

## 3. One extra site

Here is a finite statement, with parameters independent of the asymptotics of §§1–2. Its proof uses the calculation (4), which holds for arbitrary site count, floor and cap.

**Lemma.** Suppose $s\ge1$, $k\ge\max(3,s+1)$, $2s+1\le d\le C-s-1$. For every partition $\pi$ of size $sk+d$ and exact length $k$, set $\rho=\pi-(1^k)$. Then
$$
   [J_{k+1,s,C-1}]_\pi=[L_{k+1,s,C-1}]_\pi
          \ge [F_*^k V_{s-1}\otimes V_d]_\rho .                     \tag{5}
$$
The right side is the sum of $[F_*^k V_{s-1}]_\xi$ over all $\xi$ of length at most $k$ such that $\pi/(\xi+(1^k))$ is a horizontal strip of size $d$. There is no factor loss.

**Proof.** Put $c=C-1\ge d+s$. A contribution to the quotient would require positive cohomology of a resolution term $R_j$ at cochain degree $i=j$, with $1\le j\le k$. Write $u=k+1-j$, so $1\le u\le k$. By (4) the inserted part is
$$
              e=(c-s)u-(d-s)\ge (u-1)d+s .
$$
If $u=1$, then $j=k$ and $\gamma_{k+1}=e\ge s$ in a product of $k$ powers of degree $s-1$ and one of degree $c$. Horizontal Pieri implies $\gamma_{k+1}\le s-1$. For instance the first row contains at least $c$ boxes, leaving at most $k(s-1)$ for the last $k$ rows. If $u\ge2$, then $j(u-1)=(k+1-u)(u-1)\ge k-1$. By (4),
$$
     sk+d=|\pi|\ge j(e+1)\ge (k-1)d+s+1>sk+d ,
$$
since $(k-2)d>(k-1)s$ for $k\ge3$ and $d>2s$. This proves equality of the first two terms in (5).

Every term in the projected kernel has site degree at most $d$, so the cap is immaterial. By [the centered model](../one-over/Proof.md), §§A–B, removing a determinant on the centered site space of dimension $k$ subtracts one from all the line tests and changes the site character by sign. Both partitions have length below $k+1$ and the respective totals are at least the total floors, so this identifies the multiplicity with $[L_{k+1,p,\infty}]_\rho$ using the opposite character and floor $p=s-1$. To lift the leading profile with one site of degree $d$, filter at cutoff $d-1$. There are only the all-low terms and the terms with a single site of degree $d$, with the other $k$ sites at $p$. The single high site is inert in the associated graded. The remaining sites are at their total minimum, giving precisely the right-hand character of (5). Thus by the long exact sequence it suffices to kill the first cohomology at $\rho$ on $k+1$ sites of floor $p$ and cap $d-1$.

By successive long exact sequences it is enough to check degree $j+1$ on each resolution term at index $j$. In this resolution let $i=j+1$, $u=k+1-j$. We need only consider $1\le i\le k$, so $2\le u\le k+1$. The inserted part of (4) is
$$
                  e=(u-1)(d-s).
$$
For $p=0$ only $j=0$ is used, giving the same expression. Since $(k+2-u)(u-1)\ge k$, a contribution would give
$$
          (s-1)k+d=|\rho|\ge i(e+1)>k(d-s)\ge (s-1)k+d .
$$
The last bound follows from $k(d-2s+1)\ge d$ at $k\ge s+1$ and $d\ge 2s+1$. This contradiction completes the proof. $\square$

For an example illustrating the size conditions, take $k=2$, $s=2$, $d=5$, $C=8$, $\pi=(8,1)$ and the alternating site character. The [finite check](kernels.py) gives $0,1,1$ respectively for the three quantities in (5). In the application $k=a+o(a)$, $s$ is fixed and $d=\lfloor C/3\rfloor\to\infty$, so both size conditions in the lemma hold.

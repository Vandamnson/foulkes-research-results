# The support quotient by its singleton positions

Let $\nu\vdash p$ have width $q$, and let $A_e(m)$ be the degree-$e$ support quotient in $S_\nu V_m^*$ with $V_m$ the centered permutation space. Assume $e\ge1$ and $e+q\le m$ throughout.

**Proposition.** For each $b,s\ge0$ with $b+s=e$ there are nonnegative integers $a_{\rho,\tau}$, independent of $m$, indexed by $\rho\vdash b$ and $\tau\vdash s$, such that
$$
 A_e(m)\simeq
  \bigoplus_{b+s=e}\;\bigoplus_{\rho\vdash b,\ \tau\vdash s}
         a_{\rho,\tau}\,
      \operatorname{Ind}_{\mathfrak S_b\times\mathfrak S_{m-b}}^{\mathfrak S_m}
                         ([\rho]\boxtimes[(m-e,\tau)]).                \tag{1}
$$
Whenever $a_{\rho,\tau}>0$ we have $\tau\subseteq\nu$, so $\tau_1\le q\le m-e$. The integers and the induced modules are understood with the usual empty-partition conventions.

## 1. Separating the singleton labels

On $p$ tensor positions form the vector space on all words of exact support $e$ on $m$ labels. Impose, for each choice of a position and a word on the other positions of support exactly $e-1$, the relation that the sum of its extensions by all unused labels vanishes in that position. Denote this quotient by $Y$ with the commuting actions of $\mathfrak S_p$ on positions and $\mathfrak S_m$ on labels. Then
$$
                  A_e(m)\simeq
                    \operatorname{Hom}_{\mathfrak S_p}([\nu],Y).     \tag{2}
$$
Indeed first apply antisymmetrization in the columns of $\nu$. This takes the relations precisely to the support-$e$ parts of inserting the all-ones covector into one exterior column of a product of exterior columns supported on $e-1$ labels. By the [support presentation](../simultaneous-powers/Charge.md#2-stability-of-the-transverse-coefficients), valid for $e+q\le m$, these generate all relations for the associated graded of that product after centering. Then project to type $\nu$ on the positions. Since $[\nu]$ has a one-dimensional space of column sign vectors by exterior Pieri, this is the stated multiplicity module. All operations are exact by semisimplicity. In particular (2) makes no assertion about the support presentation for unrelated position types of larger width.

For $b+s=e$ take $b$ formal labels required to occur at least twice and $s$ further formal labels required to occur exactly once. Write $\Pi_{p,b,s}$ for the set of words in these formal labels fulfilling these requirements. Its linear span has left action of $\mathfrak S_p$ and right action of $\mathfrak S_b\times\mathfrak S_s$ renaming labels. Write $J_{b,s}(m)$ for the vector space of injections from the formal labels to the $m$ actual labels, modulo summing all possible values of one designated singleton while keeping the other entries fixed, for each choice of singleton. Thus
$$
 Y\simeq\bigoplus_{b+s=e}
   \mathbb C[\Pi_{p,b,s}]\otimes_{\mathbb C[\mathfrak S_b\times\mathfrak S_s]}
                                  J_{b,s}(m).                        \tag{3}
$$
Before imposing the relations this is the orbit identification by renaming labels. The relations then agree exactly, because every extension uses one new label in one position, leaving all other equality blocks fixed.

## 2. Ordered distinct tuples

Fix the subset of $b$ actual labels used by the repeated letters. The choices of their ordering form the two-sided regular representation of $\mathfrak S_b$, which decomposes as $\bigoplus_{\rho\vdash b}[\rho]\boxtimes[\rho]^*$. On the other $u=m-b$ labels consider injections of the $s$ singletons. Their quotient by the relations of Section 1, as a representation of $\mathfrak S_u\times\mathfrak S_s$, is exactly
$$
             \bigoplus_{\substack{\tau\vdash s\\ \tau_1\le u-s}}
                               [(u-s,\tau)]\boxtimes[\tau]^*.        \tag{4}
$$
For $s=0$ use the trivial representation. For $s>0$ take the coordinate inner product on the space of injections. Write $d_j$ for deleting entry $j$ in an ordered distinct tuple. The adjoints of these deletion maps insert the sums in the relations. Thus the quotient is isomorphic to the kernel of $\sum_{j=1}^s d_j^*d_j$.

Before imposing the relations, taking the invariants of the regular representation of $\mathfrak S_u$ under $\mathfrak S_{u-s}$ on the unused letters gives, by Pieri, precisely the modules
$$
            [\lambda]\boxtimes[\tau]^*
             \qquad(\lambda\vdash u,\ \tau\vdash s,\
                     \lambda/\tau\text{ horizontal}),
$$
each with multiplicity one. Let $T_j$ be the sum of all transpositions in $\mathfrak S_j$. On injective tuples,
$$
    \sum_{j=1}^s d_j^*d_j
             =sI+T_u-T_s-\binom{u-s}{2}I .                          \tag{5}
$$
Indeed on the left each position may retain its value or be exchanged with one unused letter. On the right $T_s$ accounts for the swaps of two used letters, and the scalar binomial accounts for the swaps of two unused letters.

The scalar of $T_j$ on $[\omega]$ is the sum of the contents $l-i$ over boxes $(i,l)\in\omega$. To see this directly take the coefficient of the original row tabloid in the image of its polytabloid. Only swaps in a row or a column can contribute, with signs $+1,-1$, respectively. In fact if a transposition is a product of a row permutation and a column permutation, every fixed entry has to be fixed by both, since its row and column have just that entry in common. The difference between the two counts is the content sum.

On $[\lambda]\boxtimes[\tau]^*$, the last calculation makes (5) the scalar
$$
 s+\sum_{(i,l)\in\lambda/\tau}(l-i)-\binom{u-s}{2}.
$$
The $u-s$ added boxes have distinct columns, so the sum of $l-1$ is at least $\binom{u-s}{2}$. Each added box has $\tau'_l$ boxes above it, giving $\sum(i-1)\le s$. Equality in both bounds holds precisely when the added columns are $1,\ldots,u-s$ and they exhaust the columns of $\lambda$, equivalently $\lambda=(u-s,\tau)$. This proves (4).

## 3. Reassembling the letters

Induce from the stabilizer of the $b$-element subset. Equations (2)–(4) give (1), with $a_{\rho,\tau}$ the multiplicity of the label type $[\rho]\boxtimes[\tau]$ in the position multiplicity space
$$
           \operatorname{Hom}_{\mathfrak S_p}
                       ([\nu],\mathbb C[\Pi_{p,b,s}]).
$$
These integers are independent of $m$. Moreover, in the formal words one can first choose the $s$ singleton positions and then permute their letters freely. Equivalently the position representation with its commuting label action is induced from the product of $\mathbb C[\Pi_{p-s,b,0}]$ on the other positions and the two-sided regular representation of $\mathfrak S_s$ on the singleton positions. Thus $\tau$ must occur on restriction of $[\nu]$ to those $s$ positions. Branching gives $\tau\subseteq\nu$, as required. $\square$

## 4. Labels of each transverse degree

Group the labels by their exact transverse degrees $j\ge1$. A profile is a finite list of partitions $\rho_j$ with sizes $n_j$ satisfying
$$
      \sum jn_j=p,\qquad \sum n_j=e.
$$
The partition $\tau$ above is $\rho_1$. On $m$ labels with $e+q\le m$, the corresponding summand of $A_e(m)$ is induced from
$$
              [(m-e,\rho_1)]\boxtimes[\rho_2]\boxtimes[\rho_3]\boxtimes\cdots
$$
with multiplicity
$$
             a(\rho)=[s_\nu]\prod_{j\ge1} s_{\rho_j}[h_j].            \tag{6}
$$
Indeed in the formal words of Section 1, equation (3), first fix the degrees of the repeated labels. This restricts the label permutations to $\prod_j \mathfrak S_{n_j}$. On the position side the ordered words of these multiplicities form the permutation module of the cosets of $\prod_j(\mathfrak S_j)^{n_j}$ in $\mathfrak S_p$. Taking the corresponding invariants on tensor positions of a letter space gives $\bigotimes_j(\operatorname{Sym}^j)^{\otimes n_j}$, with each $\mathfrak S_{n_j}$ permuting its tensor factors. Schur–Weyl duality gives (6). Inducing the repeated-label types in stages now yields the asserted refinement. In particular $\rho_1\subseteq\nu$.

For one copy of this summand, Frobenius reciprocity gives the scalar series
$$
            D_{\rho,m}(z)=S_{(m-e,\rho_1)}(z)
                                      \prod_{j\ge2}S_{\rho_j}(z),    \tag{7}
$$
where $S_\lambda(z)=s_\lambda(1,z,z^2,\ldots)$, so that the degree-$i$ coefficient pairs with $P_i(m)=\operatorname{Sym}^i\mathbb C^m$ for the permutation action. Use $D_{\rho,m}[i]$ for this coefficient.

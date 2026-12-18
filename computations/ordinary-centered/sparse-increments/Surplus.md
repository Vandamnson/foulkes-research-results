# Paying for the sparse part of the loss

Companion to [Sparse](Sparse.md). All representation comparisons are in characteristic zero. This is a research draft for independent verification.

## 1. The estimate

Use $n=a+1$, $a\ge100$, $1\le H\le a/100$ and take a partition $\mu$ with $\mu_2>4H+4$. Put
\[
 \begin{aligned}
 G&=[s_\mu]\sum_{r=n}^{n+H}h_r\sum_{l=0}^H P_l(H),\\
 J&=[s_\mu]\sum_{l'=0}^H s_{(n-l'-1,2)} Q_{l'}(a) .
 \end{aligned}
\]
Then
\[
                              G\le a^{20}J .                       \tag{1}
\]
The second quantity is the extra term in (8) of Sparse when the size tests hold. No bound on the number of letters is needed for (1). Our task is to pay for a whole interval of $r$ from the extra term at a single value of $n$.

Fix a profile of $l\le H$ sites of degrees $2\le d_i\le H$. Work first on ordered positions, keeping invariance under permutations of equal degrees. The remaining factor is a donor of degree $r$. Denote a one-row representation by $V_s$ and a Schur module by $V_\xi$.

## 2. Moving a box while keeping a two-row donor

Realize $V_{(p,2)}$ in degrees $(p,2)$ of positions $0,*$ by imposing $E_{0*}=0$. Here $E_{ij}$ replaces a letter at position $j$ by the same letter at $i$, as a derivation. To send a box to an ordinary position $i$ of degree $d$, apply $E_{i0}$ and project orthogonally back onto the kernel of $E_{0*}$ in degrees $(p-1,2)$.

This operation is injective for $p\ge d+4$. Indeed in the factorial monomial norm the transfer before projection has squared norm at least $p-d$ times the input squared norm, by the commutator and adjunction. If $E_{0*}f=0$ then
\[
                       E_{0*} E_{i0} f=-E_{i*}f .
\]
The squared norm on the right is at most $2(d+1)\|f\|^2$, by the two-position $\mathfrak{sl}_2$ decomposition. On the nonkernel in degrees $(p-1,2)$ the squared singular values of $E_{0*}$ are at least $p-1$. In fact the smallest positive one comes from the string with highest degrees $(p,1)$ and equals $p-1$. Thus the squared norm lost is at most $2(d+1)/(p-1)$ times the input squared norm, strictly less than $p-d$.

These projected transfers commute in the sense that changing their order does not affect the final vector at fixed destination degrees. The kernel realization is the orthogonal model for the quotient by the image of $E_{*0}$ from the adjacent weight. The transfers commute with $E_{*0}$ and with each other, so they act on this quotient before choosing orthogonal representatives. Thus a uniform shift within any equal-degree group preserves its symmetry.

## 3. Bounds from transpositions

In the full tensor realization, for a donor of size $r$ and other positions of total size $D$ write
\[
         A=\sum_{i\text{ in donor},\ j\text{ outside}}(1-(ij)).
\]
This operator is positive. On type $\xi$ in $V_r\otimes V_\chi$ it has scalar
\[
 rD-\frac{c(\xi)-c((r))-c(\chi)}{2}
       =\sum_i b_i(D-\chi_i)+\sum_{i<j}b_i b_j+\sum_i(i-1)b_i ,
                  \qquad b_i=\xi_i-\chi_i .                       \tag{2}
\]
The Casimir convention is that of Section 6 of Sparse. The cross term in the Casimir is twice the sum of the swaps between the two groups. Expanding gives (2). Horizontal Pieri gives $\chi_1\ge\xi_2$ and $b_1\ge r-D$. For $i>1$ we have $D-\chi_i\ge\xi_2$. Also
\[
   b_1(D-\chi_1)+\sum_{j>1} b_1 b_j=b_1\sum_{i>1}\xi_i .
\]
In particular $A\ge r\xi_2$, and when $r>D$ we also have $A\ge(r-D)\sum_{i>1}\xi_i$.

For a single ordinary site of degree $d$, on the two-row component $(r+d-t,t)$ this scalar is $t(r+d+1-t)$. If all projections to $t\ge2$ vanish at each ordinary site, then
\[
                  r\mu_2\|f\|^2\le\langle Af,f\rangle
                      \le (lr+\textstyle\sum_i d_i)\|f\|^2 .      \tag{3}
\]
Under our hypotheses this forces $f=0$ in type $\mu$. We will also use this for a larger donor and a smaller list of sites.

### 3.1. Combining quadratic positions

Suppose there are $C\ge1$ positions of degree two. Use two tests on them.

* Project a single one together with the donor to $(r,2)$.
* When $C\ge2$, project a pair together with the donor to $(r+2,2)$, retaining each multiplicity.

By symmetry we need only the first chosen single and the first chosen pair. On the joint kernel, the donor and all the quadratic positions can be merged into a donor of degree $r+2C-2$ and one position of degree two, injectively.

Here is a proof. On any chosen pair the single tests give the upper bound $2(r+2)$ on the expectation of the corresponding $A$ for a unit vector. The pair and single test kernels are invariant under the full letter group on the chosen triple, hence orthogonal projection to any of its types preserves the joint conditions for that triple. If its tail below the first row has size at least three, (2) gives the contradictory bound $3(r-4)>2(r+2)$. A tail of size two is also excluded, since $h_2[h_2]=s_4+s_{22}$ and addition of a horizontal strip of size $r$ cannot give $(r+2,1,1)$. This proves that every pair with the donor is supported only on the one-row and the first two-row hook components.

Now use $A$ for all $D=2C$ quadratic letters with the donor. For a vector in the joint kernel, any product of two disjoint cross differences $1-(ij)$ kills this vector. Its positions belong to the donor and at most two quadratic sites, where only trivial and standard permutation types occur by Schur–Weyl duality. On the standard representation one difference has image spanned by a single difference of coordinate vectors. The other disjoint difference kills that image. Alternation on any three positions occurring in two overlapping swaps also kills the vector.

It follows that
\[
                         \|Af\|^2\le(r+D)\langle Af,f\rangle .      \tag{4}
\]
Indeed the diagonal terms of $A^2$ contribute $2A$. For two distinct overlapping swaps $s,t$, with third swap $u$ on their three positions, the anticommutator of $1-s,1-t$ is
\[
                (1-s)+(1-t)-(1-u)+6\,\mathrm{Alt}_3 .
\]
Discard the nonpositive term in expectation. Each cross swap has $r+D-2$ neighbors. All other terms vanish as just proved. For $C=1$ the single test alone gives the same support conclusion.

The joint kernel is stable under the full letter group on the donor and all doubles, so apply (4) on one type at a time. A tail of size at least two would give spectrum at least $2(r-D)>r+D$ by (2), since $r>3D$. This is impossible. The remaining two types $(r+2C)$ and $(r+2C-1,1)$ each have multiplicity one. The all-initial-letter weight has dimension one and the weight with one second letter has dimension two by symmetry. Evaluation of $C-1$ double arguments at the donor is nonzero on each type. For the hook use the difference between the ratio of second to first letters at the donor and the mean of the corresponding ratios over the doubles, multiplied by the product of first letters at the prescribed degrees. The evaluation leaves $1/C$ times the difference with the last slot. Thus the asserted merging is injective.

## 4. Constructing the extra term

All the following operations are equivariant. A slot selected from an equal-degree group is polarized out with symmetry on the remaining group. This is an injection before projecting to types. In each case we produce a donor of type $(p_0,2)$, together with ordinary sites. The final first part of the donor must be $p=n-l'-1$ when $l'$ ordinary sites remain. We spend exactly $p_0-p$ transfers as in Section 2.

**A single successful double test.** Keep the projected pair as $V_{(r,2)}$ and set $l'=l-1$. Increase all remaining degrees by one, then give the additional $r-n+1$ transfers to one maximal remaining site.

**A successful pair test.** Use $V_{(r+2,2)}$ and $l'=l-2$. Increase all remaining degrees by one, then give $r-n+3$ more transfers to one maximal remaining site. The single and pair cases always have a remaining site, because otherwise the input has at most four letters outside the donor, contradicting $\mu_2>4H+4$.

**The joint kernel with $C>0$.** Merge as above. Put $r'=r+2C-2$. Besides the remaining double there is a site of degree $d\ge3$ whose joint projection with this double and the new donor to shapes $\tau$ with $\tau_2\ge2$ detects the vector. More precisely the collection of such projections over these sites is jointly injective on type $\mu$. Otherwise by Pieri every single site with the donor would have second row at most one. Equation (3) with donor $r'$ is a contradiction. There must be a site of degree at least three since a profile consisting only of doubles has at most $2H$ letters outside the original donor.

For each detected component, the product $h_{r'}h_2 h_d$ gives $\tau_1\ge r'$, $\tau_3\le2$, $\ell(\tau)\le3$, $\tau_2\le d+2\le r'$. Hence by Pieri it occurs in $s_{(r',2)} h_d$. Use one output copy for each input multiplicity separately. The multiplicity cost is at most three by first combining $h_{r'}h_2$. The site of degree $d$ is now distinguished. Here $l'=l-C$ and $p_0=r'$.

**No doubles.** Use (3) to choose one site of degree $d$ and a component $(r+d-t,t)$ with $t\ge2$. It occurs in $s_{(r-2,2)} h_d$ by Pieri since $t\le d\le r-2$. The degree $d$ site is distinguished, $l'=l$ and $p_0=r-2$.

In the last two cases leave the distinguished site at $d$ and all strictly smaller degrees unchanged. Increase by one all other degrees at least $d$. This separates the distinguished slot from its former group and avoids a collision at $d$ from below. There are at most $l'-1$ such increases, while
\[
             p_0-p=\begin{cases}
              r-n+2C+l'-1& (C>0),\\
              r-n+l'-1& (C=0).
             \end{cases}
\]
Give any remaining transfers to a single maximal site of the resulting list. This may be the distinguished site when it is alone at the top.

In all four cases, before transfers the extra cost comes only from separating individual sites and taking isotypic projections, with separate use of their images. The final maximal degree is at most $5H+4$ and the donor first part always stays at least $n-H-1$. Section 2 therefore applies at each step. When singling out a maximum among equal degrees, first regard the corresponding symmetric subspace inside the tensor product with this one factor separated. After a positive additional shift the chosen maximum is unique. When the additional shift is zero the original symmetry is retained. Thus the full target of each construction is counted in $J$.

## 5. Summing without exponential cost

For each input profile take the two test images and the joint kernel. Their dimensions on type $\mu$ sum to at least the input dimension there. Decompose further as above, using a sum of image dimensions for each jointly injective test. We can bound the total by a polynomial times the output dimension, even though output copies arising from different choices may coincide.

For clarity a record consists of the case, $r,l,C$, the distinguished degree $d$ or zero, the selected intermediate type (at most three parts), the multiplicity index and the number of extra transfers given to the maximum. For a fixed record and final profile, first undo that last increase on a maximum. For the first two cases subtract one from each remaining degree and restore the removed doubles. In the other cases remove the unique distinguished degree, undo the increase on all larger degrees, put the distinguished degree back and restore $C$ doubles if needed. Thus the original profile is determined. No ordering of an equal-degree group is part of the record. An isotypic projection on one fixed choice is sufficient by symmetry. The two-test multiplicities are at most three, using $h_2[h_2]=s_4+s_{22}$. Each numerical entry is at most $3a$, and the number of records is at most $12(3a)^8\le a^{20}$. Each fixed record contributes at most the total dimension of the indicated output isotypic spaces. Dividing by the common irreducible dimension proves (1).

### 5.1. Reversing a record

Consider $H=10$, $r=n+2$ and the input degrees
\[
                   (2,2,3,4,4,7,8,9,10).
\]
Suppose we are in the joint kernel case, with distinguished degree $4$. After merging, the seven ordinary degrees are $3,4,4,7,8,9,10$. Keep the three and one four, then increase the other five degrees to obtain
\[
                         (3,4,5,8,9,10,11).
\]
The total transfer count is $2+4+7-1=12$, so there are seven extra powers to put on the maximum. The output has last part $18$. Undoing the seven leaves $11$ as the largest degree. Removing the distinguished four and decreasing all larger degrees recovers $3,4,7,8,9,10$. Finally put back that four and the two deleted doubles. The calculation illustrates the count of profiles, without asserting occurrence of any particular projected component.

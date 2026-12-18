# A sufficient condition using the height of the first column

Local proof draft, 13 December 2026. Ordinary Foulkes multiplicities over $\mathbb C$. Independent review pending.

Let $2\le a<b$, $\lambda=(L,\rho)\vdash ab$ with $\ell(\lambda)\le a$. Assume the second row has length $w=\rho_1=a+k$, $k\ge1$. Denote the column heights of $\rho$ by
\[
                 H=c_1\ge c_2\ge\cdots\ge c_w\ge1 .
\]
In particular $H=\ell(\lambda)-1$. Put $S=[s_\lambda] h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$.

**Theorem 1.** If for some $2\le p\le w$ one has
\[
                  H\ \ge\ p-1+k(c_p+1),                           \tag{1}
\]
then $T\ge S$. In fact the centered restriction from the target onto the unrestricted space on $a$ sites is surjective.

There is no lower bound on the gap $b-a$ beyond positivity. This uses the same two determinant tests as the previous [second-width draft](../second-width/main.tex). Here we first fix columns of site vectors reaching a maximum union. The other columns can then be tested by differences with an outside base point. When there is only one outside point, $k$ changes of base point within the union are needed.

## 1. Centered highest vectors

Use sufficiently many letter coordinates. For $j$ vector sites let $U_j$ be the space of highest-weight polynomials of letter type $\rho$, symmetric in the sites and invariant under simultaneous translation. Write $F_{j,d}\subset U_j$ for the subspace of degree at most $d$ in each site on independent inputs. For a dominant padding we have
\[
             \dim F_{j,d}=[s_{(jd-|\rho|,\rho)}] h_j[h_d].
\]
Indeed, homogenize to degree $d$ at each site using a new initial letter. The raising conditions into that letter are exactly the simultaneous infinitesimal translations after setting the new coordinates to one. All other highest conditions remain those of type $\rho$. This construction is reversible by dehomogenization.

Translation invariance identifies $U_j$ with symmetric highest polynomials on $j$ sites whose sum is zero. The inverse subtracts the mean before evaluating. The map
\[
        \pi:U_b\longrightarrow U_a
\]
given on such configurations by appending $b-a$ zeros is onto. To see this, extend from the centered locus on $a$ sites by subtracting the mean. Products of positive-degree polarized power sums span the symmetric polynomials, together with the constant. Indeed products of sums over single labels yield the sums over distinct labels by subtracting contributions with repeated indices inductively. Use the same power-sum expression on $b$ centered inputs, and appending zeros recovers the original value. The degree-wise restriction is equivariant for changes of letters, so semisimplicity gives surjectivity on highest vectors of the prescribed type.

Put $K=\ker\pi$. The assertion follows from
\[
                           K+F_{b,a}=U_b,                          \tag{2}
\]
since $\dim F_{b,a}\ge\dim U_a\ge\dim F_{a,b}$ in that case.

## 2. Two tests on a tensor product

Let $\Omega$ be the set of $b$ site labels, $V$ the sum-zero subspace of $\mathbb C^\Omega$, and $v_i=e_i-\mathbf1/b$. Write
\[
   v_I=\bigwedge_{i\in I} v_i,\qquad
   \Delta_A=\bigwedge_{i\in A\setminus\{z\}} (e_i-e_z),\quad z\in A .
\]
Fix orders in each exterior power. Reordering and changing the base point in the latter expression affect only the sign. For a column of height $c$ the respective index sets have sizes $c$ and $c+1$.

There is a surjection from $\bigotimes_{j=1}^w\bigwedge^{c_j}V$ to $U_b$. Evaluate each wedge against the first $c_j$ rows of the letter matrix, take the product and average over permutations of sites. Before averaging the map is the projection onto type $\rho$ in the site variables by Cauchy decomposition. In detail the product is highest in the letters, the map is equivariant for $\mathrm{GL}(V)$, and a product of initial minors is nonzero, so the image in the irreducible Schur module is the entire module. Averaging projects onto its invariants.

If (2) fails, the pullback of a nonzero functional on the quotient gives a nonzero multilinear functional $G$ on these wedges, with two vanishing tests.
\[
\begin{array}{ll}
 G((v_{I_j})_j)=0 &\text{if }|\bigcup_j I_j|\ge a+1,\\
 G((\Delta_{A_j})_j)=0 &\text{if every label is omitted by at least }k
                                    \text{ of the sets }A_j .
\end{array}                                                       \tag{3}
\]
For the first test, every permutation of the product has a zero column on the centered input with $b-a$ appended zeros. For the second test the differences are unchanged by centering, and each determinant has degree at most one in each participating site. A site used at most $w-k=a$ times satisfies the cap, including after averaging. These implications are used only in the stated direction. In particular the other arguments in either test may be arbitrary if a specified collection already forces vanishing, since site wedges and difference wedges separately span.

## 3. Concentrating the labels

Choose a tuple of site wedges with nonzero $G$ maximizing the union $U=\bigcup_j I_j$. Write $u=|U|$, so $H\le u\le a$. Fix the first column. For each member of $U$ outside that column, fix one more column containing it, skipping duplicates. This fixes at most $u-H+1$ columns and their union is $U$. In every remaining column an argument containing a $v_i$ with $i\notin U$ gives zero for arbitrary values of the other remaining arguments. Indeed this follows first for site wedges by maximality and then by linearity. Hence the remaining functional factors through the exterior powers of the quotient
\[
     V/\langle v_i:i\notin U\rangle
         \simeq \{x\in\mathbb C^U:\textstyle\sum_{i\in U} x_i=0\}.
\]
Explicitly $v_i\mapsto u_i=e_i-\mathbf1_U/u$ for $i\in U$, with all other $v_i$ sent to zero. The one relation $\sum_{i\in\Omega}v_i=0$ verifies the identification. The induced functional is nonzero. Thus each remaining height is at most $u-1$.

Of the remaining columns at least
\[
        w-p+1-(u-H)\ge H+k+1-p
\]
have index at least $p$. Select $g=H+k+1-p$ of these columns. Fix all other remaining inputs to values giving a nonzero functional $R$ on the selected slots. Their heights are at most $h=c_p$. Condition (1) says $g\ge k(h+2)$.

The second test of (3) applies to the selected slots alone whenever their difference sets omit each label at least $k$ times. For a set $I\subset U$ and $z\notin U$ the wedge with arguments $e_i-e_z$, $i\in I$, projects to $u_I$. For $z\in U$ the analogous wedge projects to $\bigwedge_{i\in I}(u_i-u_z)$.

## 4. The counting lemma

We now derive a contradiction for any nonzero $R$ with the properties just obtained. Among all tuples of coordinate wedges $u_{I_j}$ with nonzero value choose one maximizing
\[
              \sum_{i\in U}\min(k,d_i),\qquad
                 d_i=\#\{j:i\notin I_j\}.
\]
Such a tuple exists since coordinate wedges span. Each set has at most $h$ members. Call a label critical if $d_i\le k$. It occurs in at least $g-k$ sets. Consequently there are at most $gh/(g-k)$ critical labels.

Suppose some $d_i<k$. Each set then omits a critical label. In fact this is true for sets omitting $i$ itself. In any set containing $i$, expand $u_i$ as $-\sum_{t\ne i}u_t$. The only possible nonzero terms replace $i$ by a formerly omitted $t$. If all these omitted labels have $d_t>k$, each such replacement increases the displayed objective by one. This would give zero for the original tuple, a contradiction. Hence the total number of omissions of critical labels is at least $g$, whereas it is at most $kgh/(g-k)<g$. Thus every $d_i\ge k$.

If there are at least two outside labels, take each as a base point on a separate set of $k$ slots and assign the rest either of them. There are at least $2k$ slots. Each label in $\Omega$ is now omitted at least $k$ times, but the projected arguments are exactly the chosen coordinate wedges. This contradicts (3).

If there is only one outside label, we need $k$ of the $g$ slots to use an inside base point. We change these slots one after another, always preserving nonvanishing and at least $k$ omissions of every inside label. Suppose $j<k$ slots have been changed. Count membership using $I$ in an unchanged slot and $I\cup\{z\}$ in a changed slot, where $z$ was its new base point. Total membership is at most $gh+j$. Consequently the number of slots omitting at least one currently critical label is at most
\[
              \frac{k(gh+j)}{g-k}<g-j .                          \tag{4}
\]
For the strict inequality it suffices to take $j=k-1$, when the difference after clearing denominators is $g(g-kh-2k+1)>0$. There is therefore an unchanged slot $I$ all of whose omitted labels have at least $k+1$ omissions. For this slot use
\[
                 u_I=\frac1u\sum_{z\in U}
                                \bigwedge_{i\in I}(u_i-u_z).
\]
Indeed the wedge is affine in $u_z$ and the $u_z$ sum to zero. Some summand preserves a nonzero value. Its $z$ is outside $I$ because otherwise the wedge is zero. This is a legal change, as the additional label still has at least $k$ omissions. After $k$ changes use the outside base point on every unchanged slot. All labels satisfy the second test, and the value is nonzero. This final contradiction proves (2) and Theorem 1.

## 5. Variable heights

The proof also gives a test using a sum of heights. Let $R_0=H+k-1$, and take any $g$ with $2k\le g\le R_0$. Write
\[
                     C_g=\sum_{i=R_0-g+2}^{R_0+1} c_i .
\]
**Theorem 2.** The conclusion of Theorem 1 holds if
\[
     k C_g<g(g-2k+1)
     \quad\text{or, when } b\ge a+2,\quad k C_g<g(g-k).             \tag{5}
\]
Indeed after fixing the first column and at most $u-H$ others there are at least $R_0$ remaining. The heights of any $R_0$ of them in decreasing order are bounded term by term by $c_2,\ldots,c_{R_0+1}$. Use the $g$ smallest of these $R_0$. Replace $gh$ everywhere in Section 4 by $C_g$. The first bound in (5) is precisely what gives (4) at $j=k-1$, and both bounds suffice for the initial count. For $b\ge a+2$ no inside base point is necessary.

## 6. A restriction on possible counterexamples

Set
\[
          B=\sum_{i=a+1}^{a+k}(1+c_i),\qquad h_*=c_{a+1}.
\]
In particular $2k\le B\le k(h_*+1)$. The earlier criterion in Theorem 2 of the [second-width draft](../second-width/main.tex) gives surjectivity when $c_B\ge B+1$, with heights beyond $w$ interpreted as zero. To make the dependency explicit, a proof of that criterion is included below.

**Corollary.** Every counterexample to ordinary Foulkes with $w=a+k$, $k\ge1$, satisfies
\[
 \begin{split}
      H&\le (k+1)B+k-2
         \le k(k+1)(h_*+1)+k-2,\\
      k\sum_{i=2}^{H+k} c_i &\ge (H+k-1)(H-k)
                                     \qquad (H\ge k+1).          \tag{6}
 \end{split}
\]
If $b\ge a+2$, the first bound improves to $(k+1)B-1$ and the right side of the second becomes $(H+k-1)(H-1)$.

Indeed a counterexample must have $c_B\le B$. If $B\le w$, failure of (1) at $p=B$ gives the first bound. For $b\ge a+2$, $H\ge B+k c_B$ would give (5) with $g=H+k+1-B\ge2k$ instead. The case $B>w$ follows immediately from $H\le a-1$. For the second bound take $g=R_0$ in (5). Here $h_*$ counts the rows of $\rho$ longer than $a$. The derivation controls the height of the whole tail even if only one column is very tall.

For example, if the second row is $a+2$, the third row is $a+1$ and the fourth row is at most $a$, then $B=5$ and (6) forces $H\le15$ in any counterexample. If the second and third are both $a+2$ and the fourth is at most $a$, then $B=6$ forces $H\le18$. No upper bound on the remaining row lengths below that fourth row is needed beyond dominance.

### The other counting direction

Here is a proof using the same notation as (3). Suppose $c_B\ge B+1$ and there is a nonzero $G$ satisfying (3). In particular $B\le a-2$. On nonzero tuples of difference wedges minimize $\sum_i(k-d_i)_+$ where $d_i$ counts how many sets omit $i$ over all slots. The minimum is positive. Freeze the $k$ shortest slots first. On these alone the sum of deficits is exactly $B$ by counting memberships. Freeze more slots of the chosen tuple until all the counts $\min(k,d_i)$ are realized. Each extra slot can be chosen to improve at least one count. This takes at most $r=k+B-1$ slots in all. Write $s$ for the actual number of free slots, so $s\ge a-B+1\ge3$. A slot of height at least $B+1$ remains free since none of the $k$ shortest has that height and there were at least $B$ such slots.

Let $S_0$ be the labels whose omission counts are below $k$, $q=|S_0|\ge1$. Every free difference set contains $S_0$, so $S_0$ is proper. In any free slot a difference set missing any $i\in S_0$ forces vanishing regardless of all other free arguments by minimality. Those differences span the exterior power of $\ker l_i\subset V$ for $l_i(x)=x_i$. These $q$ covectors are independent. In a basis adapted to them only wedges containing all $q$ dual directions can survive. Thus in every free slot the functional factors through contraction by $\bigwedge_{i\in S_0}l_i$, yielding a nonzero functional on the exterior powers of the sum-zero space on $O=\Omega\setminus S_0$ of degrees $c-q$ in slots of height $c$.

An input $v_{S'}\wedge v_D$ with $S'\subset S_0$ of size $q-1$ and $D\subset O$ of size $c+1-q$ contracts to a nonzero scalar times $\Delta_D$. Indeed subtract one of the outside vectors from all others. The $q$ evaluation columns needed for the contraction consist of $q-1$ coordinate columns and one constant column of value $-1/b$. Take a nonzero tuple of contracted difference sets $D$ maximizing its union. For $q\ge2$ choose different omissions in two of the $S'$ so that $S_0$ is covered. The first test of (3) bounds the outside union by $a-q$ in that case, and by $a$ for $q=1$.

If an outside point is unused, each $D$ has a label in no other set. Otherwise expand $\Delta_D$ with that unused point as new base, giving a sum over replacements of one member by that point. For a set without a private label every replacement strictly increases the union. If the outside union is full it is necessary that $q=1$ and $|O|=a$. In this case let $S_0=\{z\}$. For an outside set $J$ of size $c-1$ the input $v_z\wedge v_J$ contracts to a nonzero multiple of the wedge of $e_i-\mathbf1_O/|O|$ for $i\in J$ by projection along $v_z$. Expand a $\Delta_D$ with no private label into these coordinate wedges with one member deleted. All other slots still cover $O$, so including $z$ forces every summand to vanish by (3). Thus every set has a private label here too.

The set of the remaining tall column and the $s-1$ private labels of the other slots require at least $(B+2-q)+(s-1)\ge a+2-q$ outside labels. This contradicts the bound $a-q$ for $q\ge2$ and $a$ for $q=1$. This proves the criterion used in (6).

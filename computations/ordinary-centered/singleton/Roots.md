# A singleton and odd exterior powers

This note gives the strict inequality used in the [ordinary comparison](Proof.md). Let $U$ have dimension $k\ge5$. Write a unit vector as
$$
                v=\bigoplus_{i=1,3,5,\ldots\le k} v_i,\qquad
                        v_i\in\bigwedge^i U .
$$
One can tensor each summand with a fixed unit vector in a separate auxiliary space. Assume $v_1\ne0$ and that the unnormalized row moment $N$ satisfies $0<N<I$. Thus the expectation of each unit line projection in the exterior action lies strictly between zero and one. In any orthonormal basis every position occurs in some supported set and is absent from another.

Let $K_0$ be a connected compact stabilizer of the resulting vector with scalar auxiliary action in each size and injective Lie algebra projection to the row algebra. Consider a maximal torus and a Hermitian direction in it. Assume that on a subset $A$ the direction has value
$$
                        w(A)=b_*+\sum_{j\in A} x_j
$$
with differences $x_i-x_j$ on the row matrix units $E_{ij}$. Supported subsets have value zero. Let $D_1$ count negative singletons, $D_+$ negative subsets of odd size at least three, and $n$ the number of strictly negative roots of $K_0$.

**Lemma.** If $D_1+D_+>0$, then
$$
                           n<D_1+3D_+ .                                  \tag{R}
$$
The direction, values and roots here are infinitesimal. A root means a character of the entire maximal torus.

## 1. The line and its complement

Choose a unitary torus eigenbasis starting with the line of $v_1$, denoting this position by $q$. The line and its orthogonal complement are invariant under $K_0$. Diagonalize the compression of $N$ to the complement within the torus weight spaces. This is possible since $N$ commutes with the stabilizer. The entries of $N$ between the line and its complement may be nonzero.

Every root matrix and its adjoint have zero auxiliary action. Their row matrices have zero row and column at $q$, since the line is invariant and carries a character. In particular the root calculation uses only the compression just diagonalized.

Group positions into classes of identical membership in all supported subsets. The position $q$ is its own class. For any other class $C$ let $e_C$ count unordered pairs with unequal values in $C$. A subset splits $C$ if its intersection with $C$ is nonempty and proper.

We count each negative root by one of the following rules.

* If some contributing entry $E_{ij}$ of its row matrix $B$ acts nontrivially on the vector, take a nonzero coordinate in $E_{ij}v$. It is obtained by replacing $j$ by $i$ in a supported set of size at least three. This negative subset accounts for at most one root, since its full torus character is fixed, including the auxiliary character, and root spaces have dimension one.
* Otherwise membership of $j$ implies membership of $i$ for every contributing entry. Indeed, replacement on sets containing $j$ and omitting $i$ is injective. Since $B$ and $B^*$ kill the vector, taking the expectation of their commutator gives
$$
                  0=\sum_{ij}|B_{ij}|^2(N_{ii}-N_{jj}).
$$
Each difference is nonnegative by the membership implication. Equality forces identical membership on every contributing pair. Such a pair specifies the negative orientation and the root, so these roots number at most $\sum_C e_C$.

## 2. Counting unequal pairs

For every $C$ with $e_C>0$ write $u=|C|\ge2$. We construct negative subsets of odd size at least three, splitting $C$ and at most one other class. We distribute $e_C$ units over them. The following counts are for one class at a time.

**Equal or increasing size.** Suppose there are supported sets $P,Q$ containing and omitting $C$, respectively, of sizes $3\le |P|\le |Q|$. For $i\in C$ and $s\in Q\setminus P$ with unequal values exchange $i$ for $s$ in $P$ if $x_i>x_s$, or $s$ for $i$ in $Q$ if $x_i<x_s$. Each output is negative. For $u=2$ even one such output suffices and exists. Use one unit there. For $u\ge3$ all outputs are distinct, since the two procedures retain respectively $u-1$ and one members. If $M$ is the largest multiplicity of a single value in $C$, their number is at least
$$
                  u(u-M)> M(u-M)+\binom{u-M}2\ge e_C .
$$
Indeed $|Q\setminus P|\ge u$. Distribute the units equally, using strictly less than one per output.

**A containing set of size at least five.** In the absence of the previous choice take such a supported $P$ containing $C$. We can always use $Q=\{q\}$ omitting $C$.

If $u=2$ write $C=\{i,j\}$ with $x_i<x_j$. Take $s\in P\setminus(C\cup Q)$. Delete $j,s$ from $P$ or add $i,s$ to $Q$. The changes sum to $x_i-x_j<0$. Use one negative output, with one unit.

If $u\ge3$, delete positive-sum pairs of $C$ from $P$ and add negative-sum pairs to $Q$. These operations split only $C$. The outputs are distinct unless $u=4$ and $P=Q\cup C$. We may avoid that configuration. Indeed for a class of four every containing support has size at least five. If there is a different containing support use it with the singleton. Otherwise take a support omitting $q$, which exists by variation. It has size at least three, omits $C$ and can serve as the new $Q$. Now $P\ne Q\cup C$.

If $A$ counts pairs in $C$ of nonzero sum, then $e_C\le2A$ by the [absolute-value grouping inequality](../consecutive-window/Geometry.md#2-a-sharper-charge-at-the-smallest-size). Distribute equally, at most two units on each of these outputs.

**Only containing triples.** If no preceding choice works, every containing support is a triple and every support of size at least three contains $C$. Thus the whole part above degree one is a single alternating three-vector with at least two common factors. It is decomposable, since wedging the two factors with one vector gives the whole three-vector. Its row moment has rank at most three. Adding the singleton gives rank at most four, contradicting $N>0$ at $k\ge5$.

## 3. Strictness

Every output used in the count for classes splits the class being counted. A subset splitting only one class receives at most two units from classes. A subset splitting two classes receives at most one from each. A detected root adds at most one unit. We have proved $n\le3D_+$.

If $D_1>0$, (R) already follows. Otherwise every $x_j\ge x_q$ because $w(\{q\})=0$. Take a supported set $P$ omitting $q$. If some $j\in P$ has $x_j>x_q$, replace $j$ by $q$. This gives a negative set splitting at most one class. We check directly that it cannot receive the full three units.

* When the set splits no class, it gets at most the one detected root. If it splits a class of size two, it gets at most one further unit.
* If it splits a class of size at least three, it retains all but one member of this class. It cannot be an internal pair deletion. To be an internal pair addition the class must have size three. For size three the procedure uses $Q=\{q\}$, so the output would be $q$ together with two members of that class. A one-entry replacement producing this triple from a support must start at the entire class, since it cannot start with no member. It must insert $q$, which root matrices never do. Thus the output receives at most the two class units.

Finally, if every position of $P$ has value $x_q$, then $0=w(P)-w(\{q\})=(|P|-1)x_q$. This gives $x_q=0$ and $b_*=0$. All values are now nonnegative, contrary to $D_1+D_+>0$. There is therefore a negative set with fewer than three units, proving (R). $\square$

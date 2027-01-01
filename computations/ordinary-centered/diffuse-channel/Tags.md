# The additional letters and the dimension gain

Continue from [the single-letter construction](Operators.md), using the capped input convention at the end of that supplement. All monomial vectors below are normalized. Use $X^+,y,Z,W$ and the scales of the [main proof](Proof.md#2-the-space-with-extra-letters).

## 1. Distributing the new degree among $g$ letters

The $z$ powers available at every site after the two isometries belong to a set containing $0,1,4,6$ and odd numbers at least nine, with maximum $O(h+1)$. Its only adjacent powers are $0,1$. Replace each normalized $z$ power of degree $q$ by a unit vector $\phi_q$ of degree $g-1+q$ on the new alphabet. This adds $g-1$ to the signed difference at every site. For $g=1$ use the identity. For $g\ge2$, writing $e_i$ for unit exponent vectors, take
$$
 \begin{split}
   \phi_0 &= |(g-1)e_g\rangle,\qquad
   \phi_q=|(g-1+q)e_g\rangle\quad(q>1),\\
   \phi_1 &= \sum_{i=1}^g\sqrt{(1+\delta_i)/g}\ |g e_i\rangle,\\
   \delta_i&=\frac{(1-1/g)D}{a-D}\quad (i<g),\qquad
   \delta_g=-(g-1)\delta_1 .
 \end{split}                                                        \tag{1}
$$
All numbers $1+\delta_i$ are positive eventually since $g=a^{o(1)}$ and $D\le a^{.90+o(1)}$. They sum to $g$. The images of different $q$'s have different total degrees, so this is an isometry with disjoint monomial supports.

On the event (8) of [Operators](Operators.md#4-weight-and-occupation-counts), with errors there taken smaller than $D/g^3$ by the same power slack, the occupation counts of the new letters have means
$$
                  a-D/g+o(D/g)
$$
conditional on the input monomial. Indeed, if $a-D$ sites have exponent one and $D$ sites exponent zero, the first $g-1$ means are $(a-D)(1+\delta_i)=a-D/g$. The last one is the same by the sum. Exceptional sites perturb this calculation by $o(D/g)$. The sum of the single-site variances for each new count is at most $ag^2$. Chebyshev and a union bound give
$$
                        w(z_i)=a-D/g+o(D/g)                            \tag{2}
$$
simultaneously with probability $1-o(1)$. The case $g=1$ follows directly from the preceding supplement.

An off-diagonal row operator between two new letters has zero single-site compression, since $\phi_q$ is homogeneous and no two monomials in the same $\phi_q$ are joined by one transfer. The compression of multiplication by $z_i$ on the allowed powers is zero except from $q=0$ to $q=1$ at $i=g$, where the coefficient is $\sqrt{1+\delta_g}$ for $g\ge2$. For $g=1$ it is one. Thus after compression the new raises from the old deficit letters have at most a bounded multiple of the squared norm for the single original $z$ raise. To see this use the adjoint of the single-site replacement in (1) of Operators. The old $z$ raise in that estimate may first be projected back onto the allowed powers, decreasing its norm. The discarded single-site contributions sum to at most $a^{1+o(1)}$ since the new degrees are $O(h+g)$, the old total size is at most $a^{1+o(1)}$, and the number of leading rows is subpower. The reverse internal raises use the commutator identity. Operations on the excess side are unchanged. This proves the required bounds before the dimension gain.

## 2. A family of distinguishable sites

Let $s=\lfloor a^{.58}\rfloor$, $L=\lceil a^{.004}\rceil$, $R=\lfloor a^{.003}\rfloor$. A label consists of a vector of shifts on the first 500 old $X$ letters. Use 250 pairs
$$
                     (L i,L(R-i)),\qquad 0\le i\le R .
$$
Each label has total shift $E=250LR=O(a^{.007})$. Two distinct labels differ by at least $L$ in some coordinate. Every old $X$ exponent is at most $B$ at this stage, so the shift is read without ambiguity even after one further row operation. There are $(R+1)^{250}\ge a^{.75}$ labels.

Choose any $s$ different labels and assign them in a fixed order to the first $s$ sites. Use the following auxiliary isometry at each chosen site. For a label $v$, add $v$ to the old $X$ exponents. In the first new letter $z_1$ add one of the two exponents $q_0,q_0+Q$, where $q_0=\lceil a^{.009}\rceil$, $Q=\lceil a^{.001}\rceil$. Add the same exponent plus $E$ to $y$. These changes preserve the signed degree. Use the amplitudes
$$
             2^{-1/2}\exp(\mathrm i\psi_\pm(l))
$$
at $y$ exponent $l$, choosing the consecutive phase differences by the triangle rule (5) of Operators with the new shifts $E+q_0,E+q_0+Q$.

The maximum prior new-letter occupation is $O(h+g)$, so the two output ranges are disjoint even after changes of one unit. The two lengths in the phase rule now differ by at most
$$
        \frac{Q}{2\sqrt{E+q_0}}=o(1),
$$
so the same triangle construction works for every $l\ge1$. This defines the isometry. Its compression of $\partial_y$ is exactly $\partial_y$, since within each branch the input exponent $l$ can be read and the phases were chosen for that equality. The discarded squared norm of a $y$ derivative is the diagonal constant $E+q_0+Q/2$.

## 3. Character projection and estimates

Project the result to the required permutation character on all $a$ sites. The unlabelled sites already have that character. The placements of the $s$ distinct labels are orthogonal by their ranges in the $X$ coordinates and in $z_1$. Therefore after normalization the projection is an isometry on the input space. In detail the projection is a signed sum over the $a!/(a-s)!$ injections of these labels into sites, with equal amplitudes up to the permutation signs. Normalize the amplitude magnitude to the inverse square root of this number. Different sets of labels also have orthogonal ranges. All these separations persist for images under a single root operator by the margins above. Consequently estimates established for one placement apply to every vector of the full direct sum, including superpositions across the families.

This gives at least
$$
                 \binom{(R+1)^{250}}s\ge \exp(a^{.58})
$$
copies of the original dimension. At each affected letter all weight changes are at most $O(sa^{.009})$ in total. Equations (2) and (8) of Operators give (5) and (7) in the main proof with slack after these changes. The maps have acted on no low variable or earlier excess letter, and the initial cap depends only on $X,y$. All exact highest and low contraction requirements in the main proof follow.

We finish the norm estimates. On the input before assigning labels, the expected total of any collection of letter degrees at the selected sites is exactly $s/a$ times its global expected total by permutation symmetry, hence at most $a^{.58+o(1)}$. For $M_{Y_{<j},\{y\}}$, compression gives the old operators exactly. The discarded terms in (1) of Operators have total squared norm at most
$$
          O(a^{.009})\left((j-1)s+\frac{s}{a}\sum_{i<j}\nu_i\right)
                               \le a^{.592+o(1)}=o(D).
$$
This proves the last bound of (6).

For the other two bounds in (6), the terms in the sum over unlabelled sites are unchanged under the isometry. Compare the full operator with its old value by adding the norms of both the old and the new sums over just the $s$ labelled sites. For internal leading deficit pairs, single-site occupations before and after the isometry are $O(a^{.009})$. Hence the squared norm of the sum over the labelled sites, summed over these ordered pairs, is at most $O((h+g)^2s^2a^{.018})$. For the two high-low estimates, Cauchy–Schwarz for the $s$ terms and the single-site derivative norms give a bound
$$
                O((h+g+1)s\,a^{.009})\,
                          \frac{s}{a}(|\omega|+|\nu|)
                       \le a^{1.169+o(1)} .
$$
Indeed the sum over the low indices on one site costs exactly the low degree there, and all the relevant high occupations including $y$ are bounded by $O(a^{.009})$. These bounds suffice together with (7) of Operators and the first step of this supplement. Thus (6) holds, completing the two constructions. $\square$

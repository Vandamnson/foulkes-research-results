# Internal review of the adjacent comparison

These are checks by separate Codex agents and the integrating pass. The argument is a research draft. No external referee, proof assistant or independent human review is claimed.

## What changed

* The first-row substitution initially suggested for a Cartan projection can fail the lower highest equations. The proof in Section 3 uses restriction on labelled tensor positions instead. The skew row gives a unique path and the nonzero extraction is tested on the entire Specht space. Section 5 treats the case $j=1$ separately because a repeated position in a single site then gives no contradiction.
* In Section 2 the tests prescribe all patterns including zero tags. They are defined on $L$ of dimension $l$, also when $\gamma_1=l$. Passing first to dimension $l-1$ would lose the possible last row. The disjoint tests on $L\oplus W$ determine the multiplication before fixing the marked letter.
* In Section 4 the bound on the second row follows from horizontal Pieri on the $s$ rows of the other factor. The forbidden hook is excluded after obtaining $w\ge2$. The proof using a common letter first rules out $d=s$ without assuming that inequality on $w$. Under (A) the smallest possible $w$ here is $s$, which is enough. The alternative under (B) uses the two-row argument only at odd height.
* The primitive requires all the replacement equations. A solution in the unrestricted contraction complex would not suffice. Separate reviews checked the determinant part of the Lie cochains, the free terms, the terminal quotient as a module, the shift $-b_0-1$, and the line weight after sorting. For the last step the equation $D_r B_r G_p=(p-1)G_p$ uses the fact that exactly one $r$ occurs and that its site is small. Highest projection is on the first $q-1$ letters after the calculation with $Y$.
* The two-letter argument requires $\lambda_{a-1}\ge2$. Section 8 states explicitly why the single-letter primitive by itself does not resolve the remaining case. No claimed extension with two last parts one is used.

## Scope of the checks

The [reproduction notes](README.md) give the exact commands and scope of each test. The tests check independent finite consequences and intermediate identities. The earlier results linked in the proof, and the external parabolic cohomology and Bott formulas in Section 7, remain inputs to the proof. This review does not reprove all of those inputs. The ordinary Foulkes conjecture is unresolved in this work.

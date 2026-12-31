# Internal review

31 December 2026. Codex derivations, separate agent reviews and finite checks. Independent mathematical review and formal verification are pending.

## Points checked

* The slot Cauchy argument uses the permutation character on the balanced weight. The twist by $\det^q$ changes the sign rule, and deleting a full odd column changes the parity twice. Sorting can create new zero and forced coordinates. The constant-price case after sorting needs the restoration argument in Section 2.
* In Section 3 of the complement proof, two parity comparisons in the working draft had the wrong integer equality. Both now use $q+t+1=b+2t+1\equiv b+1\pmod 2$. The collision argument uses only parity. The single-lower-letter case needs actual positive source and the sign restriction on matched contents.
* In Section 4 the marking may be chosen separately for the two local changes. The one-interval edge case is treated separately. The last section with the purely odd alphabet recovers only that original alphabet under complementation. The original mixed proof is separate.
* For the original alphabet, equality at the last possible price uses a bijection at a **fixed** first odd exponent. Linearly independent leading characters are needed to turn this into coefficient equality. The estimate for the remaining tail uses the strict cost increase for positive-degree proper successors.
* The embedding was also derived using a column expansion of the Schur character. The proof here uses the two largest prices. Cancellation at the largest price must hold on every diagram of height $a$ in the alphabet. At price one lower, contributions from taller diagrams would have to drop the first odd exponent, at cost at least $2k$. The pure powers give a single multiset after replacing one of them. The reduction in Section 4 uses the exterior convention of equation (2.1) and the unary hardness in Theorems 3.1 and 3.2 of [Fischer and Ikenmeyer](https://arxiv.org/pdf/2002.00788#page=4).

The finite comparisons in [the README](README.md) exercise both parities, both types of original exceptional faces and the coefficient shift. They cannot certify the general construction. The result does not propagate a signed difference from a smaller pair and excludes only the indicated linear-face mechanism.

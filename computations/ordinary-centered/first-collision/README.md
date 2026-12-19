# The first new derivative kernel and two cap corrections

[Transfer with any number of free slots](Transfer.md) · [Two degree limits](Corrections.md) · [Double polarization](Double.md)

18 December 2026. Research notes developed with OpenAI Codex. Internal review and reproducible calculations are included. Independent mathematical review and formal verification are pending.

The [preceding manuscript](../triple-degree/README.md) proposes ordinary comparison through $3a$ boxes below the first row. This note explains one obstruction to continuing the argument. It does not claim the comparison through $3a+1$.

## Results and limits

* For $p\ge3$ centered sites, a donor of degree $p+k$ leaves $k$ slots after one transfer to each site. The kernel is zero below transverse degree $k+1$. In that degree its only possible tail is a single row of size $k+1$. The multiplicity in coefficient degree $D$ counts partitions of $D-p(k+1)$ with parts from 2 to $p$. In all transverse degrees the polynomial kernel admits an exact test by divisibility at one site.
* At the adjacent comparison the first simultaneous violations of the degree caps cancel in the difference at $L=3a+1$. The next degree has an explicit residual correction. At the first of these degrees the new derivative copy is $(3a-1,2)$ in the tail alphabet.
* The symmetric double map with excess $n-2$ is handled by keeping two generators in the exceptional cases. It requires three finite determinants. This removes one obstruction to the next degree, leaving the extra kernel and other comparison questions.

## Review

The divisibility argument takes place in the full centered polynomial ring before passing to permutation invariants. Each scalar coordinate is a prime, and no two are associates since there are at least three sites. When taking the leading pole in the first affected weight the remaining coefficient is independent of all transverse site coordinates. This independence need not hold at higher weights, where the entire system of contractions is retained. The first possible kernel in the earlier derivative problem occurs one degree after the endpoint used by the preceding paper.

The cap expansion treats zero remaining positions by $I_0=W$, keeping the Weyl denominator. It is used only at legal padded shapes. The separate increment calculation is checked only where the diagonal is also legal. For the last double blocks the one-generator columns and the two-generator columns must be independent together. Allowing the two different cubic generators to coincide does not remove a column, since their symmetric square includes diagonal monomials.

## Reproduction

From this directory, use Python 3.10 or newer with assertions enabled. The last two programs also use a C++17 compiler on macOS or Linux. The sibling directories from this repository are required.

~~~sh
python3 -B slots.py
python3 -B corrections.py
python3 -B witness.py
python3 -B blocks_test.py
~~~

| Program | Recorded evidence |
|---|---|
| [slots.py](slots.py) | [48 integer polarizations](slots.txt) with two transverse letters, $3\le p\le8$ and $0\le k\le3$. The scalar coefficient counts are compared with consecutive degrees of the uncentered ring. |
| [corrections.py](corrections.py) | [1,698 adjacent differences](corrections.txt) by ordinary Newton weights and centered characters, including 1,689 checks of both individual increments. |
| [witness.py](witness.py) | [54 integer tests and twelve binary weights](witness.txt) with a one-dimensional defect in each sampled binary weight at $D=2p$. The same ranks were obtained with Python and C++ elimination. |
| [blocks_test.py](blocks_test.py) | [Three square determinants](blocks_test.txt) by [integer elimination](determinant.cpp) modulo 65,521. The last matrix has size 4,213. A nonzero modular determinant certifies injectivity of the corresponding rational weight matrix. |

The individual samples illustrate the formulas. The three determinants are finite steps of the double polarization argument.

# Internal review

Self-review of [the injection](Proof.md) and [the separation argument](Test.md). Independent mathematical review and formal verification remain pending. The asymptotic conclusion uses the earlier five-column reduction. The effective injection uses the signed model, skew decomposition and binary separation directly.

## Alphabet and degree conventions

The transposed row size $q$ can be larger than five. The volume and contraction product use all $q$ positions and cancel on the row action. The site parity depends on the size, including when the volume is odd. The target has one extra zero row in its deficit list, and the core highest label is obtained by prefixing $p$ to the old list. The new core is put first in the chosen order for highest vectors.

A single old site can receive only one $Y$ derivative. If $h$ old sites are hit, the added site finishes at size $h$. A surviving singleton from the added site would require $h=1$, so is excluded on the output with four singletons. All four are from old size-two sites. They can be extracted using the first five row positions even though contractions in all later positions are still needed. For the marked term the later contractions all act on the added site.

## Nonvanishing and symmetrization

The proof makes two different projections on old inputs. Selecting full site sizes is equivariant under the old core and row groups. Selecting counts of exceptional generators only needs to preserve the first five row positions as a group. The latter selection is used to prove a nonzero differential. We then retain the full old core tensor for the highest test. In particular a vector with some of the $W$ letters fixed at specified sites need not itself have highest core type.

Terms of the same size can be permuted before reading a coefficient. The argument first embeds the relevant symmetric and exterior powers into ordered tensor powers. In the marked term the four-position factor subsequently averaged into the size-four block has even parity. The original size-four block is already symmetric. Fixing the marked position therefore retains the nonzero row tensor up to a common nonzero factor. A test on the ordered tensor powers need not have any permutation symmetry. Its nonzero pairing witnesses survival of the symmetric or exterior input because the embedding commutes with the core projection.

The assigned linear positions are distinct and have no old core degree. On every cubic placement they must all carry $Y$. A different term in an enlarged determinant cannot be repaired on those positions by the residual binary test, which has degree zero there. In a larger pure-power placement the size-$h$ slot requires $h-2$ such positions to carry no $Y$, but only $h-4$ are available in the entire output after omitting the singleton slots. This works for arbitrary coefficients at the other sites.

## Reproducible evidence

The signed expansion checks every degree-four input at dimensions five and six and samples higher dimensions with fixed seeds. The determinant calculation checks explicit products including three old core letters. The budget check permits formal aggregate data beyond those arising from actual vectors. It tests binary eigenvalues once for each resulting parameter triple. The small ordinary examples are outside the effective threshold. They exercise the signed-model inputs via a separate character identity. They do not test the asymptotic onset or prove injectivity on arbitrary source spaces.

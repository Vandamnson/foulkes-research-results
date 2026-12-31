# Internal review

31 December 2026. Separate Codex derivations and finite tests. Independent mathematical review and formal verification are pending.

1. The column extraction has sign $(-1)^i$ and a factor $h_i(1,W)$. Only the within-block Weyl factors have nonconstant terms of zero cost. We checked the count of unmarked slots at $i=N+1$, where no unmarked slot is needed.
2. The two minimal costs coincide when $s=L-1$. The missing high degree eliminates precisely the pure power at that price. If the next letter costs more than $L-1$, the binary equality is needed before increasing the price. At the opposite edge $s=1$, the higher column terms survive, giving the hook after cancellation.
3. To see why the proposed block constituents give partitions, use symmetry of the signed difference before multiplying by the two Weyl factors. At the first nonzero layer an inversion between different block prices would give a strictly cheaper nonzero term. Downward closure bounds the number of used variables. The total size bound verifies dominance of the first row.
4. The extra letters of the padding argument each supply just one forced monomial. With $j=0$ the last selected cost can be strictly below $2k$, but stays strictly between one and $L-1$. The number $N$ alters the unmarked count. The endpoint is therefore $N+1$ steps from the starting shape. Persistence of a difference does not imply persistence of both individual multiplicities.
5. The strictness reductions use a fixed polynomial enlargement for each fixed exponent. The size bound is for unary inputs. The reductions use the [known exterior hardness theorem](https://arxiv.org/pdf/2002.00788#page=5), with the same convention as the [earlier embedding](../weight-faces/Embedding.md).

The numerical work is described in [the README](README.md). The ordinary alternant does not rely on the mixed alphabet proof. The larger padding checks compute the column expression itself. None of these checks certifies a general theorem.

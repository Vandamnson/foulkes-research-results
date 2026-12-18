# Review guide and reproduction

This is a local, byline-free research checkpoint. The ordinary conjecture remains unresolved in this work.

Read [Degree-profiles.md](Degree-profiles.md). Its two proposed results are independent of the earlier first- and second-width arguments. Only the additional inference about all three-row shapes at second row a+2 uses the earlier second-width comparison for shorter third rows.

## Points for review

1. Check simultaneous independence in (2). The tuple of the first n−r−1 smallest degrees determines a unique remaining constant top block once the total is fixed. The coefficient extraction uses independent parameters for those first sites. It does not assert injectivity for arbitrary combinations of profiles.
2. All sites in a selected profile have positive degree on the centered locus, which places the entire space in the restriction kernel. The target degree cap is imposed back on independent inputs. Formula (1) intentionally subtracts an upper bound for what the cap removes.
3. In the two-row paths each m_j for j ≥ 3 is bounded by 12 and the top degree is at least eight. This ensures the tensor product has enough degree for every selected contraction. The degree-two multiplicity is allowed to be much larger. Its determinant summand adjusts the final difference of the two rows.
4. In B, the reserved degrees are distinct both from one another and from every band degree. Thus the relevant profile character is a product with single complete symmetric functions in these positions. Each reserved site restores one lower box, and every standard tableau gives a different chain. The same tableau factor appears in the upper bound after summing horizontal additions by Pieri. Their top group must remain large enough for the original letter dimension, including those lower rows.
5. No numerical test covers arbitrary ranks. The finite computations in Section 5 are part of the proposed argument for A. The proof of B uses only analytic inequalities and representation-theoretic arguments.

## Reproduction

Use Python 3.9 or newer with assertions enabled. All calculations use the standard library. The packed Newton recurrence is the longest step.

```sh
shasum -a 256 -c SHA256SUMS
python3 -B verify.py
```

The verifier checks all four output files. The direct check in small.py builds monomial counts by a multiset generating series. The centered recurrence in binary.py uses Newton identities. The profile check in profile.py uses truncated polynomial products and Euler's pentagonal recurrence. The last check in audit.py recomputes selected coefficients by cycle averaging, compares two implementations of the finite count, evaluates selected profile bounds in two letters and tests the constants. The series length in characters.py suffices for the supplied tests.

The generated archive does not include the exploratory disjoint-edge rank experiments. They are not used by either argument.

## Open direction

For a general tail, the cost of the added long block and the estimate of the degree-cap loss can both be large. The bound in Section 6 cancels a common tableau factor. Going beyond that regime requires handling larger lower rows without spending one distinct reserved degree per box. A second issue is that dropping the source cap in (1) can already fail for small three-row examples. Any global comparison using that estimate will need another way to handle such cases.


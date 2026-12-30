# Internal review

The two cases with zero or one box in the last row were developed separately and cross-checked by AI workers. The combined argument was read again, the matching and permutation checks were run, and the exceptional dimensions and operators were tested independently as described in the [reproduction guide](README.md). This is an internal review. No independent human review or formal verification is claimed.

* The order $b$ is essential. It makes a zero entry an unused slot. The old coefficients on fewer slots can be identified across different receivers only after checking the total determinant sign.
* The support maximum acts on whole profiles. In Section 4 splitting a double into a double and no singletons preserves support. Splitting into two singletons increases it. These two terms have different coefficients in (3).
* The four-label matching comparisons in Section 5 require four labels. The case of two is treated separately. In Section 6 two further singletons must be available outside the four labels. This explains the separate analyses at widths four and six.
* At width six, equality on opposite edges makes the three pairs interchangeable. The row sums make the resulting quadratic in each column invariant under elementary additions, forcing determinant-squared covariance. The multiplicity bound in Section 7.2 concerns the entire source of this type.
* On the normalized chart each free row is a homogeneous cubic. The triangular grid is an interpolation certificate there, and the normalization uses only semivariances and column homogeneities. The second evaluation of the exchange also covers the case in which a determinant has zero constant term.
* The marked and unmarked formulas differ by one unused position and an old full determinant. In particular (14) has $e-d_i+2$ unused positions. In the odd support case of Section 11 each active label is the distinguished mark with probability $1/s$.
* A nonzero exchange on the kernel alone would be insufficient. The exceptional width-six type has zero image for the original map. The other type uses the earlier [cokernel proof](../adjacent-casimir/Proof.md). These facts justify the exterior product argument.

The results do not classify the kernel below $\lambda_{a-1}=b$.

# Internal review of the free decomposition

This is an internal mathematical and computational review. Independent verification is pending. The argument and the hypotheses are in [Proof.md](Proof.md).

## Two separate vanishing arguments

The shuffle calculation is applied to the full site algebra, including its pure sites. At a fixed transverse type the outer Koszul resolution then gives the projected space. Only after taking this quotient do we use the complex on the product of binary lines. At a given site replacing the last transverse letter by a binary letter acts by zero on this quotient.

In the shuffle calculation $c\ge q-1$ excludes movement of the first binary position. The centered-point argument uses an injection only, so there is no need to homogenize arbitrary centered polynomials at these small degrees. The extra case $q=4,c=2$ uses the length and size of the full diagram and the simultaneous presence of threes, twos and ones.

## Small twists and signs

- At width three, positive cohomology of an individual site at twist one can come only from a triple. At width four one also has quadruples. In both cases the sign in the symmetric site projection changes on first cohomology. The involution in the transverse variables supplies another sign for odd site degrees.
- At width four and twist two a single quadruple leaves an acyclic row. The shorter tail has the same counts of ones and twos and at least one three. At twist zero one needs only the cochain term of degree zero in order to exclude total degree equal to the number of sites.
- For the arbitrary-width family the bound on the number of rows comes from the invariant single sites, followed by Pieri on the other sites. Inequality (8) excludes the entire intermediate range of twists including terms with one or more line factors contributing first cohomology.

## From vanishing to freeness

The symmetric multilinear system is basepoint free, so its sheaf Koszul complex is locally split. The two possible groups of rows in invariant hypercohomology are separated by at least $s$ degrees. A higher differential into the bottom row can reach only its column zero. This forces all positive module Tor to vanish, while the group at twist zero controls the last possible generator degree. Lifting the bottom generators degree by degree gives the actual free decomposition.

## Transfer and limits

For $s\ge6$ and positive twist one the exceptional string lengths in the finite comparison are a subset of $1,3,5$. Central concavity is used through weight six, with a direct check when both Gaussian parameters are small. At $s=5$ the generator coefficient is $U_4+U_2$ and the proof uses the extra factor explicitly. In particular the argument does not assume a positive unweighted term in all small cases.

The [character checks](characters.txt) report each upper cutoff. They are finite tests of the expansion and include adjacent examples. At the adjacent gap positivity of the unweighted twist-one term can fail, as shown at the end of the proof. This leaves the general adjacent comparison for these families open in this draft.

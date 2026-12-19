# An unrestricted rank test using Pieri predecessors

[Argument](Pieri.md) · [Worked example](example.txt) · [Augmentations](augment.txt)

18 December 2026. A research note developed with OpenAI Codex, pending independent mathematical review. The unrestricted Foulkes conjecture remains open.

The construction extracts one transversal column, applies a freely chosen equivariant map in the preceding degree, then multiplies. Each predecessor partition permits its own matrix. The rank formula gives the least possible defect exactly. The proof includes a path procedure which either increases the rank or identifies a subset that certifies optimality. It works for arbitrary tail size. Showing that the optimal defect is always zero remains an open sufficient condition.

A second version only acts between the kernel of the canonical map and the orthogonal complement of its image. At the adjacent step it permits an intersection that would defeat the fixed second routing. The example with two lines in the note illustrates this distinction in linear algebra. The worked Foulkes example has full rank already for the identity.

## Review and reproduction

With Python 3.10 or newer and assertions enabled, run the following from this directory.

~~~sh
python3 -B example.py
python3 -B augment.py
~~~

The first check uses integer elimination and enumerates all 1,024 subsets in a single example. The second reaches the same rank without enumeration. The code checks the actual images in the common target. It uses separate computations for the kernel of the raising operations and the eigenspaces of the cross-transposition operator.

In reviewing the rank argument, the key point is that each block contains every pairing between a row and a column. Diagonal scaling alone would generally fail to give this freedom. The derivative proof of the rank identity uses a constant subspace over the rational function field. In the constructive proof only the final vertex of the shortest augmenting path can leave the image. Nonuniqueness of preimages can affect arrows to starting vertices only. The bounds on shape costs leave a gap between the two thresholds, even in the worked example. No universal rank claim is made.

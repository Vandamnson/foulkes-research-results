# Lean dependencies

The 63 Lean source files under `openai-math/OAI` are the transitive OpenAI module dependencies of the formal snapshot. They are unchanged copies from [openai/math at commit 4eaee875](https://github.com/openai/math/tree/4eaee87548250b2682affda7d05d947c05554bae/lean/OAI/RepresentationTheory/FoulkesHowe), provided under the upstream [Apache 2.0 license](openai-math/LICENSE). The packaging check compared each file against its Git object. [Source digests](../verification/UPSTREAM.sha256) are included.

Lake fetches mathlib at commit `d13f23b723b8a846827a245b89c10fc7d3f11612`. Its transitive package revisions are recorded in [lake-manifest.json](../lake-manifest.json). The project uses Lean 4.34.1.

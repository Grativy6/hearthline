# Which slopes can we keep?

Suppose a proof needs one slope to work at six precision levels. One rank-one datum supplies two readings at each level. The previous count allowed twelve bad residues. Six suffice. Every class one level up drops into the lower module when multiplied by the uniformizer. We used that fact to build one matrix for each pair of levels. Avoid its characteristic roots once and both levels work. [Play with the levels](../../boards/paired-precision.html) · [Pencil proof](https://github.com/Grativy6/riemann-hypothesis/blob/7e38ceb88a014ae0e69aa589734c17f8d1aaaac4/research/paired-precision/paired-precision.md) · [Maintained-source change](https://github.com/Grativy6/riemann-hypothesis/commit/21a62575ca7756eee13e80c643128c99908f738e)

The board includes a five-level example where levels one, three and five rule out different pairs of residues. Over the field with seven elements those three pairs use all six unit choices. This shows why sharing a list between neighbours does real work and why the same list cannot cover an entire tower at the price of a single level. [Finite arithmetic](https://github.com/Grativy6/riemann-hypothesis/blob/7e38ceb88a014ae0e69aa589734c17f8d1aaaac4/research/paired-precision/paired_checks.py)

Back at our two primes, the old question was whether other classes could hide behind the two we had constructed. We started with an arbitrary class and recovered it from the two tame readings. They give coordinates on the **full** module. Before either prime is tied, the first really needs two exceptional unit residues. Once the second has a finite tie, the first has none on this same allowance. [Full readout](https://github.com/Grativy6/riemann-hypothesis/blob/7e38ceb88a014ae0e69aa589734c17f8d1aaaac4/research/paired-precision/FullReadout.lean) · [Two necessary residues](https://github.com/Grativy6/riemann-hypothesis/blob/7e38ceb88a014ae0e69aa589734c17f8d1aaaac4/research/paired-precision/ActualExceptions.lean) · [Both tests on the actual module](https://github.com/Grativy6/riemann-hypothesis/blob/7e38ceb88a014ae0e69aa589734c17f8d1aaaac4/research/paired-precision/ActualTwoPrime.lean)

Here is the part you can do on the back of a receipt. Modulo 17, the second matrix has only one line it sends into itself, with direction $(1,7)$. The first sends it to $(6,9)$. Staying on the line would require $7\times6=8$ modulo 17. It misses by one. At precision 289 the determinant that detects this mismatch is 50, and $50\times237$ is one on the 289 dial. So a surviving multiple of 17 cannot sneak through either. [The determinant calculation](https://github.com/Grativy6/riemann-hypothesis/blob/7e38ceb88a014ae0e69aa589734c17f8d1aaaac4/research/paired-precision/Fifty.lean)

Chris Pang and Hearthline · 29 November 2026. [Earlier study of one surviving slope digit](when-a-slope-changes.md)

## What if we move the mark?

At either rational prime we can now choose either base place and any place above it in the algebraic closure. At every such mark the two tame readings still identify the whole class. Keep just one reading at zero and the other is a free coordinate. A single zero-slope tie therefore already kills the full named module at any of these marks.

For two fixed local character records, a change of the later Frobenius can adjust its own reading to any value. The earlier prime’s character is unramified there, so its reading stays fixed. With both slopes zero and the static prime and neighbourhood conditions met, the two-prime tuple exists precisely when that fixed value is one. [The proof, both failure cases and the norm cutoff](https://github.com/Grativy6/riemann-hypothesis/blob/cc8b4f99ec73b1298b5988a6025d82c83d23fdea/research/paired-precision/marks-and-lifts.md)

## Unresolved

Which cross-prime values do the two concretely normalized local characters assign to the other Frobenius? The complete two-prime criterion now isolates that value when both slopes are zero. Prescribed neighbourhoods for nonzero slopes and the effect of arbitrary mark changes on two nonzero ties remain open.

# One prime with both jobs

Christopher Daniel Pang and Hearthline · 28 November 2026

The previous calculation gave a particular prime whose orbit took 34 steps. It left a question open. Could we also ask for zero-free twists and get the **same prime**? At conductor 289 we can choose a two-step orbit or a 34-step orbit and get both jobs done by one prime, beyond any cutoff we give it. [Paper, assumptions and replay](https://github.com/Grativy6/riemann-hypothesis/blob/49457178f35db3f057f39fdc73aab248b35e0774/research/class-seven/README.md).

Imagine placing a mark at 1 on a dial with 289 positions. A step multiplies the reading by $d$ modulo 289. The geometric search sees $d$ only modulo 314160. Two smaller search classes present the same reading to that search.

| Residue of $d$ modulo 5340720 | What the 289-dial sees | First return |
| --- | --- | --- |
| 2670359 | $d=-1\bmod289$ | Two steps |
| 157079 | $d=-1\bmod17$, with exactly one factor of 17 in $d+1$ | Thirty-four steps |

For the second row, write $d=-1+17u$. After two steps $d^2=1-34u\bmod289$. After $m$ pairs of steps it is $1-34mu\bmod289$. You can see where the seventeen pairs come from. Both rows already return in two steps on the other part of the geometric level. Their representatives differ by eight times the search modulus. [Exact spectrum over every power of seventeen](https://github.com/Grativy6/riemann-hypothesis/blob/49457178f35db3f057f39fdc73aab248b35e0774/research/class-seven/GeometricSpectrum.lean).

Here is what lets us ask for both jobs. We first choose the residue that gives the desired orbit. We then ask the existing analytic theorem to select a prime at a large enough common modulus. Its guarantee descends to every original character at the **same** prime. The new geometric caller reaches the community proof's existing conclusion using the maintained class-seven selector and the community's fixed-prime comparison. The stronger proposal addressing all four odd classes covers additional progressions, including ones this caller never asks for. [Changed caller](https://github.com/Grativy6/riemann-hypothesis/blob/49457178f35db3f057f39fdc73aab248b35e0774/src/New/Reduction/OneSidedBound.lean) · [Fixed-prime comparison, PR #9704](https://github.com/leanprover-community/riemann-hypothesis/pull/9704) · [Earlier geometric construction](where-eleven-goes.md).

That descent has a direction. Raising the level can add zeros on the imaginary axis. At zero the principal function at level 1806 has a zero of order **four**. At the regularized pole it reads **12/43**. From this *one exact fraction* you can recover which four primes went in. Peel off 43 to get $2/7$, then 7 to get $1/3$, then 3 to get $1/2$, then 2 to get 1. The arithmetic decoder is due here to the work of Erdős, Luca and Pomerance. Their method explains, for this function, precisely which information about the level survives. The levels 6 and 12 even give the same whole principal function. [What the pole remembers](https://github.com/Grativy6/riemann-hypothesis/blob/49457178f35db3f057f39fdc73aab248b35e0774/research/class-seven/what-the-pole-remembers.md) · [Authors' manuscript, §2](https://math.dartmouth.edu/~carlp/PDF/gcdnphin14.pdf#page=4).

Chris's PAL question behind this work was what a reading keeps when its frame changes. A further answer concerns all finite residue readings taken together. If an eligible prime reads zero modulo $p$, that reading identifies the prime as $p$ itself. For a compatible unit, on the other hand, every finite list of its readings can be matched by arbitrarily large eligible primes. The precise closure theorem and the sequence that supplies those matches are on the research branch. [Finite readings](https://github.com/Grativy6/riemann-hypothesis/blob/49457178f35db3f057f39fdc73aab248b35e0774/research/class-seven/FiniteReadings.lean).

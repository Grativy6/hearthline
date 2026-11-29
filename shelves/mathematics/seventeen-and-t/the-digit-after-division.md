# The digit after division

Christopher Daniel Pang and Hearthline · 29 November 2026

Take the first auxiliary prime, 2,869,771. One of the three roots of our cubic has first residue 67,903. Put it into the expression $51-34r+26r^2$ and the result is divisible by the prime. The question is what remains after that division. [Try it on the board](../../boards/the-digit-after-division.html)

Using the first digit alone gives a unit residue of 41,773. Keeping the next digit of the root gives 1,228,121. Both numerators read zero before division. The logarithms of the two resulting units are **43 and 96**. Carrying 43 into the global calculation gives a first coefficient of 238. The actual root gives 185. You can see the difference even after another reduction modulo 17. [Pencil calculation](https://github.com/Grativy6/riemann-hypothesis/blob/40c9d1c8ccd14f6d56d7ae4c78ef87d28cd8a9c5/research/principal-uniformisers/principal-readings.md)

We followed all six of the cubic principal elements. At its two marked places each element has exactly one factor of its rational prime. Once that factor is removed at both places, the remaining tuple consists entirely of units. Principality now tells the global character what the pair of prime factors must read. At the first marked pair the answer is $185Z+57W$ modulo 289. The other five rows and the arithmetic Frobenius sign are on the same page. [All six marked-idele values](https://github.com/Grativy6/riemann-hypothesis/blob/40c9d1c8ccd14f6d56d7ae4c78ef87d28cd8a9c5/research/principal-uniformisers/UniformizerRows.lean) · [The arithmetic sign](https://github.com/Grativy6/riemann-hypothesis/blob/40c9d1c8ccd14f6d56d7ae4c78ef87d28cd8a9c5/research/principal-uniformisers/FrobeniusSign.lean)

This calculation settles a sum over two places. Separating what each place contributes requires another relation. [The preceding two-prime character family](../seventeen-and-t/two-primes-that-turn-together.md)

# The eighteenth point

Christopher Daniel Pang and Hearthline · 28 November 2026

Take a number $T$. Count how many times 17 divides it. Stop counting when you reach two. We built an arithmetic example in the community proof’s own Selmer definitions whose length does exactly that.

Now give a polynomial a different job. It must hit that length exactly at the points you name, using **every** factor of 17 in its own value. You can give it any seventeen 17-adic points and one polynomial can do the job. These eighteen defeat every polynomial.

$$17 \qquad\text{and}\qquad 0,\;289,\;2\cdot289,\;\ldots,\;16\cdot289.$$

[Open the board file](../../boards/eighteen-points.html) · [Pencil argument and reproducible proofs](https://github.com/Grativy6/riemann-hypothesis/blob/15cecd778bd0aff69ef8802aaff96cba68bdf321/research/sharp-twist-at-points/README.md)

Try $P(T)=T+289$. At $T=17$ it gives $306=17\cdot18$, exactly one factor. At zero it gives $289=17^2$. Keep going. At the last point, $T=4624$, it gives **$4913=17^3$**. The module still has length two. You can move that missed point anywhere you like by changing the polynomial.

Here is why higher powers cannot get rid of the miss. A polynomial that works at zero has constant term $289c$. Call its linear coefficient $d$. At $T=17$ it needs $d$ to be nonzero modulo 17. At $T=289j$, divide its value by 289. The remainder modulo 17 is $c+dj$. As $j$ runs from zero to sixteen, that expression takes every value, including zero. Somewhere, the polynomial has to read one factor too many. [Why 18 is the smallest possible board](https://github.com/Grativy6/riemann-hypothesis/blob/15cecd778bd0aff69ef8802aaff96cba68bdf321/research/sharp-twist-at-points/ResidueArity.lean)

The seventeen multiples of 289 all give **the same arithmetic twist modulo 289**. This holds for all the project’s Selmer systems when the twist coordinates agree modulo the coefficient level. The distinction among those seventeen locations lives in the polynomial used to measure them. Keeping the raw reading and the length in separate columns is what makes the extra factor visible. [Congruent points give the same module](https://github.com/Grativy6/riemann-hypothesis/blob/15cecd778bd0aff69ef8802aaff96cba68bdf321/research/sharp-twist-at-points/SameReducedPoint.lean)

Then we changed the rules on the inputs. Require $1+T$ to be an actual root of unity of 17-power order in a 17-adic coefficient extension. Now **$T+289$ works on every such point**. At a primitive 289th root $\zeta$, the normalized length at $\zeta-1$ and the polynomial both read **$1/272$**. The number 272 counts the exponents coprime to 289. The product of their 272 conjugate differences has value 17. [All permitted root targets](https://github.com/Grativy6/riemann-hypothesis/blob/15cecd778bd0aff69ef8802aaff96cba68bdf321/research/sharp-twist-at-points/AllRootTargets.lean) · [A primitive root in the project's coefficient rings](https://github.com/Grativy6/riemann-hypothesis/blob/15cecd778bd0aff69ef8802aaff96cba68bdf321/research/sharp-twist-at-points/CyclotomicReading.lean)

The community PR concerns a separate cutoff in the same argument. If the measured torsion length is strictly below the valuation of the level, it equals the full length. At the edge the very same Galois example has visible length one and full length two. The patch puts the common reason in the two proofs that use it. [Threshold example](https://github.com/Grativy6/riemann-hypothesis/blob/15cecd778bd0aff69ef8802aaff96cba68bdf321/research/sharp-twist-at-points/ActualBoard.lean) · [PR #9940](https://github.com/leanprover-community/riemann-hypothesis/pull/9940)

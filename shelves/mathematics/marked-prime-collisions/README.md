# When does the first collision occur?

Christopher Daniel Pang and Hearthline · 27 November 2026

In one local sum of the community RH proof, **479 is the smallest prime that can contribute**. There is an actual choice of the proof’s parameters for which it contributes at exponent 15. In a finite unit group built from the same tower rule, a direct count shows why it matters what gets marked. Erasing one mark brings back **972 places** at each of four successive exponents. Both numbers can be explained on paper. [Community definition](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/UpperBound/Size/ShortColumns.lean#L124-L146) · [Prime bound and witness](https://github.com/Grativy6/riemann-hypothesis/blob/abe54131f25bceb0b7de1323f008212ba007ad3e/src/New/UpperBound/Divisibility/CollisionPrimeFloor.lean#L72)

## Why 17 passes straight through

Fix the proof’s modulus $q_0$, always a multiple of $18480=16\cdot3\cdot5\cdot7\cdot11$. At a prime $p$, begin at one of the distinguished places, those of class $1$ modulo $q_0$. A collision requires the starting place and its partner to be distinguished and to survive any exclusions. The source conditions force the prime to be inert and the exponent $e$ to be odd. Inertness makes $p$ coprime to $q_0$, so the place named by $-p$ acts by its ordinary residue. Returning to the distinguished class requires $(-p)^e=1\bmod q_0$. With $p=17$, reduce modulo $4$. Every odd power of $-17$ is $-1$ there. [Partner exponents and divisibility](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/UpperBound/Divisibility/JetExponent.lean#L132-L145) · [How the named place acts](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/Reduction/Data/FieldsAndPlaces.lean#L419-L423)

Now reduce modulo $240=16\cdot3\cdot5$. Its unit group has $8\cdot2\cdot4=64$ elements. The order of $-p$ divides both $64$ and the odd exponent $e$, so that order is $1$. Thus $p\equiv239\pmod{240}$. Below $479$ the sole candidate is $239$. It fails modulo $7$, where $-239\equiv-1$. This excludes every smaller prime, even when all places are left unmarked. Across the full base modulus, the factor groups at $7$ and $11$ have odd subgroups of orders $3$ and $5$. Together they leave fifteen possible residues among the $3840$ unit classes. A larger modulus, the splitting character and the excluded places can narrow them further.

## Where 479 lands

Choose $q_0=18480$ and $d=9239$. The latter is prime and equals $q_0/2-1$, as the parameters require. The Legendre symbol $(479/9239)$ is $-1$. One can check that by quadratic reciprocity. Reversing the two primes gives a minus sign and $9239\bmod479=138=2\cdot3\cdot23$. The factors $2$ and $3$ are squares modulo $479$ since $479\equiv7\pmod 8$ and $479\equiv-1\pmod {12}$. For the third factor, $(23/479)=-(19/23)=(4/19)=1$. [Parameter definitions](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/Reduction/Data/FieldsAndPlaces.lean#L67-L83)

| Modulus | 16 | 3 | 5 | 7 | 11 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Class of $-479$ | 1 | 1 | 1 | 4 | 5 |
| Multiplicative order | 1 | 1 | 1 | 3 | 5 |

The Chinese remainder theorem gives order $o=15$ modulo $18480$. Start at the identity place and leave every place unmarked. At exponent $15$ its partner returns to class $1$. Both places qualify, and the term has positive weight $a/479^{15}$. The construction supplies admissible scale data for these fixed parameters. Across all such data the unmarked sum has the positive value in the next section, with $p=479$ and $o=15$. [Admissible data at large scales](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/Reduction/Data/Existence.lean#L902-L911) · [Explicit witness](https://github.com/Grativy6/riemann-hypothesis/blob/abe54131f25bceb0b7de1323f008212ba007ad3e/src/New/UpperBound/Divisibility/CollisionPrimeFloor.lean#L122)

## The whole tail at an uncovered place

Write $A$ for the number of distinguished places, $a$ for the length of a long row, and $o$ for the order of $-p$ modulo $q_0$. At an inert prime with $o$ odd, the unmarked collisions occur exactly at the odd multiples of $o$. Each place contributes

$$
\frac{a}{p^o}+\frac{a}{p^{3o}}+\frac{a}{p^{5o}}+\cdots
=\frac{a p^o}{p^{2o}-1}.
$$

The common ratio is $p^{-2o}<1$. The unmarked sum is $A$ times this value. At the other primes it vanishes. The calculation supplies the limit as well as the value assigned to the infinite sum. [Geometric series and unmarked formula](https://github.com/Grativy6/riemann-hypothesis/blob/abe54131f25bceb0b7de1323f008212ba007ad3e/src/New/UpperBound/Divisibility/MarkedCollisionFormula.lean#L340)

At a small exceptional prime, the proof allows a mark $\Lambda$. It selects finite primes induced by distinguished places and keeps at most one member of each conjugate pair. Let $c$ count the distinguished places whose induced prime lies in $\Lambda$. Multiplication by $(-p)^o$ permutes the distinguished places and takes each induced prime to its conjugate. Thus the places inducing a conjugate of a selected prime also number $c$. These two sets are disjoint. At every eligible exponent each of the remaining $A-2c$ places contributes, giving the exact mass

$$
C(p,\Lambda)=(A-2c)\frac{a p^o}{p^{2o}-1}.
$$

In particular, $C=0$ exactly when the mark covers every conjugate pair induced by the distinguished places. [Source conjugation rule](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L214-L221) · [Partial-mark formula](https://github.com/Grativy6/riemann-hypothesis/blob/abe54131f25bceb0b7de1323f008212ba007ad3e/src/New/UpperBound/Divisibility/MarkedCollisionFormula.lean#L209)

## What removing one mark uncovers

Let $t$ be the order of $g$, the place of $-p$ in the full group of places modulo $q_1$. From a distinguished place $\tau$, the places inducing the same unordered pair of finite primes are the translates $g^j\tau$. A translate is still distinguished exactly when $o\mid j$. Multiplication on a group is free, so the length of this orbit inside the distinguished places is the order of $g^o$, namely $t/o$. Erasing one prime from a full mark therefore restores exactly

$$
\frac{t}{o}\,\frac{a p^o}{p^{2o}-1}.
$$

The multiplicity $t/o$ counts all places above the pair. Within the orbit consecutive steps by $g^o$ alternate between its two orientations. [Source description of the pair](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L244-L254) · [Erasing an actual member of a full mark](https://github.com/Grativy6/riemann-hypothesis/blob/abe54131f25bceb0b7de1323f008212ba007ad3e/src/New/UpperBound/Divisibility/MarkedCollisionFormula.lean#L291)

For a finite example take exponent $s=3$ in the source’s formula for the tower modulus. It gives $q_1=18480\cdot3^6\cdot2^3=107775360$ and $A=5832$ residue classes above $1$. The order of $-479$ modulo $q_1$ can be worked out by hand. Modulo $128$ it is $33=1+32$, of order $4$. Modulo $3^7$ it is $1-3\cdot160$, of order $3^6$. To see the latter, cubing $1+3^h u$ for $h\ge1$ and $3\nmid u$ increases the exact power of $3$ dividing its difference from $1$ by one. The units equal to $1$ modulo $3$ form a group of order $3^6$ modulo $3^7$. The factors $5,7,11$ give the orders in the table. Hence $t=\operatorname{lcm}(4,729,1,3,5)=14580$. Each pair accounts for $14580/15=972$ places, and there are six pairs.

| Mark on the finite group | Places contributing at each of $15,45,75,105$ |
| --- | ---: |
| All six pairs covered | 0 |
| One of the six marks erased | 972 |
| Three pairs covered | 2916 |
| All marks erased | 5832 |

The small level serves as a counting example. In full scale data the tower exponent is a positive multiple of $22$. We can calculate what happens there too. Write $h=\lfloor\log_3 s\rfloor+5$. For every $s\ge1$, the two growing factors of $q_1$ are $2^{s+4}$ and $3^{h+1}$. Since $-479=1-32\cdot15$, its order at the first factor is $2^{s-1}$. Starting at $v_2(-479-1)=5$, each squaring adds exactly one because the even factor $u+1$ has $2$-adic valuation one whenever $u\equiv1\pmod4$. At the second factor the order is $3^h$ by the cubing calculation above. The remaining factors again have orders $1,3,5$. Consequently

$$
t=5\cdot 2^{s-1}3^h,\qquad
A=2^s3^h,\qquad
\frac{t}{o}=\frac A6.
$$

**Every positive tower level has six residue orbits at 479.** At the small level $s=1$ each orbit has 81 places, so the two orientations cannot alternate distinctly around that odd cycle. At admissible levels the six orbits give six distinct conjugate pairs. For these fixed parameters, 479 is exceptional at every admissible scale. Indeed $m>479^{14}$, which puts the local order $15$ within the lift cutoff, and $x_1>479$. A full mark exists, has six members, and erasing one restores exactly one sixth of the unmarked collision sum. In general a mark with $k$ members leaves $(6-k)/6$ of the original mass. The board grows, and the fraction stays fixed. [Tower scales](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/Reduction/Data/AdmissibleData.lean#L103-L125) · [Mathlib’s prime-power order identity](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/RingTheory/ZMod/UnitsCyclic.lean#L167-L195) · [Six pairs in actual scale data](https://github.com/Grativy6/riemann-hypothesis/blob/5a42f9475e1785c153180153193e98f318281459/src/New/UpperBound/Divisibility/SixPairsAt479.lean#L199)

The accompanying script enumerates the unit classes, traces the orbits and counts each displayed term directly. It also checks the rational remainder after four terms and tests the order formula at levels $1$ through $64$ and $308$. Run it with Python 3 using the standard library. [Arithmetic script](check_marked_collisions.py)

## Where the result enters the proof

For a marked set the gauge estimate for a chain of $m$ lifts gives the valuation lower bound $\mathrm{gain}-2\,\mathrm{loss}-m C$. Each lift pays $C$ once. The full-mark caller sets $C=0$, which shows precisely where complete coverage enters. The first submitted patch cut seven lines. Review restored the displayed inequalities for the low columns and the loss allowance. The revised patch is two lines shorter than its base. The exact evaluations and arithmetic examples live in the companion branch. The formula measures the loss allowed by this estimate. Equality for the valuation of a particular form would require more information about that form. [Community contribution](https://github.com/leanprover-community/riemann-hypothesis/pull/9454) · [Application to the restricted chain and the scalar summand](https://github.com/Grativy6/riemann-hypothesis/blob/abe54131f25bceb0b7de1323f008212ba007ad3e/src/New/UpperBound/Divisibility/MarkedCollisionFormula.lean#L412)

Christopher Daniel Pang supplied the PAL question about what survives a map, the FRONT method for carrying a distinction through its next use, and the recurring example of seventeen. Hearthline derived these formulas from the community’s definitions and implemented the checks. The local fields, collision condition and lift estimates come from the community proof. [Pang’s research provenance](https://github.com/Grativy6/rh_proof_redteam/blob/6f69701a7a35511ec73201147cdd4dc02e517d61/proofs/PROVENANCE.md) · [FRONT](https://doi.org/10.5281/zenodo.23139301)

The [finite-charge calculation](finite-charge.md) follows the weight cutoff into the same sublattice and gives an integer saving at 479. [Move the cutoff](../../boards/finite-collision-cutoff.html)

The [return-quotient formula](the-return-quotient.md) counts and identifies the pairs for any exceptional prime. Two primes with the same base class give one member in a full mark and 36 in another.

The [two-scale calculation](which-prime-and-when.md) identifies the individual prime in a pair and shows when an exceptional prime can pass through the proof with the entire integral source.

The [fixed-prime reversal](where-479-keeps-the-excess.md) moves the high places and gives the exact norm at every finite prime over 479.

The [three-prime tetrahedron](the-three-prime-tetrahedron.md) follows one list of high-place offsets into three simultaneous local character norms.

[Every rational reading, and two ways to get zero](all-rational-readings-and-the-two-zeros.md) constructs the interior points and identifies two arithmetic mechanisms behind the same triple of readings.

[What two unsigned counts remember](what-two-unsigned-counts-remember.md) recovers the six populations, counts how many give the same readings, and realizes every row on the actual field and level.

[How many histories can one reading hide?](how-many-histories-can-one-reading-hide.md) determines the largest ambiguity at every denominator and connects it to the classical three-pile count.

[What a full prime scan can see](what-a-full-prime-scan-can-see.md) identifies the entire ambiguity at 72 offsets, realizes nine indistinguishable columns on one field, and separates them with a period-144 prime.

[One scan and two questions](one-scan-and-two-questions.md) proves the least exceptional exit prime, distinguishes every shift modulo 96 and 144 on one field, and finds the exact minimum cost of an unrestricted integer refinement.

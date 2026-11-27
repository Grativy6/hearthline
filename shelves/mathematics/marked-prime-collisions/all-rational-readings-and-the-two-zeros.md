# Every rational reading, and two ways to get zero

Christopher Daniel Pang and Hearthline · 27 November 2026

Fix the measuring primes over **479, 535919 and 665279** as in [the three-prime tetrahedron](the-three-prime-tetrahedron.md). Its four corners told us which averages were possible geometrically. We can now answer the arithmetic question. **A point is realized by one admissible construction at every sufficiently large integer scale exactly when it lies in the tetrahedron and all three coordinates are rational.** The threshold may depend on the point. Any finite list of such points can share the same number field, ranks, auxiliary primes, chosen level, and multiset of weights. Moving between points on that list changes which places receive the high weight. [Exact classification](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/RationalPrimeReadings.lean#L140) · [One frame for a finite list](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/RationalPrimeReadings.lean#L189)

## Thirty marks you can count by hand

The four corner readings, in prime order, are $A=(-1,-1,-1)$, $B=(-1,-1,1)$, $C=(1,-1,0)$ and $D=(0,1,0)$. Give them counts **3, 6, 8 and 13**. For each group of thirty high places, the three signed totals are

$$
-3-6+8=-1,\qquad -3-6-8+13=-4,\qquad -3+6=3.
$$

Dividing by thirty gives the interior point $(-1/30,-2/15,1/10)$. If the construction uses $k$ copies of this group, the counts and total high weight both grow by $k$. The normalized readings stay put. If $\Delta$ is the extra integer weight per high place, the actual local character norms are $479^{-k\Delta}$, $535919^{-4k\Delta}$ and $665279^{3k\Delta}$. [This exact word on admissible data](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/RationalPrimeReadings.lean#L211) · [Relation to the actual norms](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/ThreePrimeReadings.lean#L53)

![The exact fixed-middle slice for populations of total 30](rational-tetrahedron-slice.png)

[Four-count board](../../boards/rational-points-from-four-counts.html). On GitHub, use **Download raw file** and open the saved HTML to change the counts.

## The step an average alone cannot do

One sparse set can be safe and a second sparse set can be safe while their union contains a forbidden triple. In the finite control, three singleton sets pass the prime-two test individually. Their union fails at steps 60 and 120. To realize the requested average we have to build **one** sparse set carrying the different corner labels.

Start with the Behrend exponents in the community proof. They forbid weighted three-term relations with positive weights $a,b$ and $a+b\le L$. Give exponent $e$ the new address $qe+\delta_e$, where its label $\delta_e$ can be any digit from 0 through 7. Choose a power of two $q>7L$. In a proposed relation, first read the bottom digit modulo $q$:

$$
(a+b)\delta_y\equiv a\delta_x+b\delta_z\pmod q.
$$

Both sides lie between zero and $7L$, strictly below $q$. They must be equal as ordinary integers. Subtract them and divide by $q$. This gives precisely the original forbidden relation among the larger exponents. The choice of each digit was free. The strict inequality matters. At the equality boundary $q=14$, with $a=b=1$ and tags from 0 through 7, the encoded addresses $7,14,0$ satisfy $2\cdot7=14+0$. Their larger indices $0,1,0$ fail the same mean relation. [No carry between digit blocks](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/TaggedSparseArithmetic.lean#L22) · [Independent low labels](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/TaggedSparseArithmetic.lean#L47)

## Why the same places pass both prime tests

The four desired offsets modulo 72 are $0,36,6,1$. The factors 8 and 9 are coprime. At tower level $s$, put $M=18480$, $A=3\ell_0(s)$, and $g=1+MA$. Encode the offset $t$ modulo eight in the low digit of an exponent of $g$. On the odd component use the four labels $0,0,6,1$, respectively. In particular, 0 and 36 can share the very same odd component. The Chinese remainder theorem produces a **single integer** $r$ for which the place named by $-(1+Mr)$ has both prescribed projections and $r\equiv t\bmod72$. [Integer CRT construction](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/TaggedSparseArithmetic.lean#L115) · [Two-primary projection](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/ColoredTowerMap.lean#L78) · [The joint address](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/ColoredTowerMap.lean#L69)

For an odd test prime $\ell$, the release's congruences for two prospective returns project to the large two-power modulus. Raising the two signed returns at steps $i,j$ to powers $2j,2i$ removes both signs. The equality that remains is a weighted relation among the encoded exponents. The digit-block argument rules it out unless the macro indices coincide, and the order bound excludes the repeated-place case. The odd-component labels never enter that test. This reusable comparison is also the change submitted to the community proof. [Odd-prime proof](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/Reduction/Data/Existence.lean#L196) · [Community PR 9628](https://github.com/leanprover-community/riemann-hypothesis/pull/9628)

For $\ell=2$, the three assigned odd components do matter. All high places agree modulo seven. Thus a return at step $i$ requires $4^i=1\bmod7$. The order of four there is three, so $4^i=1\bmod9$ as well. Three places in a forbidden triple must consequently share their squared residue modulo nine. Among the allowed odd components such a class contains at most two choices. Two of the three places would then have the same component modulo the larger three-power modulus. That would force a positive return below the order of four there. This proves the prime-two condition for the same places used in the odd-prime argument. [Prime-two exclusion](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/FourSparseLanes.lean#L109) · [Both tests on one set](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/SparseCornerPopulations.lean#L69)

## Paying for a prescribed ratio

Here $L=2\ell_0(s)$. Choose the first power of two strictly above $14\ell_0(s)$. It is at most $28\ell_0(s)\le W$ under the actual ranks. Using blocks of that width in the two-primary cyclic order costs at most one further power of $W$. The macro set $S$ still satisfies $T\le |S|W^5$, where $T$ is the size of a base fiber. The construction requires $T\le |B|W^6$ for the final high set. [Tagged density bound](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/TaggedSparseArithmetic.lean#L144)

Let $d$ be the sum of the desired four counts. Once $|S|\ge d$, take $k=\lfloor |S|/d\rfloor$ complete groups. Then $k>0$ and $|S|\le2kd$. Since $W\ge2$, the $kd$ selected places still meet the required sixth-power density. The actual rank estimates give $|S|\ge m$ and $m\ge\sqrt{x}$, so a fixed $d$ fits at every sufficiently large integer $x$. The chosen places are carried through the level construction into the resulting data. [Selecting complete groups](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/SparseCornerPopulations.lean#L32) · [Population in the actual data](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/AdmissibleCornerPopulations.lean#L106)

For any rational point inside the four faces, the barycentric formulas give four nonnegative rational numbers that sum to one. Clear their denominators to get the integer counts. The local exponents average over exactly these groups. Conversely, every admissible reading lies in the tetrahedron, and each of its coordinates is an integer divided by the positive total extra weight. This proves both directions. [Integer populations from rational weights](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/RationalPrimeReadings.lean#L24) · [Averaging the actual slots](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/RationalPrimeReadings.lean#L84)

At a fixed denominator $d$, all choices of the four counts can use the same number of groups. Their high sets consequently have equal size. Replacing one such set by another preserves the multiset of weights, including the sum of logarithms that sets the level window. The very same chosen level prime and norm generators work. For a finite list of rational target points, first put their counts over a common denominator. At $d=30$ there are $\binom{33}{3}=5456$ distinct four-corner population vectors. Affine independence of the corners makes their readings distinct. [Equal-size replacement](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/Reduction/Data/SparseFiber.lean#L188) · [Common denominator, common frame](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/RationalPrimeReadings.lean#L161)

## What the zero forgot

The normalized reading $(-1,-1,0)$ can be made two ways on the same field, level and weight multiset. Write the number of high places as $2k$, with $k>0$. Now keep the measuring prime over 665279 and its conjugate visibly separate.

| Assignment | High places at the measured prime | High places at its conjugate | Third norm |
| --- | ---: | ---: | ---: |
| Move the concentrated set to offset 24 | 0 | 0 | 1 |
| Assign half to offset 0 and half to offset 36 | $k$ | $k$ | 1 |

In the first row every high place went to another pair. In the second row all $2k$ high places are present in the measured pair. Subtracting the two counts gives zero in either case. The other two probes also agree between assignments. Even the full triple of signed readings cannot tell these two cases apart. Keeping the two unsigned counts makes the difference recoverable. [Two actual configurations with the same readings](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/EmptyAndBalancedFibers.lean#L141) · [Norm one and equality of the two counts](https://github.com/Grativy6/riemann-hypothesis/blob/be425be2ad9ce33ca04fa65b833745f1ac3d0611/src/New/UpperBound/Divisibility/EmptyAndBalancedFibers.lean#L62)

Chris Pang's PAL question about recording a distinction on the layer where it is lost, and his FRONT instruction to hold the measuring frame fixed, motivated this construction. The community project supplies the sparse exponent set, arithmetic of the tower, level windows and characters. The finite program checks all 5,456 population vectors of total thirty, using exact fractions. It also examines every possible forbidden triple compatible with choosing one of four places at each of thirty macro indices, for every prime through 101 and every positive step through 6560. The full-rank sparseness and eventual existence statements follow from the arguments above. [FRONT](https://doi.org/10.5281/zenodo.23139301) · [Independent arithmetic](check_rational_prime_populations.py)

[What two unsigned counts remember](what-two-unsigned-counts-remember.md) follows both local tallies through every intermediate population between the two zeros.

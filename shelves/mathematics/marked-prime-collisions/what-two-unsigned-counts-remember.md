# What two unsigned counts remember

Christopher Daniel Pang and Hearthline · 27 November 2026

At the finite prime over 665279, an empty pair and an equally populated pair can give the same norm. How much arithmetic would we have to keep to tell *all* the possibilities apart? For the three measuring primes used here, keep the number of high places, the three signed readings, and two more integers. Those integers count how many high places land on either side of the measured pair at 479 and at 665279. Together they determine the number of places of each of the six possible types. Either tally can distinguish cases the other misses. [The preceding construction](all-rational-readings-and-the-two-zeros.md) · [Exact recovery](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/UnsignedProbeReadings.lean#L87) · [Why both tallies matter](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/PopulationFibers.lean#L203)

## What each prime sees

Imagine counting a place in one column each time it lands on one of the two conjugate prime ideals. The first side contributes $-1$, the conjugate side contributes $+1$, and a place outside that pair contributes $0$. All three columns use the **same high places**. The following rows exhaust one full turn of 72 possible offsets. Each label also gives an offset that realizes it. [All offsets](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/SixPlaceCensus.lean#L33) · [Counts at the actual prime ideals](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/UnsignedProbeReadings.lean#L58)

| Type | Example offset | 479 | 535919 | 665279 |
| --- | ---: | ---: | ---: | ---: |
| A | 0 | −1 | −1 | −1 |
| B | 36 | −1 | −1 | +1 |
| E | 24 | −1 | −1 | 0 |
| C | 6 | +1 | −1 | 0 |
| F | 10 | 0 | −1 | 0 |
| D | 1 | 0 | +1 | 0 |

Write the six counts as $(a,b,e,c,f,d)$. Let $H$ be their sum and $(X,Y,Z)$ the three signed totals, obtained by multiplying the normalized readings by $H$. Write $P$ for the unsigned tally at 479 and $Q$ for the unsigned tally at 665279. The table gives $P=a+b+e+c$ and $Q=a+b$. Every place is counted on one side or the other at 535919, so its unsigned tally is already $H$.

Now read the rows backward:

$$
a=(Q-Z)/2,\qquad b=(Q+Z)/2,\qquad c=(P+X)/2,\qquad d=(H+Y)/2,
$$

$$
e=P-c-Q,\qquad f=H-P-d.
$$

The divisions are exact for measurements of actual populations. For example, $Q-Z=(a+b)-(-a+b)=2a$. These formulas recover counts by type. The individual places within a type may still be permuted. [Integer recovery](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/SixSignatureCounts.lean#L104) · [Meaning of each tally](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/UnsignedProbeReadings.lean#L78)

## Sixteen histories in two different shapes

Two exchanges in the table preserve all three signed totals and the number of places. One A and one B can replace two E. One E and one C can replace two F. The first exchange changes only $Q$ among the two unsigned tallies. The second changes only $P$. These are all the integer ambiguities. To see it, expand each pair of F into E+C, then each available pair of E into A+B. The resulting E and F counts are each zero or one. Any two populations with the same report reach precisely the same expanded population. [Unique expanded population](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/SixSignatureCounts.lean#L72)

Take thirty places with normalized reading $(-1,-1,0)$. They must have counts $(i,i,30-2i,0,0,0)$. The integer $i$ runs from 0 through 15. The 479 tally stays at 30. The 665279 tally goes from 0 to 30 by twos. At the selected prime over 665279 the local norm is one in every case, for every tame twist and lift in the construction. [Every balanced count on one frame](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/PopulationFibers.lean#L136)

Now start with three A, six B, eight C and thirteen D. The normalized reading is $(-1/30,-2/15,1/10)$. Compress $i$ copies of A+B into $2i$ copies of E. Here $i$ can be 0, 1, 2 or 3. Then compress $j$ copies of E+C into $2j$ copies of F. There are enough C for every $j$ from 0 to $2i$. That gives **one, three, five and seven choices**, again sixteen. The unsigned coordinates are now $(P,Q)=(17-2j,9-2i)$. The 17 counts the thirty places left over after setting aside thirteen D. [Both exact counts](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/SixSignatureCounts.lean#L204)

![Two signed readings with sixteen histories each, plotted by the unsigned counts at 479 and 665279](sixteen-histories-at-two-readings.png)

For any expanded population $(A,B,E,C,F,D)$ the same bookkeeping gives the number of histograms with its integer report:

$$
\sum_{i=0}^{\min(A,B)}\left(1+\min(C,E+2i)\right).
$$

Here each choice of $i,j$ gives a different histogram. Its first entry recovers $i$ and its F entry recovers $j$. The formula counts **histograms of a fixed total**. A group of thirty and a group of sixty can have the same normalized readings and different numbers of possible histograms. [Bijection for the allowed moves](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/SixSignatureCounts.lean#L139) · [Counting formula](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/SixSignatureCounts.lean#L196)

## Why the arithmetic permits every row of the count

The previous construction gave each exponent in a sparse set a freely chosen low digit. Its even-primary coordinate selects one of eight residues. Its odd coordinate lies in one of three lanes. To add E at offset 24, take the same odd lane 6 as C. To add F at offset 10, take the same odd lane 1 as D. The new residues agree with those lanes modulo nine. The Chinese remainder theorem then prescribes **one tower place** with both required coordinates. The existing sparseness argument applies to the whole labeled set, and the previous density bound pays for selecting whole copies of a word. [Compatible addresses](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/ColoredTowerMap.lean#L53) · [Both prime tests on one set](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/SparseCornerPopulations.lean#L73)

Fix a positive word length $d$. At every sufficiently large integer scale the construction supplies one field, one level, and a positive integer $k$ such that **every six-bin word of length $d$ can be realized in $k$ complete copies**. Moving between words reassigns the high weights and preserves the full weight multiset. In the thirty-place examples the actual counts are multiplied by that common $k$. The theorem gives existence of the frame and its scale threshold may depend on $d$. [Common field and level](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/SixPlaceCensus.lean#L138) · [All histories of one report](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/PopulationFibers.lean#L121)

For a rational triple $v$, let $(\lambda_A,\lambda_B,\lambda_C,\lambda_D)$ be its barycentric coordinates in the previously determined tetrahedron. Let $e,f$ now denote the *proportions* of E and F. A high-place assignment can have exactly these two proportions and reading $v$ at every sufficiently large scale precisely when

$$
e,f\ge0,\qquad e/2+f/4\le\min(\lambda_A,\lambda_B),\qquad
f/2\le\lambda_C,\qquad \lambda_D\ge0 .
$$

Indeed E sits halfway from A to B, and F sits halfway from E to C. Subtract their shares from the four barycentric coordinates. The four remainders and $e,f$ are the six desired nonnegative proportions. Clearing their denominators gives an integer word, to which the preceding construction applies. [Exact rational region](https://github.com/Grativy6/riemann-hypothesis/blob/c20126a9dcb00c0dcdf34bfb551ed4a250d1a16a/src/New/UpperBound/Divisibility/PopulationFibers.lean#L175)

Chris Pang's PAL question was what must travel through a subtraction if someone later needs to distinguish an empty pair from a balanced one. His FRONT method supplied the fixed-frame comparison. The community project supplies the arithmetic tower, the high-place construction, the finite places, and the characters whose norms the three columns read. For an independent finite check, the program constructs 180 modular addresses at tower level 200. It checks every compatible forbidden triple for primes through 101 and steps through 6560. At total 30 the 324,632 six-bin histograms give 19,871 signed reports. The largest report has 91 histograms. This identifies what the three measurements remember about the high places. Applying the result to a later inference requires identifying what that inference actually reads. [FRONT](https://doi.org/10.5281/zenodo.23139301) · [Independent arithmetic](check_six_place_census.py)

[How many histories can one reading hide?](how-many-histories-can-one-reading-hide.md) proves the sharp maximum behind the count of 91.

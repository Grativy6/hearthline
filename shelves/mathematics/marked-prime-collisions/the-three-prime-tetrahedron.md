# The three-prime tetrahedron

Christopher Daniel Pang and Hearthline · 27 November 2026

Keep one finite prime in view above each of the rational primes **479, 535919 and 665279**. Move the high weights in the same number field and read all three instruments. Each reading by itself can reach either extreme. Taken together, the readings have **four corners**. At every sufficiently large integer scale their exact convex hull is the tetrahedron shown below. One family reaches all four corners with the same field, ranks, auxiliary primes, chosen level and collection of weights. [Convex-hull theorem](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/UpperBound/Divisibility/ThreePrimeReadings.lean#L253) · [What a translation preserves](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/UpperBound/Divisibility/ThreePrimeReadings.lean#L67)

![Four attained corners and the 72 offsets read by the three primes](three-prime-tetrahedron.png)

[Play the 72-step board](../../boards/three-prime-tetrahedron.html)

## What an instrument reads

For each rational prime $p$, use the finite prime induced by the infinite place named by the negative unit. Its local character norm is a power of $p$. Write $e_p$ for that exponent. If $n$ high places induce the measured prime and $\bar n$ induce its conjugate, then $e_p=(\bar n-n)\Delta$, where $\Delta>0$ is the extra weight of one high place. The common lift increment cancels because the two underlying fibers have the same size. This calculation holds at every lift and for every permitted tame twist. [Derivation of the local norm](where-479-keeps-the-excess.md)

Write $B$ for the entire high-place set and $H=|B|\Delta$ for its total extra weight. We read the vector

$$
(x,y,z)=\frac1H\left(e_{479}, e_{535919}, e_{665279}\right).
$$

A coordinate of $-1$ means the measured prime received all the extra weight. At $+1$ its conjugate received all of it. At zero the two counts balance and the local norm is one. Coordinates for general data need not be integers. [Normalization](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/UpperBound/Divisibility/ThreePrimeReadings.lean#L33)

## Why one integer drives all three

Every high place has base class $-1$ modulo $M=18480$. Divide by the negative unit and take the least nonnegative representative of its full tower address. It is $1+Mt$ for a unique offset $t$ in one base fiber. The offset belongs to the high place itself. It can therefore be read at all three rational primes without choosing a fresh address for each one. [Offset and uniqueness on the tower](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/UpperBound/Divisibility/HighPlaceOffsets.lean#L64)

If there are $G$ unordered pairs in the distinguished family, one high place deposits a sign at the negative-unit probe. It gives $-1$ when $2G$ divides $t$, $+1$ when $G$ divides $t$ and $2G$ does not, and zero otherwise. Multiplying two starting places by the same group element preserves both equality of their finite primes and membership in an unordered conjugate pair. This carries the distinguished-place calculation to the negative base class. [Two return tests](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/UpperBound/Divisibility/HighPlaceOffsets.lean#L91) · [Sign sum at the actual character](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/UpperBound/Divisibility/HighPlaceOffsets.lean#L117)

The three values of $G$ are $6,1,36$. Their individual-prime periods are $12,2,72$. The following table exhausts one joint period.

| Offsets $t$ modulo 72 | $x$ | $y$ | $z$ | Count |
| --- | ---: | ---: | ---: | ---: |
| $0$ | −1 | −1 | −1 | 1 |
| $36$ | −1 | −1 | +1 | 1 |
| $12,24,48,60$ | −1 | −1 | 0 | 4 |
| $6,18,30,42,54,66$ | +1 | −1 | 0 | 6 |
| Even, indivisible by 6 | 0 | −1 | 0 | 24 |
| Odd | 0 | +1 | 0 | 36 |

This gives a quick pencil test. To send the middle coordinate to $+1$ with a single offset, the offset must be odd. Both 6 and 36 are even, so neither outside probe sees a contribution there. For a whole set of weights to average to $y=+1$, every one of its offsets must do the same. Consequently **$y=+1$ forces $x=z=0$**. [Upper corner](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/UpperBound/Divisibility/ThreePrimeGeometry.lean#L101) · [Finite table](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/UpperBound/Divisibility/ThreePrimeGeometry.lean#L41) · [Every data set gives an average](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/UpperBound/Divisibility/ThreePrimeReadings.lean#L116)

## Why these are the exact four corners

Every high place has the same extra weight $\Delta$. Dividing its contribution by $H$ shows that $(x,y,z)$ is the ordinary average of the table rows for its places. Four rows are vertices:

$$
A=(-1,-1,-1),\quad B'=(-1,-1,1),\quad C=(1,-1,0),\quad D=(0,1,0).
$$

The row $(-1,-1,0)$ is halfway between $A$ and $B'$. The row $(0,-1,0)$ is $\tfrac14 A+\tfrac14 B'+\tfrac12 C$. Thus every admissible reading lies in their tetrahedron. To see the four faces explicitly, solve for the coefficients of an arbitrary point in that order:

$$
\lambda_A=\frac{1-y-2x-4z}{8},\quad
\lambda_{B'}=\frac{1-y-2x+4z}{8},\quad
\lambda_C=\frac{1-y+2x}{4},\quad
\lambda_D=\frac{1+y}{2}.
$$

They sum to one and reconstruct the point. The four numerators being nonnegative is exactly the condition for belonging to the tetrahedron. The edge determinant is $8$, so its ordinary coordinate volume is $4/3$, one sixth of the surrounding cube $[-1,1]^3$. [Four faces and their converse](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/UpperBound/Divisibility/ThreePrimeGeometry.lean#L82) · [Edge determinant](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/UpperBound/Divisibility/ThreePrimeGeometry.lean#L118)

The reverse inclusion takes arithmetic. We must produce admissible data that actually hit the corners. The project’s Behrend count, at its prescribed ranks, gives a sparse set of size at least $T/W^4$, where $T$ is the number of places in the base fiber. The construction requires $T/W^6$. Keeping the largest of 72 residue classes costs a factor of at most 72. Once $W^2\ge144$ there is also enough room to prescribe an odd cardinality. Translation puts the surviving high places at $-1$ modulo $72M$. The same construction works for any fixed multiplier $2^a3^b$ as the tower grows. [Sharp rank estimate](https://github.com/leanprover-community/riemann-hypothesis/pull/9592) · [Admissible data in a fixed fiber](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/Reduction/Data/Existence.lean#L1056)

Now translate this one set by the tower unit represented by $1+Mt$. Every high place acquires offset $t\bmod72$. Its three readings agree with the same row, so their average is that row. The four offsets $0,36,6,1$ give the four vertices. This proves attainability at each sufficiently large scale and establishes the lower inclusion for the convex hull. [Readings after translation](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/UpperBound/Divisibility/ThreePrimeReadings.lean#L148) · [All four corners on the same field](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/UpperBound/Divisibility/ThreePrimeReadings.lean#L241)

Our earlier fifteen-step return at 479 is one concrete move on this board. The integer $(-479)^{15}$ is $1+66M$ modulo $72M$. With the high places initially concentrated at the negative unit, that move changes the three actual norms from $(479^{-H},535919^{-H},665279^{-H})$ to $(479^H,535919^{-H},1)$. This is the row at offset 66. [The fifteen-step move on all three characters](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/UpperBound/Divisibility/ThreePrimeReadings.lean#L205)

The distinction between a reading and its convex hull matters here. For example, $(0,0,\sqrt2/8)$ lies strictly inside every face. Each actual coordinate is an integer divided by the positive integer $H$, so that particular point cannot occur in one arithmetic configuration. [Irrational interior control](https://github.com/Grativy6/riemann-hypothesis/blob/ce8ac344e3ecabce3809164ebeb16e9176094e62/src/New/UpperBound/Divisibility/ThreePrimeReadings.lean#L269)

Chris Pang’s PAL question supplied the shared offset, and his FRONT method supplied the decision to move one set of weights past three fixed instruments. The community proof supplies the fields, marked-place hypotheses, rank conditions and characters. The four-corner description is the local result of following those inputs together. An independent program walked the original Frobenius orbits at three finite tower levels, read 40,824 negative-base offsets, and checked 624 barycentric round trips with exact fractions. The eventual-scale theorem comes from the construction above. [FRONT](https://doi.org/10.5281/zenodo.23139301) · [Independent arithmetic](check_three_prime_tetrahedron.py)

[The rational realization theorem](all-rational-readings-and-the-two-zeros.md) answers which points occur in individual admissible data and which information the signed readings lose.

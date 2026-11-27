# Move the weights and read the same prime again

Christopher Daniel Pang and Hearthline · 27 November 2026

Can we keep the number field, its level, the prime 479 and even the **particular finite prime where we take the measurement** fixed, yet reverse what that measurement says? Yes. In two admissible constructions, the local character norms at that same prime are $479^{-H}$ and $479^{H}$, for an explicit positive integer $H$. The six finite primes the proof marks keep their unit readings through the move. [Fixed-prime reversal](https://github.com/Grativy6/riemann-hypothesis/blob/a41f85a1f0bc2c9fd1689f450c8a1a56e4a5b65c/src/New/UpperBound/Divisibility/MixedNormsAt479.lean#L149) · [What stays fixed](https://github.com/Grativy6/riemann-hypothesis/blob/a41f85a1f0bc2c9fd1689f450c8a1a56e4a5b65c/src/New/UpperBound/Divisibility/MixedNormsAt479.lean#L88)

## Two sums and one subtraction

A rational prime $p$ can have several finite primes above it in a number field. Call one $\ell$ and its conjugate $\bar\ell$. A place of the field contributes to the first or second weight sum according to which finite prime it induces. The proof evaluates a character on a uniformizer, the single step in the local valuation at $\ell$. Its $p$-adic norm is a positive real number. Norm one means that the character value is a $p$-adic unit.

Suppose $p$ is inert in the quadratic field in the construction. Multiplication by the place named by $-p$ pairs the places inducing $\ell$ with those inducing $\bar\ell$. The fibers have equal sizes. In a chain lift, each place receives a background weight and the same lift-dependent increment. Each designated high place receives an additional integer amount $\Delta=b-w_{\rm off}>0$. Subtracting the two totals removes the common part, however large it is. If $n_\ell$ counts the high places inducing $\ell$, the exact reading is

$$
\left|\chi_j^{\rm BC}(\varpi_\ell)\right|_p
=p^{(n_{\bar\ell}-n_\ell)\Delta}.
$$

The sign comes from the character used by the lifts and the normalization $|p|_p=p^{-1}$. One extra high place on the input side gives a negative exponent. This formula holds for every lift $j$ and every permitted tame twist. It gives the value itself. [Two fiber counts](https://github.com/Grativy6/riemann-hypothesis/blob/a41f85a1f0bc2c9fd1689f450c8a1a56e4a5b65c/src/New/UpperBound/Divisibility/HighPlaceNorm.lean#L126) · [Community contribution on the base-change formula](https://github.com/leanprover-community/riemann-hypothesis/pull/9545)

Let $b_0$ denote the number of high places and set $H=b_0\Delta$. Each of the two counts is between zero and $b_0$, so the exponent lies between $-H$ and $H$. At a marked prime the two counts are both zero. At an arbitrary unmarked prime an equal pair of counts would also give norm one. [Bound on the absolute exponent](https://github.com/Grativy6/riemann-hypothesis/blob/a41f85a1f0bc2c9fd1689f450c8a1a56e4a5b65c/src/New/UpperBound/Divisibility/HighPlaceNorm.lean#L112) · [Exact condition for a unit](https://github.com/Grativy6/riemann-hypothesis/blob/a41f85a1f0bc2c9fd1689f450c8a1a56e4a5b65c/src/New/UpperBound/Divisibility/HighPlaceNorm.lean#L152)

An odd number of high places already forces some nonunit at any exceptional prime. The conjugate pairs are disjoint there. If their high counts had the same parity on both sides of every pair, the total would be even. The next construction specifies exactly which pair carries the difference at 479. [Parity obstruction](https://github.com/Grativy6/riemann-hypothesis/blob/a41f85a1f0bc2c9fd1689f450c8a1a56e4a5b65c/src/New/UpperBound/Divisibility/HighPlaceNorm.lean#L174)

## Put all the excess at one address

Use the community construction with $M=18480$ and $d=9239$. At 479 the local order of $-479$ modulo $M$ is fifteen. The six pairs from the distinguished class have pair modulus $6M$. The refined modulus that distinguishes the two sides is $12M=221760$. Equal refined addresses induce the same finite prime. The high places live in the base class $-1\bmod M$, which has just twelve possible residues modulo $12M$. [How the address was obtained](which-prime-and-when.md)

The construction has enough room to choose among them. Write $T$ for the size of one base fiber and $W$ for its scale parameter. Keeping the factors in the Behrend count gives an initial sparse set $S$ with $T\le |S|W^4$. The construction asks only for $T\le |B|W^6$ for the high set $B$. Keep the largest of the twelve residue classes. It contains at least $|S|/12$ points. Sparseness survives taking a subset. The admissible ranks give $W^2\ge24$, so we can even spend another factor of two to prescribe an odd cardinality, erasing one point if needed. The weaker $W^6$ requirement still holds. [Retained counting factor](https://github.com/Grativy6/riemann-hypothesis/blob/a41f85a1f0bc2c9fd1689f450c8a1a56e4a5b65c/src/New/Reduction/Data/Existence.lean#L257) · [Admissible data with the prescribed high places](https://github.com/Grativy6/riemann-hypothesis/blob/a41f85a1f0bc2c9fd1689f450c8a1a56e4a5b65c/src/New/Reduction/Data/Existence.lean#L998)

Choose a point $v$ in the retained set and multiply every point by the same group element $(-1)/v$. This sends its entire residue class to $-1$. Every quotient used by the sparseness test is unchanged, since $(g\tau)/(g\sigma)=\tau/\sigma$. The later level and character constructions use these actual high places. This works at every sufficiently large integer scale. [Choosing and translating the largest fiber](https://github.com/Grativy6/riemann-hypothesis/blob/a41f85a1f0bc2c9fd1689f450c8a1a56e4a5b65c/src/New/Reduction/Data/SparseFiber.lean#L61)

Fix the $479$-adic embedding used to read the places. Write $\ell_-$ for the finite prime induced by the tower element $-1$. All high places now induce $\ell_-$. The complete profile above 479 is

| Finite prime being read | High count there | High count at its conjugate | Norm |
| --- | ---: | ---: | ---: |
| $\ell_-$ | $b_0$ | 0 | $479^{-H}$ |
| $\bar\ell_-$ | 0 | $b_0$ | $479^{H}$ |
| Any other finite prime over 479 | 0 | 0 | 1 |

Thus the upper and lower exponents are both attained. In the refined ring the first address is $221759=-1\bmod221760$. Fifteen Frobenius steps send it to $110879$ because $(-479)^{15}\equiv110881\bmod221760$. These are two places from which the finite primes can be read. Other phases of the walk can read the same primes. [Complete profile](https://github.com/Grativy6/riemann-hypothesis/blob/a41f85a1f0bc2c9fd1689f450c8a1a56e4a5b65c/src/New/UpperBound/Divisibility/MixedNormsAt479.lean#L48) · [The six marks exclude this pair](https://github.com/Grativy6/riemann-hypothesis/blob/a41f85a1f0bc2c9fd1689f450c8a1a56e4a5b65c/src/New/UpperBound/Divisibility/MixedNormsAt479.lean#L59)

## Reverse the reading while holding the instrument still

Now keep the finite prime $\ell_-$ fixed. Translate all the high places together by the first return, the fifteenth power of the tower element named by $-479$. This translation has base class one, so the high places still have their required base class minus one. The entire high set moves from $\ell_-$ to its conjugate.

The move permutes the weights. Every sum of a function of the individual weights is therefore preserved, including the sum of logarithms that sets the allowed interval for the level prime. We can retain the **same chosen level prime**, as well as the field, integer scales, ranks, auxiliary primes and canonical six marks. At the original measuring point $\ell_-$ the counts have now exchanged sides. Its norm changes from $479^{-H}$ to $479^H$. The same construction moves the excess to the prime induced by any chosen place of base class minus one. [Translated data and the weight multiset](https://github.com/Grativy6/riemann-hypothesis/blob/a41f85a1f0bc2c9fd1689f450c8a1a56e4a5b65c/src/New/Reduction/Data/SparseFiber.lean#L153) · [Arbitrary destinations in that base class](https://github.com/Grativy6/riemann-hypothesis/blob/a41f85a1f0bc2c9fd1689f450c8a1a56e4a5b65c/src/New/UpperBound/Divisibility/MixedNormsAt479.lean#L102) · [The canonical mark](https://github.com/Grativy6/riemann-hypothesis/blob/a41f85a1f0bc2c9fd1689f450c8a1a56e4a5b65c/src/New/UpperBound/Divisibility/MixedNormsAt479.lean#L96)

Chris Pang's PAL question was whether a lost distinction could be carried into a frame that could feel it. FRONT suggested keeping the measurement fixed and moving the inputs in both directions. The community project supplied the field, weights, character, sparseness condition and admissibility machinery. Here the six selected primes genuinely read one. The largest possible change has a specified address elsewhere in the same field. [FRONT](https://doi.org/10.5281/zenodo.23139301) · [Community proof that uses the marked reading](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L485-L505)

The companion program walks 204,120 places across two finite towers, tries every subset of a six-place sample in each one, and moves a retained sample to each of the twelve target residues. It also multiplies the rational factors for three high places of weight seven against an off weight of three. Their two readings are exactly $479^{-12}$ and $479^{12}$. Those small towers exercise the counts, signs and translations. The admissible-scale statement follows from the construction above. [Independent arithmetic program](check_high_place_slope.py)

[The three-prime tetrahedron](the-three-prime-tetrahedron.md) computes what this same fifteen-step return does to three fixed local characters at once.

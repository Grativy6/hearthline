# Which auxiliary primes does the proof need?

Christopher Daniel Pang and Hearthline · 27 November 2026

For every positive budget there is a fixed list of primes with smaller, strictly positive total weight $\sum_p \log(p)/p$ on which the community proof's remainder bound already suffices for Mathlib's Riemann hypothesis. It is enough to test those remainders at perfect-square cutoffs. Membership in the prime list is ordinary integer arithmetic. For each proposed zero, the argument selects a prime from the same list. [Definition of the base list](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/ThinPrimeCriterion.lean#L19) · [Arbitrarily light RH criterion](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/SmallPrimeBudget.lean#L109)

At conductor 289, the geometric search can choose either period 2 or 34 while keeping the analytic guarantee on the same prime. [One prime with both jobs](one-prime-with-both-jobs.md).

The geometric follow-up locates the factor 11 in the prime selection and gives a character level and search modulus that divide neither way. [Where eleven goes](where-eleven-goes.md).

On 28 November we followed the choice of progression back to the coefficient of each prime. Two signs allow all four odd classes, and the actual remainder has a double pole at every excluded prime. [Four odd classes and one double pole](four-odd-classes-and-one-double-pole.md).

**How to make the base list.** Start with primes congruent to 194,039 modulo 314,160. In the interval $[2^k,2^{k+1})$, take the first $\lfloor 2^k/(k+1)^3\rfloor$ eligible primes in increasing order. If fewer are available, keep them all. The list begins with 1,764,839. Every member is 9,239 modulo 18,480 and 1 modulo 17. Those two conditions determine the finer class by the Chinese remainder theorem. This picks one of the sixteen invertible refinements modulo 17 of the original class. [Arithmetic of a retained prime](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/ThinPrimeCriterion.lean#L29) · [Try the selection rule](../../boards/which-primes-stay.html)

## What a single prime measures

Fix the modulus $q$. For each character $\chi$ modulo $q$, write $E_\chi$ for its regularized entire L-function. For a complex point $s$, let $U(s)$ be the total zero multiplicity of all the $E_\chi$ there. Let $T_d(s)$ be the same count after twisting each character by the Legendre symbol of the fixed prime $d$. Orders add as ordinary nonnegative integers. The transform of the prime remainder has residue
$$
r_d(s)=\frac{U(s)-T_d(s)}{\varphi(q)\,s(1-s)}
$$
away from 0 and 1. The regularized functions are nonzero on $\operatorname{Re}s\ge1$, which handles the endpoint 1 directly. [Residue calculation](https://github.com/leanprover-community/riemann-hypothesis/blob/8c828edadfd659acdec2107f13ecf010284f919a/src/New/Reduction/Zeros/PrimeError.lean#L430)

Suppose $R_{d,q}(x)\le A x^{\beta-1}$ eventually, with $\beta>0$. Suppose also $T_d(x)\le U(x)$ for real $\beta<x<1$. The denominator has positive sign on that real interval, so each real residue there is nonnegative. Above 1 both counts vanish. Landau's lemma now forces the residues throughout $\operatorname{Re}s>\beta$ to vanish. Hence **$U(s)=T_d(s)$ at every such point**. For example, totals of two can still come from the individual counts $(2,0)$ and $(0,2)$. Selecting a twist with no zero at the target supplies the missing fact $T_d(s)=0$. Equality then forces each original multiplicity to be zero. This is the step proposed in the community pull request. [Fixed-prime comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/b662ad992da66e792e5e31529980ef321373d742/src/New/Reduction/Zeros/Criterion.lean#L41) · [Community PR #9704](https://github.com/leanprover-community/riemann-hypothesis/pull/9704)

The real-sign condition matters. For $0<\beta<\gamma<1$, the elementary function $E(v)=-e^{(\gamma-1)v}$ satisfies the one-sided upper bound with $A=0$. Its transform on the right is $-1/(s-\gamma)$, with real residue $-1$. A one-sided upper bound can coexist with a pole of that sign.

## Which primes may be omitted?

For fixed $\beta>1/2$ and height $H$, call a prime bad if a twisted character has a zero with $\operatorname{Re}s\ge\beta$ and $|\operatorname{Im}s|\le H$. The community zero-density theorem bounds the number of bad primes in the admissible class up to $X$ by a constant times
$$
 X^\alpha,\qquad \alpha=1-\frac{\beta-1/2}{18}.
$$
The constant may depend on the box. If the selected count is **not** $O(X^\alpha)$, the bad set cannot contain every selected prime. At $\beta=3/4$, for instance, the comparison is against $X^{71/72}$. Taking $H=|\operatorname{Im}\rho|$ gives one prime whose twists vanish nowhere in the box, including on the required real interval. The remainders are still measured at the original modulus $q$. [Community zero-density estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/8c828edadfd659acdec2107f13ecf010284f919a/src/Lib/Analytic/QuadraticTwist.lean#L737) · [Selection from a pool](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/SelectedTwistPrimes.lean#L29)

A pool with divergent $\sum \log(p)/p$ exceeds every fixed sublinear power bound. This already allows a single invertible congruence subclass. The dyadic rule goes further. Its surviving weight converges, and its count still exceeds every fixed sublinear power bound along arbitrarily large cutoffs. Here is the reason.

1. Each prime in block $k$ contributes at most $(k+1)\log(2)/2^k$. The quota therefore limits the whole block to $\log(2)/(k+1)^2$. Adding these bounds gives a finite total. [Block estimate](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/DyadicTwistSample.lean#L68) · [Summability](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/DyadicTwistSample.lean#L86)
2. Suppose the kept count were at most $C X^\alpha$ eventually for some $\alpha<1$. At $X=2^{k+1}$ this is less than the block quota for all sufficiently large $k$. Indeed $2^{(1-\alpha)k}$ eventually beats the cubic in $k$. If the quota had filled even once in one of those blocks, that block alone would exceed the assumed bound. [Quota growth](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/DyadicTwistSample.lean#L106)
3. Consequently every eligible prime in every sufficiently large block would have been kept. The full invertible progression has divergent $\sum\log(p)/p$ by Dirichlet's theorem. Its tail would now have finite weight by step 1. This contradiction proves the count claim. One fixed list works as $\beta$ decreases toward $1/2$ and as the requested height grows. [Exact argument](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/DyadicTwistSample.lean#L176) · [Divergence in the original progression](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/SelectedTwistPrimes.lean#L126)

**The weight can be as close to zero as you choose.** Start the same list after a numerical cutoff $K$. Deleting the first $K$ integers changes any cumulative count by at most $K$. The remaining list still passes every required counting test. Its weight tends to zero as $K$ grows, because the original log-weight series converges. Each such tail contains a prime, whose individual weight is positive. The Lean theorem carries genuine summability, strict positivity, a total below the chosen budget, and the implication to RH for the very same cutoff. [Positive weight and the final implication](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/SmallPrimeBudget.lean#L109)

There is also an explicit pencil bound for choosing a cutoff. Start at $K=2^J$ with $J\ge1$. The block estimate gives total weight at most $\log(2)/J$, since $1/(k+1)^2\le 1/k-1/(k+1)$ for $k\ge J$. Thus a budget of $0.001$ can use $J=1000$. Choosing $K$ uses no information about the target zero.

A finite list cannot meet this counting test at $\beta=3/4$. Its count stays bounded. The argument establishes how little a sufficient list can weigh. It allows the successful witness prime to change with the height.

## What reaches RH

The premise is explicit. For each retained auxiliary prime $d$ and each $\epsilon>0$, there must be a constant $A_{d,\epsilon}$ and a cutoff beyond which
$$
 R_{d,18480}(x)\le A_{d,\epsilon}\,x^{-1/2+\epsilon}.
$$
Here $R_{d,q}$ still contains the full weighted sum over prime powers $n\equiv1\pmod q$. Selecting $d$ changes which remainder estimates must be supplied. Every summand in a selected remainder keeps its original weight. [Exact premise](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/ThinPrimeCriterion.lean#L42)

Choose $1/2<\beta<\operatorname{Re}\rho$. The selected prime and the fixed-prime comparison give nonvanishing for every character modulo 18,480 at $\rho\ne1$. Inducing the trivial character from modulus 1 gives the required nonvanishing of zeta. The functional-equation symmetry then yields Mathlib's actual proposition. This implication loads without the community's final theorem or its large arithmetic estimate. A separate Lean file supplies the premise using the community's existing all-prime estimate and obtains bare `RiemannHypothesis`. That file depends on the substantial arithmetic of the public proof. The contribution here is the sampling reduction. The [dependency reader](trace_inputs.lean) follows types and available proof bodies from each statement. Run it with `lake env lean /path/to/trace_inputs.lean` in the pinned research checkout to see the named inputs reached by each route. [Conditional implication](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/ThinPrimeCriterion.lean#L87) · [Separate application](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/ThinPrimeCommunityApplication.lean#L24) · [Existing arithmetic estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/8c828edadfd659acdec2107f13ecf010284f919a/src/New/Reduction/OneSidedBound.lean#L213)

## The cutoff can be sampled too

There are two different inputs to a remainder measurement, the auxiliary prime $d$ and the real cutoff $x$. For the actual smoothed remainder the community proves
$$
 |R_{d,q}(z)-R_{d,q}(y)|\le 13\,\frac{z-y}{y}\qquad(1\le y\le z).
$$
Given a real $x\ge1$, take the next square $m^2$, with $m=\lceil\sqrt{x}\rceil$. Then $x\le m^2$ and $m^2-x\le2\sqrt{x}+1\le3\sqrt{x}$. The reading can move by at most $39/\sqrt{x}$ on the way to that square. [Variation estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/8c828edadfd659acdec2107f13ecf010284f919a/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L121) · [Square spacing](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/SquareSample.lean#L22)

Suppose the requested bound holds at all sufficiently large squares for each positive exponent allowance. To extend it to a real $x$, use the square estimate with $\delta=\min(\epsilon,1/4)$. The exponent $-1/2+\delta$ is negative, so the larger argument $m^2$ makes this term smaller. Both it and the interpolation cost are bounded by a constant times $x^{-1/2+\epsilon}$. In the other direction, an eventual bound at real cutoffs holds along the squares because $m^2$ tends to infinity. This gives an equivalence for each pool of auxiliary primes. Combining it with the quota proof gives one fixed tail of arbitrarily small positive weight on which the square-only assumptions imply Mathlib RH. A separate application supplies those assumptions from the published community estimate. [Square-sampling equivalence](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/SquareSample.lean#L81) · [Sparse squares imply RH](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/SquareSample.lean#L91) · [Application of the community bound](https://github.com/Grativy6/riemann-hypothesis/blob/33d4f2eab9435a4bbcaa9cfd12f12fa37f7a5494/src/New/Reduction/Zeros/ThinPrimeCommunityApplication.lean#L29)

Why squares? The spacing between consecutive squares has exactly the order this interpolation argument can afford. One can test the limit on paper. For $x\ge1$, let $R(x)$ be the distance from $\log x$ to the set $\{3\log n:n\ge1\}$. Distance to a set is 1-Lipschitz, so this $R$ satisfies the same kind of variation estimate, with constant one, since $\log(z/y)\le(z-y)/y$. It vanishes at every cube. At the geometric midpoint $x_n=(n(n+1))^{3/2}$, its value is $\frac32\log(1+1/n)$, of order $x_n^{-1/3}$. For $\epsilon<1/6$ that exceeds any fixed multiple of $x_n^{-1/2+\epsilon}$ as $n$ grows. This counterexample describes the limit of the variation estimate alone. Any argument using cubes for the actual prime remainder would need another arithmetic property. The continuation uses its nonnegative prime weights and proves that even fourth powers suffice. [Read the next result](where-prime-powers-bend.md).

## A finite walk down the list

The board computes real primes in blocks below $2^{21}$. The class 7 modulo 8 makes the cutoff visible at small scales. In $[32{,}768,65{,}536)$ it contains 773 primes and the quota is eight. The eighth is 33,023 and the ninth is 33,071. The actual refined class for RH has only one prime below $2^{21}$, so this finite window illustrates membership there. The argument about all large blocks is the proof in steps 1–3. [Reproduce the finite controls](check_thin_prime_sample.py)

| Eligible class | Primes below $2^{21}$ | Kept | First kept |
| --- | ---: | ---: | ---: |
| 7 modulo 8 | 38,934 | 267 | 2,063 |
| 9,239 modulo 18,480 | 33 | 33 | 9,239 |
| 194,039 modulo 314,160 | 1 | 1 | 1,764,839 |

Chris Pang's PAL and FRONT work supplied the question of which marks must survive while the measuring frame stays fixed. The community repository credits Levent Alpöge and Claude for its proof. Its remainder, twist and zero-density theorems supply the arithmetic inputs used here. Mathlib supplies the prime-progression divergence and the zeta target. Tau Ceti's sparse-set theorem supplies the logarithmic summability estimate for power-saving sets. Existing proposals use Tau Ceti for the auxiliary-prime choice and the Landau step. The research branch adds the fixed quota, its proof in both directions, and the sparse conditional implication. [Community source](https://github.com/leanprover-community/riemann-hypothesis/blob/8c828edadfd659acdec2107f13ecf010284f919a/src/Main.lean) · [Tau Ceti sparse sets](https://github.com/TauCetiProject/TauCeti/blob/2a9233e5be32675476ae438bef6f6dd4ba93eb64/TauCeti/Analysis/PSeries/Sparse.lean) · [Prime selection PR #9059](https://github.com/leanprover-community/riemann-hypothesis/pull/9059) · [Landau PR #6210](https://github.com/leanprover-community/riemann-hypothesis/pull/6210) · [Both endpoints of an exponential tail](bilateral-even-moments.md)

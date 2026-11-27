# Where prime powers bend

Christopher Daniel Pang and Hearthline · 27 November 2026

Three adjacent readings of the smoothed prime remainder determine exactly how much arithmetic weight sits at the middle integer. With a suitable modulus, even the **sign** of the middle reading’s displacement from a particular chord tells whether the weight is present. This leads to a stronger sampling result. On the fixed light prime list from the [previous paper](README.md), the RH implication can read cutoffs at fourth powers. [Recover the weight](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/PrimeCutoffRamps.lean#L151) · [Read only its presence](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/CutoffSign.lean#L87) · [Fourth-power criterion](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/PowerGridCriterion.lean#L178)

## Put a finger on one bend

Fix an auxiliary prime $d$ and a positive modulus $q$. In the community construction an integer $n\equiv1\bmod q$ receives weight $\lambda_n=\Lambda(n)(1-(n/d))$. Other integers receive zero. The Legendre symbol takes values $-1,0,1$, so the weights are nonnegative. For the observed remainder $R(x)=R_{d,q}(x)$, form
$$
  F(x)=x\left(R(x)+\frac{\log x}{\varphi(q)}+c_{d,q}\right)
      =\sum_{n\ge1}\frac{\lambda_n}{n}(x-n)_+,\qquad x>0 .
$$
Here $(u)_+=\max(u,0)$. Only $n<x$ contributes. Each surviving term starts at $n$ and then rises in a straight line. [Original positive-part formula](https://github.com/leanprover-community/riemann-hypothesis/blob/8c828edadfd659acdec2107f13ecf010284f919a/src/New/Reduction/Zeros/PrimeError.lean#L214) · [Exact ramp representation](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/PrimeCutoffRamps.lean#L25)

For any integer $m\ge2$,
$$
 \boxed{\lambda_m=m\,[F(m+1)-2F(m)+F(m-1)].}
$$
A ramp starting earlier is straight across the three readings. A ramp starting later contributes nothing to their second difference. The one starting at $m$ contributes $\lambda_m/m$. The unknown constant $c_{d,q}$ adds a straight line $c_{d,q}x$ to $F$ and cancels too. [Three-reading identity](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/PrimeCutoffRamps.lean#L89)

For $d=7,\ q=8$, the first nonzero mark is **17**. It carries $2\log17$. At **25** the weight is zero. The Legendre symbol of the square of a prime different from 7 is one. At **49**, the symbol is zero and the square carries $\log7$. More generally the recovered weight at $p^e$ agrees with the existing formal-group exponent rule. It is $2\log(p)$ times the local place weight when both the exponent and the congruence qualify. In our 18,480 frame the retained auxiliary prime 1,764,839 has weight $\log(1{,}764{,}839)$ at its square 3,114,656,695,921. [First bend](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/PrimePowerBends.lean#L63) · [Formal-group comparison](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/PrimePowerBends.lean#L23) · [Every retained prime’s even powers](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/PrimePowerBends.lean#L92)

[Move the middle point or widen the gap](../../boards/where-prime-powers-bend.html). The plot removes the incoming straight line so the bend is visible. Its size relative to the chord is unaffected by that subtraction.

## What survives between more distant readings?

Take $0<y\le x\le z$, with $y<z$. Let $a=(z-x)/(z-y)$ and $b=(x-y)/(z-y)$. Then $x=ay+bz$. There are two natural pairs of endpoint weights:
$$
 Q=(a,b),\qquad P=(ay/x,\;bz/x).
$$
Both pairs sum to one. The first interpolates $x$ between $y,z$. The second interpolates $1/x$ between $1/y,1/z$. Changing from one to the other contributes the two-point relative entropy, in natural logarithms,
$$
 D(P\Vert Q)=P_1\log(y/x)+P_2\log(z/x).
$$
The formal statement uses Mathlib’s measure-theoretic `klDiv` on two probability measures. The proof constructs the second law by reweighting the first and evaluates its Radon–Nikodym derivative. [The two probability measures](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/CutoffEntropy.lean#L65) · [Mathlib definition](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/InformationTheory/KullbackLeibler/Basic.lean)

The exact signed reading is
$$
 R(x)-P_1R(y)-P_2R(z)
 =\frac{D(P\Vert Q)}{\varphi(q)}
   -\frac1x\sum_{y<n<z}\frac{\lambda_n}{n}
        \min\{a(n-y),\,b(z-n)\}.
$$
Each interior integer contributes according to its distances from both ends. At either endpoint its contribution is zero. With $a,b>0$, the total arithmetic cost vanishes exactly when every strictly interior integer has zero weight. This follows by applying the chord identity first to one ramp, then summing. [Exact entropy and arithmetic identity](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/CutoffEntropy.lean#L84) · [Single-ramp calculation](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/PrimeCutoffRamps.lean#L44) · [Equality criterion](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/PrimeCutoffRamps.lean#L118)

At adjacent integer endpoints $m-1,m+1$ the arithmetic term reduces to $\lambda_m/(2m^2)$. The entropy is strictly positive and at most $1/m^2$. Every positive arithmetic weight at $m\ge2$ is at least $\log 2>1/2$. For $\varphi(q)\ge4$ these facts settle the sign. The raw remainder lies **above** its reciprocal-weighted chord precisely when the middle weight is zero, and **below** precisely when the middle weight is positive. For $m=25$ the visible positive displacement is entirely the normalization charge. [Adjacent-point formula](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/CutoffSign.lean#L47) · [Uniform sign theorem](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/CutoffSign.lean#L87)

## Why fourth powers suffice

The one-sided upper estimate benefits from the sign of every interior arithmetic mark. Each one reduces the middle reading. If both endpoint remainders are at most $M$, then
$$
 R(x)\le M+\frac{(x-y)(z-x)}{\varphi(q)x^2}.
$$
One way to get this bound is to apply $\log t\le t-1$ at the two endpoint ratios. The resulting expression is the variance of a variable supported on $y,z$, divided by $x^2$. The exact entropy also has two-sided bounds
$$
  \frac{(x-y)(z-x)}{2xz}\ \le\ D(P\Vert Q)\
  \le\ \frac{(x-y)(z-x)}{2xy}.
$$
Indeed the second derivative of $u\log u$ on $[y,z]$ lies between $1/z$ and $1/y$. Subtract the corresponding quadratics and apply the chord inequality. [Upper transport of the actual remainder](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/PrimeCutoffChord.lean#L38) · [Entropy curvature bounds](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/CutoffEntropyBounds.lean#L64)

For $y=n^k\le x\le z=(n+1)^k$, $1\le k\le4$, the relative gap is $O(1/n)$. Its **square** is $O(1/n^2)$, which is $O(x^{-1/2})$ throughout these four grids. The Lean proof gives a common bound $225/\sqrt x$ for $(x-y)(z-x)/x^2$ when $n\ge1$. The endpoint values of $x$ are within a factor 16, enough to transport the factor $x^{-1/2+\epsilon}$ as well. Restricting a real bound to any of the grids gives the converse. The previous square argument used only the first-order variation estimate. Positivity of the actual prime weights supplies the quadratic gain. [Mesh constants](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/PowerGridCriterion.lean#L22) · [Real bounds from sampled bounds](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/PowerGridCriterion.lean#L81)

For every positive budget we can fix **one** infinite auxiliary-prime tail of genuinely convergent, strictly positive total weight below that budget. Each retained prime $d$ may be assigned any degree $k(d)\in\{1,2,3,4\}$. The only required arithmetic measurements are, for every $\epsilon>0$ and all sufficiently large integers $n$,
$$
 R_{d,18480}(n^{k(d)})\le A_{d,\epsilon}\,(n^{k(d)})^{-1/2+\epsilon}.
$$
The constant and eventual cutoff may depend on $d$ and $\epsilon$. Each reading uses the full prime-power sum in $R$. These hypotheses imply Mathlib’s `RiemannHypothesis`. The separate application uses the community’s existing arithmetic estimate to supply them and yields the bare proposition. [One tail for every allowed choice of grid](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/PowerGridCriterion.lean#L167) · [Application to the published arithmetic bound](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/PowerGridApplication.lean#L16)

## What fails at fifth powers?

There is a single explicit counterexample to extending this argument using positivity and integer knots alone. Draw $g(x)=x\log x$. Join its heights at consecutive fifth powers by straight segments to form $\widetilde F$. Its slopes increase because $g$ is convex. Each slope jump is a nonnegative mark at an integer knot. Put $\widetilde R(x)=\widetilde F(x)/x-\log x$ for $x>0$. Every fifth-power sample is zero. [Positive-ramp model and exact chords](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/FifthPowerCounterexample.lean#L65) · [Zeros on the whole grid](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/FifthPowerCounterexample.lean#L82)

At the midpoint of $n^5$ and $(n+1)^5$, the preceding lower curvature bound gives $\widetilde R(x)\ge1/(8192n^2)$ for $n\ge1$. Since $x$ has order $n^5$, every decay exponent above $2/5$ fails for this one function. In particular, samples on fifth powers all pass while the all-real estimate fails already at $\epsilon=1/20$. The constructed marks are freely chosen increasing-slope increments. For the actual prime remainder the identity identifies the precise remaining measurement. Write $W$ for the unnormalized interior tent sum. For any allowance $E$, the raw remainder sits at most $E$ above its reciprocal-weighted chord exactly when $W\ge x(D(P\Vert Q)/\varphi(q)-E)$. At consecutive fifth powers the next question is whether the arithmetic fills this much of the gap with $E=Cx^{-1/2+\epsilon}$. The continuation identifies the exact left and right count means and a sufficient local shortfall exponent. [Read the count calculation](what-a-fifth-power-gap-needs.md). [Lower bound](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/FifthPowerCounterexample.lean#L109) · [Full counterexample](https://github.com/Grativy6/riemann-hypothesis/blob/cb1d049f17b93e5fd7443fbc23da5b5103418803/src/New/Reduction/Zeros/FifthPowerCounterexample.lean#L219)

## The change submitted to the community proof

The same positive-part formula gives $R(x)-R(z)\le\log(z/x)/\varphi(q)$ when $0<x\le z$. Taking $z=\lceil x\rceil$ costs at most $1/x$. For exponents in $[-1,0]$, an integer estimate with coefficient $C$ therefore extends to real cutoffs with coefficient $C+1$. Applied to the integer coefficient $64\varphi(q_0)+3$, this yields $64\varphi(q_0)+4$. This contribution is the two-file upstream proposal. The reconstruction, entropy identity and grid theorems are on the separate research fork. [Community PR #9725](https://github.com/leanprover-community/riemann-hypothesis/pull/9725) · [Fixed-exponent transfer](https://github.com/leanprover-community/riemann-hypothesis/blob/3481d669d18a191aaab332365a645e5854a886df/src/New/Reduction/OneSidedBound.lean#L203)

Chris Pang’s PAL and FRONT work supplied the question about carrying a distinction through a change of frame, and the instruction to try both directions. This investigation started from the earlier square-grid result and the suggestion to inspect the remaining prime information. The community construction supplies the remainder, the prime weights and the hard arithmetic estimate. Its source credits Levent Alpöge and Claude. The finite controls recompute the weights, the direct sums and the logarithmic balance independently. Logarithms of positive rationals are kept as exact rational coefficient vectors indexed by ordinary primes. [Run the arithmetic controls](check_prime_power_bends.py) · [Trace the Lean dependencies](trace_cutoff_inputs.lean) · [Earlier reading](README.md)

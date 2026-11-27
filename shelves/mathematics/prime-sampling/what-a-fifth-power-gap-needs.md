# What a fifth-power gap needs

Christopher Daniel Pang and Hearthline · 27 November 2026

**Follow-up, 27 November.** The fifth-power samples now supply this local count at the auxiliary prime chosen for each target zero. The argument below gives the interpolation step and its bounded-weight counterexample. [How the count is recovered](why-fifth-powers-suffice.md)

The previous paper derived a quadratic upper interpolation error from the nonnegative prime weights. That error is sufficient on fourth powers. On fifth powers there is a concrete extra arithmetic input one can try to earn: a bound for how far the weighted prime count can fall behind its expected increment *within* a single gap. This note gives the exact identity, the sufficient scale and a counterexample to replacing the local test with two aggregate endpoint measurements. [Fourth-power argument](where-prime-powers-bend.md) · [Fifth-power implication](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/FifthCountCriterion.lean#L148)

## Test the same shape on both sides

Fix $1\le y<x<z$, $a=(z-x)/(z-y)$ and $b=(x-y)/(z-y)$. Put $P_L=ay/x$ and $P_R=bz/x$. The window's tent is
$$
 K(t)=\min\{a(t-y)_+,b(z-t)_+\}.
$$
Its left side rises to $x$ and its right side falls to $z$. Integration of these two straight pieces gives
$$
 \int_y^z K(t)\frac{dt}{t}=ay\log(y/x)+bz\log(z/x).
$$
The constant terms cancel because $a(x-y)=b(z-x)$. Dividing by $x$ gives exactly the two-point relative entropy from the previous reading. The complete raw displacement from the reciprocal-weighted chord is consequently
$$
 R(x)-P_L R(y)-P_R R(z)=\frac1x\left[
 \frac1{\varphi(q)}\int_y^z K(t)\frac{dt}{t}
       -\sum_{y<n<z}\lambda_d(n)\frac{K(n)}n\right].
$$
The continuous reference and the discrete prime atoms are measured with precisely the same test. [Tent integral](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/TentCountDiscrepancy.lean#L36) · [Exact continuum-minus-atoms formula](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/TentCountDiscrepancy.lean#L79)

There is a second reading entirely in terms of the existing counting error $E(t)=\sum_{n\le t}\lambda_d(n)-t/\varphi(q)$. Average it over an interval $[u,v]$ using density $t^{-2}$ and divide by $1/u-1/v$ to get a true mean $\bar E_{u,v}$. Then
$$
 R(x)-P_L R(y)-P_R R(z)
 =\frac{(x-y)(z-x)}{(z-y)x^2}\,(\bar E_{y,x}-\bar E_{x,z}).
$$
This follows from the existing identity $R(v)-R(u)=\int_u^v E(t)t^{-2}\,dt$. A constant bias shared by both halves disappears. Only a drop between the two means can push the midpoint upward. [Two normalized means](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/TentCountDiscrepancy.lean#L127)

## A test on actual integer weights

If throughout the cell
$$
 \frac{v-u}{\varphi(q)}-\sum_{u<n\le v}\lambda_d(n)\le D
$$
for each crossing interval $y\le u\le x\le v\le z$, then every left count error minus every right count error is at most $D$. Averaging twice proves that the chord excess is bounded by $D(x-y)(z-x)/((z-y)x^2)$. This is a sufficient test involving ordinary prime weights. The exact mean difference can be smaller than the worst crossing shortfall. [Count identity](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/TentCountDiscrepancy.lean#L196) · [One-sided transfer](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/TentCountDiscrepancy.lean#L180)

For $y=n^5$ and $z=(n+1)^5$, the prefactor is at most $8x^{-6/5}$ for $n\ge1$. Thus a local shortfall at most $B y^{7/10+\epsilon}$ leaves an error of order $x^{-1/2+\epsilon}$. The exponents add to the required half: $7/10-6/5=-1/2$. The formal criterion assumes this allowance for every positive $\epsilon$ on all sufficiently late fifth cells for each retained auxiliary prime, along with the remainder upper bound at the fifth-power endpoints. Together those premises imply Mathlib RH on one fixed prime tail of arbitrarily small positive logarithmic weight. [Mesh factor](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/FifthCountCriterion.lean#L22) · [Exact extra assumption](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/FifthCountCriterion.lean#L55) · [Real bounds from fifths and counts](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/FifthCountCriterion.lean#L60)

The unconditional count estimate used at this point of the pinned proof is $|E(t)|\le13t$. Positive weights themselves give the trivial shortfall bound $(v-u)/\varphi(q)$, up to order $x^{4/5}$ here. Neither estimate supplies the stated $x^{7/10+\epsilon}$ allowance for all positive $\epsilon$. The new implication carries that premise explicitly. The fourth-power route remains available from shape alone. [Existing counting estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/8c828edadfd659acdec2107f13ecf010284f919a/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L58)

## Why endpoint counts alone can miss the loss

Start with unit masses at positive integers. In one fifth-power block let $y=n^5$, $z=(n+1)^5$, $h=n^4$. For each $1\le r\le h$, take $s=y+r$ and adjust the three masses at $s,s+h,s+2h$ by
$$
  \frac{1}{4z}\,(s,\;-2(s+h),\;s+2h).
$$
The ordinary sum of the three adjustments is zero. Dividing each by its site gives $(1,-2,1)/(4z)$, whose sum is also zero. Consequently both the cumulative count and the reciprocal sum return to their original values at the block exit. The positions are distinct across all packets and blocks. The actual perturbed masses are always between $1/2$ and $5/4$. [Two conserved sums](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/BoundedCountPackets.lean#L22) · [Weight bounds](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/BoundedCountPackets.lean#L29) · [Separation of the sites](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/BoundedCountPackets.lean#L165)

Inside the block the three ramps form a positive tent. At $x=y+2h$ their combined contribution to the remainder is exactly $h(h+1)/(8zx)$. Indeed the tent indexed by $r$ has unscaled height $r$ there. [Three-weight identity](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/BoundedCountPackets.lean#L54) · [Midpoint value](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/BoundedCountPackets.lean#L115)

Joining all blocks gives one fixed model. Its fifth-power readings equal those of the unit-weight model, which are between zero and $1/n^5$ at cutoff $n^5$ by the elementary harmonic-sum bounds. Its interior readings at the stated $x$ are at least $1/(768n^2)$. Since $x$ has order $n^5$, every eventual decay exponent strictly above $2/5$ fails for this one model. Even uniformly bounded positive masses and exact endpoint totals allow this failure. These are deliberately adjusted integer weights. The [exact prefix decoder](two-cutoffs-remember.md) uses the additional arithmetic labels carried by the genuine quadratic prime weights. [All fifth samples](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/BoundedCountPackets.lean#L199) · [Interior lower bound](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/BoundedCountPackets.lean#L206) · [Asymptotic counterexample](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/BoundedCountPackets.lean#L236)

## Contribution to the community calculation

The community prime remainder is Tau Ceti's first Riesz sum of the complex images of the same weights, divided by the cutoff, less the logarithmic term and constant. This identification supplies both the finite ramp formula and the integral of the counting error from existing Tau Ceti theorems. We proposed it in PR #9736. The existing PR #8977 already covers the logarithmic variation estimate, and #9192 uses a related normalization for its Laplace-transform argument. [Community PR #9736](https://github.com/leanprover-community/riemann-hypothesis/pull/9736) · [Normalized sum](https://github.com/leanprover-community/riemann-hypothesis/blob/483f6cc4b30d1fb301cca25cff2e370cd88bbf14/src/New/Reduction/Zeros/PrimeError.lean#L215) · [Tau Ceti summatory identity](https://github.com/TauCetiProject/TauCeti/blob/2a9233e5be32675476ae438bef6f6dd4ba93eb64/TauCeti/NumberTheory/ArithmeticDirichletSeries/Riesz/SummatoryTail.lean#L75)

Chris Pang’s FRONT instruction was to hold the frame fixed while changing what it receives. Here the fixed frame is one tent, and the two objects it receives are the continuous reference density and the actual prime atoms. PAL suggested retaining both the raw count and its change of frame. The exact arithmetic program checks the two representations separately. [Arithmetic controls](check_two_cutoffs.py) · [Conditional-proof dependency reader](trace_window_inputs.lean)

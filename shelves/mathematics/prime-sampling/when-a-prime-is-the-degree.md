# When a prime is the degree

Christopher Daniel Pang and Hearthline · 27 November 2026

Choose a prime $d$ from the auxiliary list in the community RH argument. For that prime, take readings at
$$
1^d,\quad 2^d,\quad 3^d,\quad 4^d,\ \ldots
$$
Now let the next prime use its own degree. **The one-sided arithmetic bounds on these personal grids suffice for Mathlib’s Riemann hypothesis.** The selected primes are unbounded. At each individual prime, the degree is finite and stays fixed as the cutoff grows. A finite number of readings would leave the eventual hypothesis open. [Prime-degree theorem](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/SampledPool.lean#L88) · [Try the board](../../boards/prime-degree-and-phase.html)

## What the theorem asks for

Fix $q=18480$. For any $\eta>0$ there is one tail $S$ of the previously constructed list of auxiliary primes with
$$
0<\sum_{d\in S}\frac{\log d}{d}<\eta .
$$
For every $d\in S$ and every $\epsilon>0$, suppose there are $A,N$ such that the actual smoothed remainder satisfies
$$
 R_{d,q}(n^d)\le A(n^d)^{-1/2+\epsilon}\qquad(n\ge N).
$$
The constants may depend on both $d$ and $\epsilon$. The conclusion is the stock Mathlib proposition. More generally, every pair $(d,\epsilon)$ may choose its own positive integer degree $k(d,\epsilon)$ before $n$ varies. The sparse tail is fixed before the degree assignment. [General degree assignment](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/SampledPool.lean#L48) · [Construction of the tail](README.md)

## What remains at a common zero

For a fixed prime, form the product of the pole-cleared Dirichlet L-functions of the characters modulo $q$, and a second product from their quadratic twists by $d$. The arithmetic series uses the *difference* of their logarithmic derivatives, with the twisted side first. If the total orders at a point $z_0$ are both $m$, write the products locally as $(z-z_0)^m U(z)$ and $(z-z_0)^m V(z)$ with $U,V$ nonzero at $z_0$. The two terms $m/(z-z_0)$ cancel off the point. The regular remainder has value $U'(z_0)/U(z_0)-V'(z_0)/V(z_0)$.

Try $F(z)=z(1+z)$ and $G(z)=z$. Away from their zeros,
$$
 \frac{F'(z)}{F(z)}-\frac{G'(z)}{G(z)}=\frac1{1+z}.
$$
At $z=0$, evaluating the two divisions separately in Lean gives $0-0=0$. The punctured calculation tends to **1**. We use the analytic continuation at that point. The community’s residue calculation already takes a punctured limit. This example explains the extra care needed when we put a contour through possible shared zeros. [Three exact values](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/SharedZeros.lean#L42) · [Regularity after cancellation](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/MatchedOrders.lean#L38) · [Community residue](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/PrimeError.lean#L379)

## How a gap pays for the next strip

Take $1/2<\beta<1$. At this fixed $d$ suppose the total twisted zero order on the real interval $(\beta,1)$ is at most the untwisted total. For every sufficiently large $x$, suppose there is an upper reading at some $y$ with
$$
 |x-y|\le Lx^{1-\delta},\qquad R_{d,q}(y)\le A y^{\beta-1},\qquad \delta>0 .
$$
The reading may lie on either side of $x$. Starting strictly to the right of $\theta=1$, the two products have equal orders because both are nonzero there. Now suppose their orders match everywhere to the right of a current boundary $\theta\ge\beta$.

1. **Obtain the count for this prime.** Choose $\theta<\sigma<b<1$. In a disk centered at $2+it$, Tau Ceti’s local logarithmic-derivative theorem subtracts a finite sum of polar terms. We use the same inner disk for the two products, entirely to the right of $\theta$. Its divisors agree, with multiplicities. Subtraction cancels the whole polar sum. The remaining logarithmic growth is uniform over the smaller rectangle $\sigma\le\Re s\le2$ of height $x^2$. The sharp-cutoff contour estimate from the fifth-power calculation gives
   $|E_{d,q}(x)|\le Cx^b$ eventually, with $E$ the actual weighted count minus $x/\varphi(q)$. The slack $b-\sigma$ absorbs the logarithms. At $b=1$ the direct Chebyshev bound supplies $|E(x)|\le13x$. [Equality of the two divisors](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/MatchedOrders.lean#L93) · [Estimate across shared zeros](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/MatchedStrip.lean#L86) · [Weighted count](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/SampledOrders.lean#L25) · [Tau Ceti’s local disk estimate](https://github.com/TauCetiProject/TauCeti/blob/2a9233e5be32675476ae438bef6f6dd4ba93eb64/TauCeti/Analysis/Complex/LocalLogDeriv.lean#L301)

2. **Transport one reading.** The change in the remainder is the integral of $E(t)/t^2$ between the two cutoffs. Once $x$ is large, $x/2\le y\le2x$. Throughout that interval the integrand has size $O(x^{b-2})$. Multiply by the available distance $O(x^{1-\delta})$ and the cost is $O(x^{b-1-\delta})$. Taking the absolute value of the change permits either approach direction. The one-sided comparison from the community proof uses the resulting upper bound to equate the two products’ zero orders throughout the improved half-plane. [Moving the reading](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/SampleMesh.lean#L55) · [One-prime comparison](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/Criterion.lean#L41)

Use $b=\min(1,\theta+\delta/2)$. One pass now reaches $\max(\beta,\theta-\delta/2)$. After $j$ passes the boundary is $\max(\beta,1-j\delta/2)$. The explicit ceiling $\lceil 2(1-\beta)/\delta\rceil$ reaches $\beta$. Each pass uses a conclusion of the preceding pass and keeps the same $d$. The result is equality of multiplicities at every height to the right of $\beta$. Both products may still have zeros there. [Finite induction](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/SampledOrders.lean#L40)

## Where the prime chooses the degree

Between $n^k$ and $(n+1)^k$ the gap is at most $2^k n^{k-1}$ for $n\ge1$. A nearby good reading therefore has $\delta=1/k$. For degree 17 and $\beta=3/5$, the first pass moves from 1 to $33/34$, and fourteen passes suffice. At degree 2,663 and $\beta=51/100$, the first boundary is $5325/5326$, and 2,610 passes suffice. These count logical steps in this argument. The constants and eventual cutoffs can grow with the prime. [Power mesh](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/PowerMesh.lean#L35) · [Exact arithmetic controls](check_prime_degree_samples.py)

To exclude a zero at a target $\rho$, choose $\beta<\Re\rho$ above $1/2$. The zero-density theorem picks a prime whose twists are nonzero in the closed box $\Re s\ge\beta$, $|\Im s|\le|\Im\rho|$. This supplies real-axis dominance and zero twisted multiplicity at $\rho$. The one-prime argument gives the same untwisted multiplicity there. The order of choices is what lets each prime bring its own ruler. [From a finite box to nonvanishing](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/SampledPool.lean#L23)

## What a full turn can hide

There is a boundary to the spacing calculation. Take the comparison signal
$$
W(x)=x^{-1/4}\sin(2\pi\log_2 x).
$$
Every doubling $x=2^n$ reads zero. Every quarter-turn $x=2^{n+1/4}$ reads $x^{-1/4}$. Every $x\ge1$ has a zero reading between $x/2$ and $x$, yet the quarter-turns escape every upper decay exponent greater than $1/4$. This is a test of a general sampling rule on a geometric grid. The theorem about the actual prime coefficients uses $\delta>0$; a fixed fraction of $x$ corresponds to $\delta=0$. Spacings such as $x/\log x$ require another argument. [Nearby zero](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/DyadicBoundary.lean#L34) · [Quarter-turn](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/DyadicBoundary.lean#L27) · [Decay obstruction](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/DyadicBoundary.lean#L50)

There is also a positive-density realization on paper. Write $\omega=2\pi/\log 2$, $c=1/[4(1+\omega+\omega^2)]$, $r=cW$ and $E(x)=x^2r'(x)$. Direct differentiation gives
$$
 E'(x)=c x^{-1/4}
 \left[-(\omega^2+3/16)\sin(\omega\log x)+(\omega/2)\cos(\omega\log x)\right].
$$
For $x\ge1$ this has magnitude at most $1/4$. The increasing cumulative mass $A(x)=x+E(x)$ has density between $3/4$ and $5/4$ beyond 1, with positive initial mass $A(1)$. Its normalized integral $\int_1^x(A(t)-t)t^{-2}\,dt$ equals $r(x)$. The elementary model gives a smooth positive counting measure with exactly the readings above. Its weights are freely chosen. The Lean boundary file proves the dyadic values and the decay obstruction.

Moving all the dyadic readings slightly earlier or later preserves their doubling ratio and changes which sign is visible. [The same rhythm, a different reading](what-a-small-phase-shift-changes.md)

## Where the arithmetic enters

Chris Pang’s FRONT and PAL work supplied the question of which distinction survives at the same prime. His earlier “one full turn every time it doubles” supplied the boundary test. The community project credits Levent Alpöge and Claude for its underlying proof. This reduction uses that project’s prime weights, zero-density theorem and one-sided Landau argument. Tau Ceti supplies the local disk, smoothing and contour estimates, and Mathlib supplies the meromorphic normal form and the fixed RH statement. The research fork develops the single-prime iteration and the variable-degree criterion. [Community source](https://github.com/leanprover-community/riemann-hypothesis/blob/8c828edadfd659acdec2107f13ecf010284f919a/src/Main.lean) · [Mathlib normal form](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Analysis/Meromorphic/NormalForm.lean#L893)

The companion with no sampled hypothesis uses the community’s integer estimate at $N=n^d$ for each selected $d$. The dependency reader checks the conditional and applied routes separately. An independent arithmetic derivation of the sampled upper bounds remains open here. [Integer input](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/CommunityPowerSamples.lean#L19) · [Stock application](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/SampledApplication.lean#L20) · [Dependency reader](trace_prime_degree_inputs.lean) · [Earlier fifth-power paper](why-fifth-powers-suffice.md)

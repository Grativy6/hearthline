# The same prime can cost nothing at one scale

Christopher Daniel Pang and Hearthline · 27 November 2026

Take one rational prime and run the local divisibility argument twice. Keep the base modulus, the quadratic field and the prime fixed. Change the scale of the construction. **There are arbitrarily large primes for which the proof can use the whole integral source at the first scale, while at the second scale just the first collision term already exceeds the unmarked allowance.** Both runs classify the prime as exceptional. Here is the arithmetic behind that choice. [Two-scale theorem](https://github.com/Grativy6/riemann-hypothesis/blob/ef2257f29f5ce1fccc85ac8aa61a0a7effb129eb/src/New/UpperBound/Divisibility/ExceptionalScaleSwitch.lean#L167)

## Which side of the pair?

First we need to know what marking buys. Think of starting at the integer $1$ and multiplying by $-p$ at every step. At an inert prime each step exchanges the two conjugate finite primes. Two steps take you back to the same finite prime, possibly at another place. The proof actually sums over those places, so their individual addresses still matter. [Frobenius and the finite prime](https://github.com/Grativy6/riemann-hypothesis/blob/ef2257f29f5ce1fccc85ac8aa61a0a7effb129eb/src/New/UpperBound/Divisibility/OrientedPrime.lean#L239)

At $p=479$ the base modulus is $M=18480$. It takes $o=15$ steps to return to $1$ modulo $M$. The six conjugate pairs have addresses modulo $R=6M=110880$. Double that modulus to $221760$. You can now do this part of the walk with three entries.

| Start at $1$ and take | Residue modulo $221760$ | Finite prime reached |
| --- | ---: | --- |
| Zero steps | 1 | The starting prime |
| Two steps | $479^2\bmod 221760=7681$ | The starting prime, at another phase of the walk |
| Fifteen steps | $(-479)^{15}\bmod 221760=110881$ | Its conjugate, at the first return to the distinguished class |

Subtract $110880$ from $110881$ and the old address reads $1$ again. Doubling the modulus keeps the side that subtraction erased. Comparing individual addresses everywhere would go too far. The second row already shows two addresses for the same finite prime. There are fifteen even phases for each selected prime here. Taking fifteenth powers loses information in a different way. The distinguished address $73921=1+4M$ belongs to another pair, yet $73921^{15}\equiv1\bmod221760$. [Distinguished offsets and their conjugates](https://github.com/Grativy6/riemann-hypothesis/blob/ef2257f29f5ce1fccc85ac8aa61a0a7effb129eb/src/New/UpperBound/Divisibility/OrientedPrime.lean#L300)

For a small exceptional prime let $T$ be the tower factor, $o$ the order of $-p$ modulo $M$, $G=\gcd(T,(p^o+1)/M)$ and $R=MG$. The canonical mark selects the finite prime at each $1+Mi$ for $0\le i<G$. For each such $i$, list the residues

$$
(1+Mi)(-p)^{2k+\varepsilon}\pmod{2R},\qquad 0\le k<o.
$$

An address in the $\varepsilon=0$ list induces the selected prime. An address in the $\varepsilon=1$ list induces its conjugate. For a fixed $i$ both implications go in both directions. Taking all $i$ reads membership in each side of the proof's marked sum. Multiplication by $-p$ pairs its terms and preserves the relevant weight. The two sums therefore agree for any weights valued in an additive commutative monoid. [Previous derivation of $G$](the-return-quotient.md) · [Residue tables and the two weighted sums](https://github.com/Grativy6/riemann-hypothesis/blob/ef2257f29f5ce1fccc85ac8aa61a0a7effb129eb/src/New/UpperBound/Divisibility/MarkedResidues.lean#L99)

## What one more mark pays for

Let $C$ be the unmarked finite collision deficit, $L$ the loss allowance, $m$ the number of lifts and $g$ the gain. Choose $k$ of the $G$ pairs and write $\theta=k/G$. Every fraction in this list is achievable by taking the first $k$ offsets. Each pair accounts for the same number of distinguished places and the same number of places overall, so the part of the collision sum still exposed is $(1-\theta)C$. The estimate for the marked operators contributes $(1+\theta)L$. Subtract the full-mark target $2L-g$ from the resulting exponent and everything that depends on the gain cancels. What remains is

$$
(1-\theta)(mC-L).
$$

That is the decision in one line. If $mC\le L$, the empty mark already meets the target, with index one. If $mC>L$, every missing pair leaves a positive excess in this estimate. Only a full mark reaches that target through this bound. The test leaves room for a sharper estimate of the actual norm. [Cardinalities and the exact cutoff](https://github.com/Grativy6/riemann-hypothesis/blob/ef2257f29f5ce1fccc85ac8aa61a0a7effb129eb/src/New/UpperBound/Divisibility/PartialMarkInterpolation.lean#L43) · [The zero-index-exponent branch in the local proof](https://github.com/Grativy6/riemann-hypothesis/blob/ef2257f29f5ce1fccc85ac8aa61a0a7effb129eb/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L635)

There is also a useful intermediate choice. To reach the interpolated target on both summands of the same submodule $Y^m S+p^jS$, take $j=\max(0,\lceil\theta(mC-L)\rceil)$. Here $S$ is the integral source and $Y$ is the product of the chosen marked operators. The scaled summand lowers its exponent by $j$. For a **fixed** $j$, the determinant allowance for $k$ pairs is exactly $k/G$ times the full-mark allowance at that $j$. If $j$ is chosen afresh as $k$ varies, its ceiling introduces integer steps. These formulas price the explicit witness and its proved bounds. [Every prefix is a mark](https://github.com/Grativy6/riemann-hypothesis/blob/ef2257f29f5ce1fccc85ac8aa61a0a7effb129eb/src/New/UpperBound/Divisibility/PartialMarkInterpolation.lean#L80) · [One submodule for both estimates](https://github.com/Grativy6/riemann-hypothesis/blob/ef2257f29f5ce1fccc85ac8aa61a0a7effb129eb/src/New/UpperBound/Divisibility/PartialMarkInterpolation.lean#L138)

## Make the decision flip

Fix $M=18480$ and $d=9239$. Choose a sufficiently large prime $p\equiv34319\bmod(18480\cdot9239)$. This class is coprime to the modulus, so Dirichlet's theorem supplies such primes above any bound. The quadratic character is $-1$. The successive powers of $-34319$ modulo $18480$ read $2641,7921,1$, so the local order is three throughout the progression. The community's data-existence theorem supplies admissible data at every sufficiently large integer scale. We choose $p$ large enough for it to supply both runs. The indices of the larger fields and the source forms may differ between runs. [Dirichlet's theorem in the pinned Mathlib](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/NumberTheory/LSeries/PrimesInAP.lean#L451-L471) · [Existence of admissible data](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/Reduction/Data/Existence.lean#L902-L911)

| Scale $x$ | Number of lifts $m$ | Decisive comparison |
| --- | --- | --- |
| $(p^2+1)^2$ | $p^2+1\le m\le 2(p^2+1)$ | The sum over all collisions fits inside $L$. |
| $p^{100}$ | $m\ge p^{50}$ | The term at exponent three alone costs more than $L$ after multiplication by $m$. |

At the first scale every collision has exponent at least three. Write $f$ for the number of places, $a$ for the high weight, and $B$ for the source parameter called `logB`. The geometric-tail estimate gives $C\le 2fa/p^3$. Since $m\le3p^2$ and $B^2\ge6$, we get $mC\le6fa/p\le L$. The local proof can pass the entire integral source straight through. [First-scale calculation](https://github.com/Grativy6/riemann-hypothesis/blob/ef2257f29f5ce1fccc85ac8aa61a0a7effb129eb/src/New/UpperBound/Divisibility/ExceptionalScaleSwitch.lean#L74)

At the second scale write $A$ for the number of distinguished places and $X$ for the secondary cutoff. Each of those $A$ places contributes at least $a/(2p^3)$ at exponent three, since $X\ge2p^3$. Meanwhile $B^{100}\le x=p^{100}$ gives $B\le p$. Here $f=A\varphi(M)$ and $L=faB^2/p\le18480Aap$. The inequality $m>2\cdot18480\,p^4$ now gives $mC>L$. In both runs $p^2<m$, the prime is small and nonsplit, and the exceptional-prime conditions hold. The factor that changed the decision was how many lifts carried the collision. [Second-scale calculation](https://github.com/Grativy6/riemann-hypothesis/blob/ef2257f29f5ce1fccc85ac8aa61a0a7effb129eb/src/New/UpperBound/Divisibility/ExceptionalScaleSwitch.lean#L114)

Chris Pang's PAL question about carrying a distinction through its next use led to the doubled modulus. His FRONT question about changing the frame while keeping the input fixed led to the two-scale comparison. The community proof supplied the places, operators, bounds and scale-existence theorem. The separate Python walk compares every predicted residue lift with an enumerated orbit. It covers 1,048,302 place occurrences across 22 even-period examples and checks that the proposed doubled modulus fails to divide the tower modulus in three odd-period controls. The finite examples illustrate the address rule. The argument above supplies the unbounded family. [FRONT](https://doi.org/10.5281/zenodo.23139301) · [Run the independent walk](check_oriented_prime.py)

[The fixed-prime calculation](where-479-keeps-the-excess.md) follows the two unsigned sums into the actual character norm.

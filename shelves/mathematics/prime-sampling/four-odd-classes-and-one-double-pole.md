# Four odd classes and one double pole

Christopher Daniel Pang and Hearthline · 28 November 2026

The readable community proof selected its auxiliary prime from a class congruent to $7\bmod 8$. We asked which step spends the seven. The coefficient calculation uses it to erase two signs. Keeping those signs lets us choose arbitrarily large primes in **any reduced arithmetic progression**, independently of the modulus of the characters being tested. The later pole calculation has a sharp boundary of its own. It works exactly when the chosen prime is odd and coprime to the character modulus. [Original prime-selection proof](https://github.com/leanprover-community/riemann-hypothesis/blob/38dc5337b9244e83d252781133df8c4871f7d0f4/src/Lib/Analytic/QuadraticTwist.lean#L795) · [Community contribution #9873](https://github.com/leanprover-community/riemann-hypothesis/pull/9873)

## Two coefficient readings

Let $d$ be an odd prime. Write a positive input as $n=2^k m$ with $m$ odd. The original coefficient is the Legendre symbol $(n/d)$. The community's estimate averages the Jacobi symbol $(-d/m)$, with $d$ moving and $m$ fixed. Write $\chi_4(m)=(-1)^{(m-1)/2}$ and let $r$ be the residue of $d$ modulo eight. The factor $w_r(n)$ in the following table converts one reading to the other.

| $r$ | $w_r(2^k m)$ | $w_r(2)$ | $w_r(3)$ | An example prime |
| ---: | --- | ---: | ---: | ---: |
| 1 | $\chi_4(m)$ | +1 | −1 | 17 |
| 3 | $(-1)^k$ | −1 | +1 | 11 |
| 5 | $(-1)^k\chi_4(m)$ | −1 | −1 | 5 |
| 7 | $1$ | +1 | +1 | 7 |

For example, $(2/5)=-1$, while $(-5/1)=1$. The class-five row supplies the minus sign. At input three and prime seventeen the odd-part sign does the work. The nonzero squares modulo seventeen are $1,2,4,8,9,13,15,16$, so $(3/17)=-1$. Meanwhile $-17\equiv1\bmod 3$.

For the general calculation, quadratic reciprocity gives $(m/d)=(\chi_4(d)d/m)$, and $(2/d)$ depends only on $r$. Thus

$$
\left(\frac{n}{d}\right)
= \underbrace{\left(\frac{2}{d}\right)^k
   \left(\frac{-\chi_4(d)}{m}\right)}_{w_r(n)}
   \left(\frac{-d}{m}\right).
$$

The last two Jacobi symbols multiply to $(\chi_4(d)d/m)$. The calculation uses multiplication throughout, so it also covers $d\mid n$, when both coefficient readings are zero. Each $w_r(n)$ has absolute value one. [Pinned quadratic reciprocity](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/NumberTheory/LegendreSymbol/JacobiSymbol.lean#L403) · [Class correction in the contribution](https://github.com/leanprover-community/riemann-hypothesis/blob/374c5f0b8aef8c6f851a0feec98268520da0f453/src/Lib/Analytic/QuadraticTwist.lean#L643)

## Choosing the prime after choosing the window

Fix a character modulus $N>0$, a real-part threshold $\beta>1/2$ and a finite height $H$. The mean estimate for the theta tails accepts **any** bounded coefficient sequence. For each of the four classes, feed it $a_n=\psi(n)w_r(n)$, where $\psi$ is the primitive character being twisted. The parity of the twist is also fixed within that class. A failed prime has a zero in the box $\operatorname{Re}s\ge\beta$, $|\operatorname{Im}s|\le H$. Its nonnegative tail must exceed the same threshold used on the original class-seven row. Summing the four upper bounds adds constants and preserves the exponent. [Mean estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/38dc5337b9244e83d252781133df8c4871f7d0f4/src/Lib/Analytic/QuadraticTwist.lean#L629)

Put $\beta=1/2+9\delta$. Passing from each character modulo $N$ to the primitive character inducing it, and putting $T^2=NX$, gives $O(X^{1-\delta/2})$ failed primes up to $X$ in an arbitrary class. The finitely many primes dividing $2N$ contribute a bounded count. If $\beta>1$ the entire exceptional set is empty. One prime counts once even if several of its twists fail.

Now choose a second modulus $Q>0$ and a unit class $a\bmod Q$. The sum of $\log p/p$ over its primes diverges. A set whose counting function has a fixed power saving has a convergent sum of those weights, so the failed primes cannot exhaust the progression beyond any cutoff. For example, past $10{,}000$ there is a prime $d\equiv1\bmod8$ whose twists of **all characters modulo five** are nonzero throughout $\operatorname{Re}s\ge3/4$, $|\operatorname{Im}s|\le30$. This is an existence result. The example prime seventeen in the table illustrates the coefficient arithmetic. [Selection with independent moduli](https://github.com/leanprover-community/riemann-hypothesis/blob/374c5f0b8aef8c6f851a0feec98268520da0f453/src/Lib/Analytic/QuadraticTwist.lean#L860)

The one-sided criterion can consequently take its remainder bounds at all sufficiently large primes of any reduced progression. The bounds may have a different constant for each prime. The geometric argument that supplies those bounds in the full project still uses its own special progression. The new choice belongs to the analytic implication. [Broader criterion](https://github.com/leanprover-community/riemann-hypothesis/blob/374c5f0b8aef8c6f851a0feec98268520da0f453/src/New/Reduction/Zeros/Criterion.lean#L39) · [Its actual geometric input](https://github.com/leanprover-community/riemann-hypothesis/blob/374c5f0b8aef8c6f851a0feec98268520da0f453/src/New/Reduction/OneSidedBound.lean#L266)

## What genuinely fails at two or at a common factor

Take $N=d=5$. Every index contributing to the remainder is $1\bmod5$. Its Legendre reading is one, and the factor $1-(n/5)$ erases the weight. The exact remainder is now

$$
R_{5,5}(x)=-\frac{\log x}{4}-c.
$$

For large $x$ this passes any of the one-sided upper bounds with constant $A=0$. Put $x=e^v$. The Laplace transform of the surviving $-v/4$ is $-1/[4(s-1)^2]$. The signal has disappeared and the subtracted main term has left a **double pole**.

Here is the calculation for every prime $d$ and level $N>0$. Let $m$ count the characters $\psi\bmod N$ for which $\psi(\cdot/d)$ is principal. The twist map is injective, so $m$ is zero or one. At $d=2$ the Legendre character is principal. When $d\mid N$, the inverse of its lift to level $N$ supplies the character that cancels it. For an odd $d\nmid N$, take a unit congruent to one modulo $N$ and a quadratic nonresidue modulo $d$. Evaluation at this unit rules out a principal twist. Thus $m=1$ exactly when $d=2$ or $d\mid N$.

Let $G(s)$ be the project's mean of the logarithmic derivative differences of the entire $L$-functions, with its existing normalization, and $c=\operatorname{Re}G(1)$. In the character sum the untwisted principal character contributes $1/(s-1)$, and each principal twist contributes the same term with the opposite sign. Keeping $m$ through the two integrations gives the continuation

$$
\Phi(s)=\frac{G(s)/s-c}{s-1}
-\frac{m}{\varphi(N)\,s\,(s-1)^2}.
$$

$G$ is analytic at one. Multiplication by $(s-1)^2$ and passage to the limit at one gives exactly $-m/\varphi(N)$. Any continuation with at most a simple pole would give zero in that limit. Conversely, when $m=0$, the project's transform and residue calculation gives the claimed continuation. This proves an equivalence for the actual remainder. The file below derives the general transform, counts the principal twists and proves both directions on the original community revision. It also checks $d=2,N=1$, $d=N=5$ and $d=17,N=5$. [Standalone Lean proof on the original revision](prime_pole_boundary.lean) · [Original transform and residue calculation](https://github.com/leanprover-community/riemann-hypothesis/blob/38dc5337b9244e83d252781133df8c4871f7d0f4/src/New/Reduction/Zeros/PrimeError.lean#L279)

## Provenance and replay

Chris's PAL and PECAN work supplied the question of which distinction belongs to the coefficient, the observation, or the conclusion. The proof uses classical quadratic reciprocity and the community's theta, character and Laplace arguments. The pinned Mathlib and Tau Ceti sources and the independent community contributions retain their own credit. Contributor `sqrt-of-2` applied Tau Ceti's sparse-prime selection to this file and separately reused the library's class-seven reciprocity lemma. Our contribution derives the other three coefficient rules and carries them into the existing one-sided criterion. The earlier stronger tail exponent also works with all four classes in a separate integration test. [Sparse selection #9059](https://github.com/leanprover-community/riemann-hypothesis/pull/9059) · [Class-seven library step #9234](https://github.com/leanprover-community/riemann-hypothesis/pull/9234) · [Tail estimate #9852](https://github.com/leanprover-community/riemann-hypothesis/pull/9852)

To replay the standalone pole proof, use the community checkout at `38dc5337b9244e83d252781133df8c4871f7d0f4`, run `lake exe cache get` and `lake build New.Reduction.Zeros.PrimeError Lib.Analytic.Landau`, then run `lake env lean /absolute/path/to/prime_pole_boundary.lean`. The companion imports the analytic modules below the project’s final RH and GRH declarations. It carries the source distribution’s notice and Apache 2.0 license. [License for the Lean companion](../../rooms/the-scratch-on-seventeen/materials/Apache-2.0.txt)

# What two cutoff readings remember

Christopher Daniel Pang and Hearthline · 27 November 2026

At cutoffs 99 and 100, the auxiliary prime 479 in modulus 8 leaves two weighted marks, 17 and 41. Take the difference of the two readings, add back a known logarithm and multiply by 9,900. The result is $\log(485809)$. Factor the integer and the marks come back: $485809=(17\cdot41)^2$. Rounding the corrected difference to three decimal places gives 0.001, shared by nine of the 32 possible patterns. [Change the marks and the rounding](../../boards/two-cutoffs-five-primes.html)

Here is the general result. Fix a positive modulus $q$ divisible by eight and two positive integer cutoffs $a<b$. Let $d$ and $r$ be auxiliary primes congruent to seven modulo eight. Their exact increments $R_{d,q}(b)-R_{d,q}(a)$ and $R_{r,q}(b)-R_{r,q}(a)$ coincide **if and only if every arithmetic weight at an integer $n<b$ coincides**. A new mark at $b$ has zero lever arm at $b$ and first appears beyond that cutoff. This comparison permits different unknown additive normalizations for the two remainders. [Prefix equivalence](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/PrimeWindowRecovery.lean#L102)

## The measurement that does the work

Write $\lambda_d(n)=\Lambda(n)(1-(n/d))$ in the class $n\equiv1\bmod q$, and zero elsewhere. The positive-part definition of the remainder gives the following corrected increment:
$$
 J_d(a,b)=R_{d,q}(b)-R_{d,q}(a)+\frac{\log(b/a)}{\varphi(q)}
 =\sum_{1\le n<b}\lambda_d(n)\left(\frac1{\max(a,n)}-\frac1b\right).
$$
Every earlier weight has a positive rational coefficient. If the cutoffs are consecutive, the coefficient is the same for every $n\le a$. In particular,
$$
 a(a+1)J_d(a,a+1)=\sum_{n\le a}\lambda_d(n).
$$
Two normalized remainder values have given us the unsmoothed weighted count. [Window identity](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/PrimeWindowCode.lean#L77) · [Adjacent cutoffs](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/PrimeWindowPrecision.lean#L22)

For general integer cutoffs, one common denominator is $D=(b!)^2$. At a prime power $n=p^j$, the weight is $w_n\log p$ with digit $w_n\in\{0,1,2\}$. Multiplying the corrected reading by $D$ therefore produces $\log K_d$ for a **positive integer** $K_d$. Its prime factors are precisely the bases $p$ for which some power below $b$ had positive weight. This is an exact mathematical construction. The adjacent-cutoff implementation uses the smaller factor $a(a+1)$. [Cleared integer](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/PrimeWindowCode.lean#L95) · [Prime divisor criterion](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/PrimeWindowCode.lean#L115)

Why do the *distinct* factors suffice? An unramified visible prime is a quadratic nonresidue for $d$. Its eligible odd powers carry $2\log p$ and its even powers carry zero. The ramified prime $p=d$ contributes $\log p$ at every eligible power. Since $d\equiv7\bmod8$ and $8\mid q$, only its even powers can be in the observed congruence class. A visible base congruent to seven modulo eight must therefore be $d$ itself. All other visible bases use the unramified rule. The public modulus, the exponent and this list of distinct prime factors reconstruct each weight. [Decoder](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/PrimeWindowRecovery.lean#L78) · [Factor sets and equality of prefixes](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/PrimeWindowPrecision.lean#L94)

There is even an identification threshold. Suppose $d^2\equiv1\bmod q$. Once $d^2<b$, equality of two increments forces $d=r$. The weight at $d^2$ is $\log d$ for $d$ and zero for any different auxiliary prime. Some pairs can already be distinguished earlier. [Ramified square test](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/PrimeWindowRecovery.lean#L123)

## Five switches in the original arithmetic frame

Take $q=18480$, $a=129361$, $b=129362$, and require $d\equiv194039\bmod314160$. Exactly five integers in the observed prefix can carry weight:
$$
 18481,\quad55441,\quad92401,\quad110881,\quad129361.
$$
They are primes. The other positive candidates congruent to one modulo 18,480 through this cutoff are 1, 36,961 and 73,921. The latter two each have two distinct prime divisors. Every active candidate therefore contributes exactly $2\log p$ when its prescribed symbol is negative. In this frame the compact integer is the square of the product of the marked candidates. [Candidate classification](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/FiveWindowMarks.lean#L36) · [Exact finite product](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/FiveWindowMarks.lean#L78)

All 32 settings occur. Given the choices, use quadratic reciprocity and the Chinese remainder theorem to impose one invertible subclass for the auxiliary prime. The prime-selection theorem still supplies an arbitrarily large $d$ in that subclass whose twists are nonzero for **all** characters of modulus 18,480 throughout any specified rectangle $\operatorname{Re}s\ge\beta>1/2$, $|\operatorname{Im}s|\le H$. The same $d$ carries the finite signs and the analytic requirement. More generally, the construction permits any finite collection of primes that are one modulo four and coprime to the prescribed auxiliary modulus. [Congruence construction](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/PrescribedTwistSigns.lean#L32) · [Simultaneous selection](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/PrescribedTwistSigns.lean#L65) · [The five-mark theorem](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/FiveWindowMarks.lean#L66)

The board enumerates actual primes to supply an arithmetic witness for each pattern. Its small frame uses $d>99$ congruent to 7 modulo 8. Its larger frame uses $d>129361$ in the stated refinement. For instance, retaining just 18,481 and 55,441 yields $d=11817959$ and integer $1049815653979424641$. At six places the corrected increment is 0.000000 for all 32 patterns in this frame. The arbitrary-box existence proof and the bounded enumeration answer different questions about the witnesses. The enumeration checks the five symbols directly. [Independent arithmetic controls](check_two_cutoffs.py)

## Exactness and precision

For the same two fixed, distinct auxiliary primes, consecutive increments can stay different forever while approaching each other. Once the separating ramified square is visible, their difference is strictly positive in absolute value and at most $12/(N+1)$ at cutoffs $N,N+1$. This uses positivity and Chebyshev's upper bound on the prime count. It holds, for example, for $d=7$, $r=47$, $q=8$, and every $N\ge49$. An absolute tolerance of order $1/\sqrt N$ eventually exceeds that difference. The data used here are the increments. [Strict separation with a vanishing gap](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/PrimeWindowPrecision.lean#L52)

In the other direction, distinct cleared integers give a lower bound of $1/(D\max(K_d,K_r))$ for the absolute gap between their readings. That bound can be extremely small. The exact factorization argument establishes identifiability; it gives no uniform decoding accuracy at the error scale used for RH. The one-sided remainder bounds in the sampling criterion still need to be supplied. [Precision floor](https://github.com/Grativy6/riemann-hypothesis/blob/61ad9de867c7a2fe3bc226472da03e37007a09d7/src/New/Reduction/Zeros/PrimeWindowPrecision.lean#L133) · [The fifth-power count condition](what-a-fifth-power-gap-needs.md) · [How the sampled bounds supply it](why-fifth-powers-suffice.md)

Chris Pang’s PAL and FRONT question was what travels with a prime when a reading is carried forward. In this calculation prime bases travel through their logarithms and unique factorization. The inverse depends on the actual quadratic-character weights and their admissible congruence classes. The arithmetic construction and zero-density input come from the community proof. Tau Ceti and Mathlib supply the cited summation, progression and character results. [Source dependency reader](trace_window_inputs.lean) · [Previous reading on three adjacent cutoffs](where-prime-powers-bend.md)

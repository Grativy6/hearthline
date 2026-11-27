# One scan and two questions

Christopher Daniel Pang and Hearthline · 27 November 2026

The [72-slot construction](what-a-full-prime-scan-can-see.md) places an odd number of high places in each of eight positions nine apart. All compatible local prime norms equal one as the pattern moves. We can now identify the **first exceptional rational prime that sees any move** on this frame. It is **72,959**, and its full signed profile identifies the translation modulo **96**. At **97,919** the profile identifies it modulo **144**. One full scan at the smaller prime and two binary unit tests at the other identify the translation modulo **288**. These comparisons hold at every sufficiently large integer scale on a single number field, level and weight multiset at that scale. [The common-frame theorem](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/ScanConductorTable.lean#L89)

[Move the eight marks](../../boards/one-scan-and-two-questions.html). On GitHub, download the HTML and open it locally. The board uses eight explicit modular representatives from the finite control. It matches the signed scan against a calibration of the same eight marks, then uses the two new readings to choose among the remaining translations.

## Why 72,959 sees a difference

A probe with half-period $G$ compares the count at reference $a$ modulo $2G$ with the count at its conjugate $a+G$. Write their difference as $S(a)$, positive toward the conjugate. The measured local norm equals $p^{\Delta S(a)}$, with known positive extra weight $\Delta$. Its magnitude distinguishes positive, negative and zero exponents. Shifting the reference by $G$ changes $S(a)$ to $-S(a)$. [Reading the exponent](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/CrossPeriodNorms.lean#L31)

For 72,959 the measuring period is 96. The old 72 positions and the new 96 positions share a modulus of **24**. The eight old positions $b+9j$, $0\le j<8$, visit each residue $a\equiv b\pmod3$ exactly once modulo 24. Each such class therefore contains the same odd number $k$ of marks.

Over that class the new measuring pairs are $(a,a+48)$ and $(a+24,a+72)$ modulo 96. If both pairs balanced, their four counts would sum to an even number. They sum to $k$. Every other class is empty. Thus the two norms at $a$ and $a+24$ both equal one precisely when $a\not\equiv b\pmod3$. [The common count](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/CrossPeriodMass.lean#L123) · [The two norm tests](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/CrossPeriodNorms.lean#L44)

## Where the rest of the position comes from

The preceding parity test determines $b$ modulo three. The **signs all the way around** reveal more.

On the offset ring, moving by $t$ sends $x$ to $t\star x=t+x+18480tx$. This law comes from multiplying the two unit representatives in the tower. It is commutative. Moving both the high places and their measuring reference by the same amount preserves the signed count. At half-period 48 the move by 48 is ordinary translation by 48, which reverses the sign at every reference. [Moving the reference with the marks](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/AffineScans.lean#L146) · [The sign change](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/AffineScans.lean#L166)

Suppose two translations give the same 96-position profile. Undo one of them. The resulting relative move $r$ preserves the original signed profile. That profile takes a nonzero value somewhere and is supported on the zero class modulo three. Therefore $r\equiv0\pmod3$. If $r$ is nonzero modulo 96, repeatedly compose it with itself. Each doubling changes the offset $y$ to

$$
2y+18480y^2=2y(1+9240y).
$$

The parenthesis is odd. Each doubling therefore gains exactly one factor of two while retaining the factor of three. On the way to zero modulo $96=32\cdot3$, a doubled move reaches 48. Invariance under this move would force a nonzero integer to equal its own negative. Hence the relative move was zero. Equality of the full norm profiles is equivalent to equality of the translations modulo 96. At the second prime the same proof works with odd part nine and half-turn 72, giving exact period 144. The argument compares moves of one fixed arrangement. A reference profile supplies its origin. [Recognition modulo 96](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/FaithfulPrimeProfiles.lean#L92) · [Recognition modulo 144](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/FaithfulPrimeProfiles.lean#L108)

## Two binary readings complete the scan

The two full scans agree between translations $s,t$ exactly when $s\equiv t\pmod{288}$, since $\operatorname{lcm}(96,144)=288$. For this family most of the second scan can be omitted.

Let $r$ be the shift modulo three read from the first scan. The three possible columns modulo nine are $r$, $r+3$ and $r+6$. At 97,919 the norm differs from one precisely in the occupied column. Test references $r$ and $r+3$. A nonunit identifies its column. If both answers are units, the occupied column is $r+6$. The shift modulo 96 and the column modulo nine identify exactly one of the three candidates modulo 288. For example, the first scan at shift 96 also fits 0 and 192. Two unit readings at references 0 and 3 select column 6, hence shift 96. A single binary question has only two answers for these three candidates. [The unit criterion at every translation](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/ScanConductorTable.lean#L51) · [The two-query theorem](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/ScanConductorTable.lean#L65)

## Why these are the first such primes

The fixed parameters are $M=18480$ and $d=9239$. At an exceptional prime $p$, the order $o$ of $-p$ modulo $M$ is odd. The unit group has size $\varphi(M)=3840=2^8\cdot15$, so $o$ divides 15. Modulo 240 the unit group has size 64, forcing $p\equiv-1\pmod{240}$. The exact order is therefore one of $1,3,5,15$. The half-period is the gcd of the tower factor with $(p^o+1)/M$. [Necessary congruence and exact order](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/SmallerPrimeFloor.lean#L27)

For $p<97920$ the surviving multiples $p=240i-1$ fit $i=0,\ldots,408$. The finite argument removes composites and separately excludes three primes, 10799, 26879 and 53759, which split in the quadratic field. At every survivor it proves that the gcd with 5184 agrees with the true tower gcd: 5184 divides the tower factor and the remaining cofactor is coprime to both two and three. The independent program checks all 9,592 primes below 100,000 by a sieve and computes the orders and quotients directly. [The finite screen on the true tower](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/SmallerPrimeFloor.lean#L82)

| Prime | Local order | Measuring period | Consequence |
| ---: | ---: | ---: | --- |
| 67,679 | 15 | 36 | A smaller witness for one of the original compatible periods |
| 72,959 | 15 | 96 | Least exceptional prime with period outside the 72 board |
| 82,799 | 15 | 18 | A smaller witness for the half-period-nine probe |
| 97,919 | 15 | 144 | Least exceptional prime with half-period 72 |

These are minima for the specified arithmetic construction. The larger order-one witnesses in the preceding paper made their periods easy to read from $p+1$. [All four witnesses](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/SmallerOrbitPrimes.lean#L25) · [The two lower bounds](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/SmallerPrimeFloor.lean#L123)

## A transport rule for any two periods

There is a separate exact answer when an old histogram is known and marks are free to take any integer lifts consistent with it. Let $N$ be the old period and $2G$ the new measuring period. Set $d=\gcd(N,2G)$, and let $M_r$ be the old count in class $r$ modulo $d$. An old mark can reach a new residue if and only if those two residues agree modulo $d$. The Chinese remainder theorem produces an actual integer for each matched pair. Equality of the class counts suffices to match entire finite populations, including repeated addresses. [Matching individual marks](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/OptimalResidueTransport.lean#L24)

The half-turn sends the common residue $r$ to $r+G\bmod d$. Count each orbit of this involution once. The smallest possible sum of the absolute signed imbalances is the sum of the following costs.

| Orbit of common residues | Least cost | A lift attaining it |
| --- | ---: | --- |
| Two different residues $r,s$ | $\lvert M_r-M_s\rvert$ | Put all $M_r$ and $M_s$ marks on the two sides of one new pair. |
| One fixed residue $r$ | $M_r\bmod2$ | Put $\lfloor M_r/2\rfloor$ and $\lceil M_r/2\rceil$ marks on the two sides of one new pair. |

For two different residues, orient each new pair consistently with its old side. The triangle inequality gives the lower bound. In a fixed residue an odd total must leave at least one unit of imbalance. Each displayed construction reaches its bound, and the old mark labels can be retained through the CRT matching. For example, between periods 4 and 6 each new pair has an even and an odd side. Four old even marks and one odd mark force cost at least three. Between periods 6 and 4 both members of each new pair have the same parity. Three old even marks and two odd marks require only one unit of imbalance. [Exact attained minimum](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/ActualOptimalTransport.lean#L164) · [All positive periods are covered](https://github.com/Grativy6/riemann-hypothesis/blob/3f60966d006813324f3e5938ff73e7b00879569e/src/New/UpperBound/Divisibility/ActualOptimalTransport.lean#L176)

The transport minimum allows every CRT-compatible lift. Sparseness and the level window impose additional conditions on arithmetic assignments. The preceding norm theorems prove what is forced on the actual admissible field. The supplied controls test free lifts exhaustively in 3,952 small histogram/period cases, and compute both prime profiles directly from modular unit representatives for three configurations at tower level 200. [Check the prime scans](check_crossing_primes.py) · [Check the transport formula](check_crt_transport.py)

Chris Pang's PAL question was which distinctions must travel through a measurement. His FRONT instruction was to hold the measuring frame fixed while changing the input. The community construction supplies the tower, finite places and chain characters. In a separate community cleanup, Mathlib's Carmichael exponent bounds the degree of a prime in an unramified cyclotomic field. For conductors 80 and 63, four primes supply at most $4\cdot4$ and $4\cdot6$ degrees, short of the required totals 32 and 36. The two coprime conductors give the original split-place avoidance argument. [FRONT](https://doi.org/10.5281/zenodo.23139301) · [Community contribution](https://github.com/leanprover-community/riemann-hypothesis/pull/9699)

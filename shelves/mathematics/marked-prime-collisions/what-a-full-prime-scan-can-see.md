# What a full prime scan can see

Christopher Daniel Pang and Hearthline · 27 November 2026

Put eight marks at offsets $0,9,18,27,36,45,54,63$. Move the whole set one position to the right. The marks now occupy eight different places. Yet **every signed pair whose period divides 72 gives the same reading at every reference position**. The local character norms in the arithmetic construction are all one. A genuine prime with period 144 can distinguish the two arrangements on the same number field and level. [The nine uniform columns](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/FlatColumnProfiles.lean#L124) · [The next prime separates them](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/NextHalfTurn.lean#L106)

[Move the measuring pair](../../boards/moving-the-prime-probes.html). On GitHub, download the HTML and open it locally. Each entry counts marks per group. At period 144 the bracket shows how many occupy the two finer positions together.

## What a local prime measures

Let $h_u$ count the high-weight places at offset $u$ modulo 72. For a prime with half-period $G$, orient a conjugate pair by choosing reference offset $a$. Its signed count is

$$
S_G(a)=\sum_{u\equiv a+G\pmod{2G}}h_u-\sum_{u\equiv a\pmod{2G}}h_u .
$$

The reference ideal is induced by the negative-unit lift at $a$. Its conjugate is induced by the lift at $a+G$. A high place contributes according to its actual residue modulo $2G$. Outside the orbit of these references both counts are zero. If $\Delta$ is the positive excess weight per high place, the norm at a uniformizer is $p^{\Delta S_G(a)}$ for every tame twist and lift index. On a fixed frame, that magnitude determines the signed count. [The actual finite primes](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/EveryFinitePrime.lean#L68) · [Outside the orbit](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/EveryFinitePrime.lean#L115) · [The character norm](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/NinePhaseResolver.lean#L96)

Moving the high places together by the lift of $t$ is a second operation. The group multiplies the representatives $1+Mt$ and $1+Mu$, with $M=18480$. The new offset is $t+u+Mtu$ modulo the chosen resolution. For $t=1,u=10$ it is $59$ modulo 72. Addition alone would give $11$. [The translated place](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/TranslatedSignatures.lean#L21)

## Where a fourth prime finds the difference

The [preceding paper](what-two-unsigned-counts-remember.md) identified six types of high place. Replace each occurrence by four slots.

| Type | Four offsets |
| --- | --- |
| A | 0, 0, 0, 0 |
| B | 36, 36, 36, 36 |
| E | 24, 24, 60, 60 |
| C | 6, 6, 42, 42 |
| F | 10, 46, 28, 64 |
| D | 1, 1, 1, 1 |

At 665279, offsets 36 apart are opposite. A+B balances in one pair, and two E balance in another. At 479 the period is 12, so all their slots occupy the same residue. The middle probe at 535919 counts them all on the same parity. For the other exchange, E+C versus two F, the E and C slots are opposite at 479. The F slots form two pairs 36 apart, and their two positions modulo 12 are six apart. Their signed contributions cancel at both primes. These identities survive every common translation. [The two exchanges](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/TranslatedSignatures.lean#L68)

On one admissible field and level, each word of a fixed positive length can be installed in a common positive number $k$ of complete four-slot groups. Two words giving the same original report agree at **every finite prime above each of 479, 535919 and 665279** for all twists and lifts. One assignment per word gives the entire comparison. [Common frame](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/CommonOrbitProfiles.lean#L128) · [All three profiles](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/ActualNormProfiles.lean#L104)

Now use **1,829,519**. Its successor is $18480\cdot99$, and $99=9\cdot11$. The tower factor contains nine and has only two and three as prime divisors, giving half-period nine. For A, B, E, C, F and D the respective positions modulo 18 are $0,0,6,6,10,1$. Hence

$$
S_9(0)=-4k(A+B),\qquad S_9(1)=4k(F-D).
$$

For A+B versus two E the signed counts at reference zero are $-8k$ and $0$. For E+C versus two F the counts at reference one are $0$ and $+8k$. These two actual local norms recover the six-bin word among words with the same original report. This recovery uses the four-slot assignment in the table. [The prime arithmetic](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/OrbitProbeTable.lean#L61) · [Two norms recover the word](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/NinePhaseResolver.lean#L113)

## The exact limit at 72

Write an offset as $b+9j$ with $0\le b<9$ and $0\le j<8$. Fix a column $b$ and let $d_j$ be the difference of the counts from two boards in that column.

1. At half-period 36 the four opposite pairs give $d_j=d_{j+4}$ for $0\le j<4$.
2. At half-period 18 the two equal copies on each side give $2d_j=2d_{j+2}$ for $j=0,1$.
3. At half-period 9 the remaining comparison gives $4d_0=4d_1$.

Thus only a constant down the eight rows can remain. Conversely, take any $G$ with $2G\mid72$. Among the eight positions $b+9j$, the residues $a$ and $a+G$ modulo $2G$ occur equally often. Indeed $\gcd(9,2G)=\gcd(9,G)$ divides $G$. Both residues therefore occur in this column or both lie outside it. Because $2G$ divides $9\cdot8$, the eight steps complete a whole number of cycles. Each residue that occurs is visited equally often. A constant down the column contributes zero to every signed scan. [Exact kernel](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/ScanKernelAt72.lean#L99)

Two histograms are indistinguishable precisely when their difference is an additive constant $g_b$ on each column. Holding the total fixed adds $\sum_b g_b=0$. That leaves **eight independent invisible differences**. Over the rationals the signed scans have rank 63 on the 72 entries. Adding the total gives rank 64. For the original three primes alone the rank is 43. The independent rows within each half-period have disjoint support. Each shorter-period row takes the same value at both endpoints of a longer-period comparison, making the three row families orthogonal. Their dimensions add to $36+6+1$. [Fixed total](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/ScanKernelAt72.lean#L140)

The half-periods in the three-step argument are realized by 665279, 6320159 and 1829519. Equality of the norms above those three, even at a single chosen twist and lift per assignment, has exactly the column-constant ambiguity. It implies equality of the full norm profiles at all compatible exceptional primes. Here are order-one examples for all nine half-periods. In each case $p+1=18480Gc$ with $c$ coprime to six, and $p$ is inert for $d=9239$. [Three norm scans suffice](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/FlatColumnProfiles.lean#L30) · [Nine arithmetic witnesses](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/OrbitProbeTable.lean#L61)

| $G$ | 1 | 2 | 3 | 4 | 6 | 9 | 12 | 18 | 36 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $p$ | 535919 | 628319 | 942479 | 3622079 | 776159 | 1829519 | 6431039 | 6320159 | 665279 |

## Doubling the period

Start with $k$ high places at each of the eight slots of column zero. Translate by $b=0,\ldots,8$. On an original offset $9j$ the product term $Mb\,9j$ is divisible by 72, so the new offsets are $b+9j$. Every column has the same total $8k$ and the same weight multiset. Comparing each nonzero column with column zero exhibits all eight independent directions on one arithmetic frame. [Uniform copies on all nine columns](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/FlatColumnProfiles.lean#L65)

At **38,586,239** the successor is $18480\cdot2088=18480\cdot72\cdot29$. This gives half-period 72 and period 144. The two finer residues above an old slot $a$ are $a$ and $a+72$. Their counts add to the population of the old slot. If that population is odd, the two finer counts cannot be equal. The sign and size of the difference can depend on the lift. Its nonvanishing is forced. [The period-144 prime](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/NextHalfTurn.lean#L21) · [Both finer sides together](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/NextHalfTurn.lean#L60)

We can earn odd $k$ before choosing the level. The sparse selection supplies a set $B$ of complete groups with $T\le 2|B|W^5$. The final construction needs $T\le |B_{\mathrm{final}}|W^6$. Keep the largest odd number of complete groups available. This retains at least half the places, and taking a subset preserves sparseness. Since $W\ge4$, the final set still meets the required bound. We choose the field and level once. On each translated column the period-144 norm differs from one precisely at references congruent to that column modulo nine. All period-dividing-72 norms are one. This holds at every sufficiently large integer scale. [Cost of the selection](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/OddColumnFrame.lean#L18) · [Simultaneous separation](https://github.com/Grativy6/riemann-hypothesis/blob/9facdb1b6f64e3594b6d9eba2ae9761691e626b9/src/New/UpperBound/Divisibility/NextHalfTurn.lean#L106)

Chris Pang's PAL question about what travels through a cancellation and his FRONT instruction to hold the measuring frame fixed motivated the constructions. The community proof supplies the tower, finite places, local character valuations and sparseness conditions. The independent program constructs 720 modular addresses, compares 139,680 readings directly with finite-prime representatives, tests all compatible forbidden triples for primes through 101 and steps through 6560, and calculates the ranks by integer elimination. The period-144 control distinguishes all nine columns in the finite model as well. [Independent arithmetic](check_full_prime_scans.py) · [FRONT](https://doi.org/10.5281/zenodo.23139301)

A related cleanup concerns a different count in the community upper bound. At a marked prime with a height-one box and its conjugate, membership of the box index decides which side is charged. The two charges sum to exactly one. That rule handles both orientations in the existing lift estimate. [Community PR 9670](https://github.com/leanprover-community/riemann-hypothesis/pull/9670)

[One scan and two questions](one-scan-and-two-questions.md) finds the first smaller incompatible and doubled-period primes and shows exactly which translations their full profiles distinguish.

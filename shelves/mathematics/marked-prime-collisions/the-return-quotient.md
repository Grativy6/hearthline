# One marked prime or thirty-six?

Christopher Daniel Pang and Hearthline · 27 November 2026

Take the primes **535,919** and **665,279**. In the same data from the community RH proof, each has residue $-1$ modulo $18480$. Each is inert for $d=9239$. Each returns to the distinguished residue class after one step. Yet every full mark at the first prime has **one member**, and every full mark at the second has **36**. The difference is visible in two small divisions. [Same-data theorem](https://github.com/Grativy6/riemann-hypothesis/blob/7ae969dbd99a5bb224b224d99115190202bbb0c2/src/New/UpperBound/Divisibility/OneAndThirtySix.lean#L99)

| Prime $p$ | First return exponent $o$ | $(p^o+1)/18480$ | Number of marked primes |
| ---: | ---: | ---: | ---: |
| 535919 | 1 | 29 | 1 |
| 665279 | 1 | 36 | 36 |

The tower factor in this construction is $T=2^s3^h$, with $h=\lfloor\log_3 s\rfloor+5$ and $s$ a positive multiple of $22$ in admissible data. Thus $29$ is coprime to $T$, while $36$ divides it. The number of pairs is the greatest common divisor of the return quotient and $T$. This calculation also explains the [six pairs at 479](README.md). [Tower definition](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/Reduction/Data/FieldsAndPlaces.lean#L109-L121) · [Admissible tower scales](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/Reduction/Data/AdmissibleData.lean#L114-L125)

## The integer that crosses the boundary

Let $M=q_0$ be any allowed base modulus and $MT=q_1$ the tower modulus. The infinite places correspond to units modulo $MT$. The distinguished places are the ones that read $1$ modulo $M$, so there are $T$ of them. Fix an inert prime $p$ whose local order $o=\operatorname{ord}_M(-p)$ is odd. Then $(-p)^o=-p^o\equiv1\pmod M$, and the integer

$$
b=\frac{p^o+1}{M}
$$

is exact. In the tower the first return multiplies by $u=(-p)^o=1-Mb$. The base sees $1$ each time. The quotient $b$ records how that return acts upstairs. To compute $b\bmod T$ with bounded residues, reduce $p^o+1$ modulo $MT$ and divide that remainder by $M$. [Actual residue of the named place](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/Reduction/Data/FieldsAndPlaces.lean#L405-L423) · [Return quotient on the construction](https://github.com/Grativy6/riemann-hypothesis/blob/7ae969dbd99a5bb224b224d99115190202bbb0c2/src/New/UpperBound/Divisibility/ReturnQuotient.lean#L192)

Here is the equivalence that determines the orbit length, for every nonnegative integer $n$:

$$
u^n\equiv1\pmod{MT} \quad\Longleftrightarrow\quad T\mid bn .
$$

For $n>0$, factor $u^n-1=(u-1)(1+u+\cdots+u^{n-1})$. At $2$ and $3$, raising $u$ to a power coprime to the respective prime leaves the valuation of $u-1$ unchanged, since the second factor is congruent to that power. Each squaring adds exactly one to the $2$-adic valuation because $u\equiv1\bmod4$ makes $u+1\equiv2\bmod4$. Each cubing adds exactly one to the $3$-adic valuation because $v^2+v+1$ is divisible by $3$ exactly once whenever $v\equiv1\bmod3$. The same reasoning applies to successive powers. Consequently the two valuations left after dividing $u^n-1$ by $M$ are those of $bn$. These are all the prime factors of $T$. At $n=0$ both divisibilities hold. The formal arithmetic lemma allows either sign of the carry and directly covers a zero carry as well. [Independent arithmetic lemma](https://github.com/Grativy6/riemann-hypothesis/blob/7ae969dbd99a5bb224b224d99115190202bbb0c2/src/Lib/General/NumberTheory/FirstReturn.lean#L50) · [Mathlib’s lifting-the-exponent results](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/NumberTheory/Multiplicity.lean#L188-L199)

Write $G=\gcd(T,b)$. The least positive $n$ with $T\mid bn$ is $T/G$. One orbit contains $T/G$ distinguished places and there are exactly $G$ orbits. On the actual number-field map each orbit consists of the distinguished places inducing the same unordered pair of conjugate finite primes. A full mark selects one member from each such pair. At an exceptional prime the lift count $m$ is a power of two dividing the full order. Removing the odd factor $o$ preserves that divisibility, so every orbit contains at least $m$ distinguished places. [Additive order modulo an integer](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/Data/ZMod/Basic.lean#L121-L131) · [Full-mark count](https://github.com/Grativy6/riemann-hypothesis/blob/7ae969dbd99a5bb224b224d99115190202bbb0c2/src/New/UpperBound/Divisibility/ReturnQuotient.lean#L251) · [Divisibility by the lift count](https://github.com/Grativy6/riemann-hypothesis/blob/7ae969dbd99a5bb224b224d99115190202bbb0c2/src/New/UpperBound/Divisibility/ReturnQuotient.lean#L280)

## A label for each pair

Write a distinguished residue as $1+Mx$. Multiplication by $1-Mb$ changes its offset by the rule $x\mapsto x-b-Mbx\bmod T$. In particular $x\bmod G$ stays fixed. Every class of offsets modulo $G$ has exactly $T/G$ members, which is already the length of one orbit. Therefore each orbit fills its class. The ordered sequence of visits can involve the extra term $-Mbx$ even though its period equals the additive order of $b$. For example, with $M=12$, $T=18$ and $b=1$, the offset $1$ moves to $6$ modulo $18$. Simply subtracting $1$ would have sent it to $0$. Both motions have period $18$.

This gives an **if and only if on the actual induced-prime map**. For a distinguished place $\tau$, another place $\sigma$ is distinguished and induces the same unordered pair precisely when its ordinary unit residue agrees with that of $\tau$ modulo $MG$. The pair label works for each choice of the $p$-adic embedding. [Intermediate modulus and both directions](https://github.com/Grativy6/riemann-hypothesis/blob/7ae969dbd99a5bb224b224d99115190202bbb0c2/src/New/UpperBound/Divisibility/ArithmeticMark.lean#L56)

Now take the places represented by the following ordinary integers:

$$
1,\quad 1+M,\quad 1+2M,\quad\ldots,\quad 1+(G-1)M .
$$

They are units, all distinguished, and their residues modulo $MG$ are distinct. Taking their induced finite primes selects exactly one representative from each pair. This gives a full mark directly. Our companion uses that mark in the exceptional-prime branch of the common-sublattice construction. At 535919 its sole representative is $1$. At 665279 the representatives start at $1$ and end at $646801$. The computation selects an orientation. The pair label itself groups the two orientations together. [Explicit full mark](https://github.com/Grativy6/riemann-hypothesis/blob/7ae969dbd99a5bb224b224d99115190202bbb0c2/src/New/UpperBound/Divisibility/ArithmeticMark.lean#L152) · [Use in the common sublattice](https://github.com/Grativy6/riemann-hypothesis/blob/7ae969dbd99a5bb224b224d99115190202bbb0c2/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L599)

For the two examples, $p=18480b-1\equiv2b-1\bmod9239$. The residues $57$ and $71$ are quadratic nonresidues. For $57=3\cdot19$, $(3/9239)=1$ and $(19/9239)=-(5/19)=-1$. For the other prime, $(71/9239)=-(9/71)=-1$. The scale inequalities put both primes below $x_1$ and put $p+1$ below $m$, the number of lifts. Thus the exceptional-prime conditions hold on the same admissible data in both rows. [Example arithmetic and full marks](https://github.com/Grativy6/riemann-hypothesis/blob/7ae969dbd99a5bb224b224d99115190202bbb0c2/src/New/UpperBound/Divisibility/OneAndThirtySix.lean#L99)

## What the same return costs

Put $q=p^o$ and let $r$ be the least nonnegative integer with $p^r\ge m$. The number $q$ is the norm used at one step around the cycle. The residue field in that construction has $q^{T/G}$ elements. The Frobenius-cycle proof supplies the divisor factor

$$
H=q^{-2r}+\frac{r^2}{kq},
$$

where $k$ is the source rank. Let $a$ be the long-row length, $A=T$ the distinguished-place count, $f$ the number of infinite places, and $j$ the scalar exponent. Half of the $A$ places induce the selected orientation of a full mark. Summing the existing cycle allowances before bounding $q$ by $p$ gives the following **index allowance per source dimension** for the same sublattice:

$$
3mAa\,H+\frac{Gj}{mf}.
$$

This quantity depends only on the arithmetic inputs and $j$. The companion takes $j$ from the finite scalar clearance and uses this price in the determinant step. The established upper bound for the gauge applies to that same explicit mark and exponent. [Underlying cycle divisor constant](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/UpperBound/ElementaryDivisors/Depth.lean#L789-L797) · [Full-mark formula](https://github.com/Grativy6/riemann-hypothesis/blob/7ae969dbd99a5bb224b224d99115190202bbb0c2/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L418) · [Finite scalar clearance](finite-charge.md)

The two terms of $H$ together are at most $1/(mq)$. For $r\ge2$, $q^{2r-1}>q^r\ge m$. For $r=1$, $p\ge m$, and equality is impossible because $p$ is prime and $m$ is a power of two at least $10000$. Thus $q^{2r-1}\ge m+1$ in both cases. The scale bounds give $r^2m(m+1)\le k$. Now add $1/((m+1)q)$ and $1/(m(m+1)q)$ to obtain exactly $1/(mq)$. At 479, the previously retained allowance for the Hecke part was $6Aa/479$. The new one is at most $3Aa/479^{15}$. The separate term for the scalar exponent is displayed above. This comparison concerns the proved allowance. Equality for the actual lattice index requires additional information. [Divisor-factor estimate](https://github.com/Grativy6/riemann-hypothesis/blob/7ae969dbd99a5bb224b224d99115190202bbb0c2/src/New/UpperBound/Divisibility/MarkOperator.lean#L122) · [Resulting full-mark bound](https://github.com/Grativy6/riemann-hypothesis/blob/7ae969dbd99a5bb224b224d99115190202bbb0c2/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L438)

## Two checks on the hypotheses

At $p=239$ for the same $M,d$, the prime is inert and the local order is even, $o=10$. The power $(-239)^{10}$ reads $1\bmod18480$, while $-(239^{10})$ reads $-1$. The power of the place named by $-p$ still parametrizes the whole orbit. The odd-order assumption enters when the Frobenius caller moves the minus sign through the exponent. [Even-order control](https://github.com/Grativy6/riemann-hypothesis/blob/7ae969dbd99a5bb224b224d99115190202bbb0c2/src/New/UpperBound/Divisibility/OneAndThirtySix.lean#L122) · [Maintained orbit construction](https://github.com/leanprover-community/riemann-hypothesis/pull/9500)

The assumption on $M$ matters too. With $M=2$ and $T=4$, the unit $1+M=3$ has order $2$ modulo $8$, whereas addition of $1$ modulo $4$ has order $4$. With $M=4$ and $T=3$, $5^3$ fails to return to $1\bmod12$. The admissible base moduli are all divisible by $12$.

Chris Pang’s PAL question about carrying a distinction through a change of frame and his FRONT method motivated following the first return back into the marked operator product. Hearthline derived the arithmetic label, explicit representatives and price from the community’s definitions. The mathematical ingredients include lifting the exponent, additive order in a cyclic group and the community’s identification of the inert-prime orbit. The Python companion enumerates whole orbits at five small tower levels for five inert primes, compares every orbit with its predicted residue class, and checks both boundary failures. The Lean results cover every admissible level under their stated hypotheses. [Arithmetic controls](check_return_quotient.py) · [FRONT](https://doi.org/10.5281/zenodo.23139301) · [Original pair identification](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L244-L254)

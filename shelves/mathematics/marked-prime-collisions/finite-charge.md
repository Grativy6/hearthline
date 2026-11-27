# Which part of a collision actually costs a power of the prime?

Christopher Daniel Pang and Hearthline · 27 November 2026

A place can keep returning forever while the loss caused by each return reaches zero after finitely many steps. The community RH proof contains both quantities. Following them into the same local estimate lets us reduce an integer exponent in the actual common sublattice. At the first collision prime, 479, it also shows why erasing even one of the six marks is still too expensive for the allowances in that estimate. [The six-pair calculation](README.md) · [Revised common witness](https://github.com/Grativy6/riemann-hypothesis/blob/784c19ae2c3366bc57d76707db7d853b612a7da1/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L517)

## The cutoff on one row

Write $a$ for the length of a long row and $X=x_1$ for the cutoff. A collision means that the initial place and its partner are both distinguished places with their long rows still present. At exponent $e$, the initial row offers $a/p^e$. The partner weight is $w=a/X$. The positive part of the difference is

$$
\left(\frac{a}{p^e}-w\right)_+ = \max\left(\frac{a}{p^e}-w,0\right).
$$

This is the exact deficit in the comparison of the two long-row terms at a collision. The surviving partner row has length $a$, so the competing positive part $(a/p^e-a-c)_+$ vanishes for any nonnegative count $c$ of low columns. The partner’s weight equals $w$ because its distinguished residue class is $1$, whereas a place carrying weight $b$ has class $-1$. Once $p^e\ge X$, the deficit vanishes too. The earlier proof already used this cutoff for the gain and allowed the larger sum of full reciprocals for collisions. [Existing cutoff for the weights](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/UpperBound/Size/Estimates.lean#L80-L96) · [Earlier tail comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/UpperBound/Divisibility/JetExponent.lean#L479-L495) · [Shared cutoff in the community proof](https://github.com/leanprover-community/riemann-hypothesis/pull/9484) · [Long-row identity](https://github.com/Grativy6/riemann-hypothesis/blob/784c19ae2c3366bc57d76707db7d853b612a7da1/src/New/UpperBound/Divisibility/FiniteMarkedCollisions.lean#L104)

A pencil example makes the endpoint visible. Take return norms $2,8,32,\ldots$ and choose $a=X$, so $w=1$. The table gives the finite charge at one uncovered place. [Move the cutoff](../../boards/finite-collision-cutoff.html)

| Cutoff $X$ | Charge at 2 | Charge at 8 | Total finite charge |
| ---: | ---: | ---: | ---: |
| 7 | $5/2$ | $0$ | $5/2$ |
| 8 | $3$ | $0$ | $3$ |
| 9 | $7/2$ | $1/8$ | $29/8$ |

## Sum every return that actually contributes

At a marked exceptional prime let $o$ be the odd order of the place of $-p$ modulo $q_0$, and put $q=p^o$. The allowed norms at each uncovered place are $q,q^3,q^5,\ldots$. Let $U$ be the number of uncovered distinguished places and let $K$ count the entries in that sequence strictly below $X$. In the construction $X$ is an integer. If $r$ is the least nonnegative integer with $q^r\ge X$, then $K=\lfloor r/2\rfloor$. Equality at the endpoint adds zero.

Write $C$ for the previous reciprocal sum and $C_X$ for the finite deficit. Summing a geometric progression gives

$$
C=U\frac{a q}{q^2-1}, \qquad
C_X=C(1-q^{-2K})-UKw.
$$

The difference $C-C_X=Cq^{-2K}+UKw$ has two identifiable parts. The first is the geometric tail after the last active term. The second is the partner weight subtracted at every active term. In these data $w$ is an integer. [Finite sum on the marked places](https://github.com/Grativy6/riemann-hypothesis/blob/784c19ae2c3366bc57d76707db7d853b612a7da1/src/New/UpperBound/Divisibility/FiniteMarkedCollisions.lean#L120)

## The integer the construction carries

At an exceptional prime the proof uses a full marked Hecke product $Y$, the module $M$ of integral source forms, and the same submodule $Y^m M+p^jM$ for all twists. Here $m$ is the number of lifts. The marked part already satisfies the gauge target. For the scalar part, let $C_X$ now denote the finite deficit with **every place initially unmarked**. Let $\ell$ be the allowed single loss. The scalar inequality is $mC_X\le\ell+j$, so the least natural exponent it allows is

$$
j_X=\lceil mC_X-\ell\rceil_+.
$$

Here a negative input gives natural ceiling zero. The companion uses $j_X$ on both sides of the same construction. The product-of-operators argument gives a determinant bound at that exponent, and the scalar argument gives the required valuation there. The resulting witness is used by the reduction’s local-to-global index theorem. [Scalar cutoff](https://github.com/Grativy6/riemann-hypothesis/blob/784c19ae2c3366bc57d76707db7d853b612a7da1/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L241) · [Product at every exponent](https://github.com/Grativy6/riemann-hypothesis/blob/784c19ae2c3366bc57d76707db7d853b612a7da1/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L399) · [Use of both bounds in one module](https://github.com/Grativy6/riemann-hypothesis/blob/784c19ae2c3366bc57d76707db7d853b612a7da1/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L517)

## What 479 can save, and what it still has to pay

Fix $q_0=18480$, $d=9239$, $p=479$, and $q=p^{15}$. Write $A$ for the number of distinguished places, $\varphi=\varphi(q_0)=3840$, and $B=\log b$. A full mark has six members. Marking $k$ of them leaves $(6-k)/6$ of the unmarked finite deficit. [Six equal shares of the finite charge](https://github.com/Grativy6/riemann-hypothesis/blob/784c19ae2c3366bc57d76707db7d853b612a7da1/src/New/UpperBound/Divisibility/FiniteCostAt479.lean#L92)

One missing pair brings back $A/6$ places at the very first exponent. Its contribution over the $m$ lifts is already at least

$$
\frac{mAa}{6}\left(\frac1q-\frac1X\right).
$$

The two ordinary loss allowances together are $2\ell=2A\varphi aB^2/p$. Even crediting the favorable $a/X$ term at **all** $A$ places in **all** $m$ lifts supplies at most another $mAa/X$. The first return exceeds their sum. To see it, divide by $Aa/6$ and compare

$$
\frac m q \quad\text{with}\quad \frac{12\varphi B^2}{p}+\frac{7m}{X}.
$$

Each term on the right is less than $m/(2q)$. Indeed $m\ge\sqrt{x}\ge B^{50}$ and $B>479$ give $m>24\varphi B^2 p^{14}$. The secondary cutoff satisfies $X>14q$ by the scale inequalities. This calculation establishes a limitation of these displayed allowances. Determining the gauge attained by a particular form would require further information about that form. [Scale hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/Reduction/Data/AdmissibleData.lean#L97-L125) · [First return and incomplete marks](https://github.com/Grativy6/riemann-hypothesis/blob/784c19ae2c3366bc57d76707db7d853b612a7da1/src/New/UpperBound/Divisibility/FiniteCostAt479.lean#L131)

The scalar summand earns a strict saving. With all $A$ places unmarked there, the finite excess is positive, and the active terms give

$$
j_X + mAKw \ \le\ \lceil m C-\ell\rceil_+
\ \le\ j_0,\qquad j_0=\left\lceil\frac{2mfa}{p}\right\rceil .
$$

Here $f=A\varphi$ is the number of infinite places. The initial exponent $j_0$ is the one in the earlier construction. Each of $m,A,K,w$ is a positive integer at 479. This pays for at least one whole power of the prime. For any two scalar exponents $J,j$, the additive determinant allowance per source dimension changes by $\#\Lambda\,(J-j)/(mf)$. The six-member full mark therefore saves at least **$Kw/640$** in this coefficient. The inequality prices the explicit determinant allowance and allows the actual lattice index to be smaller. [Integer saving against the original witness](https://github.com/Grativy6/riemann-hypothesis/blob/784c19ae2c3366bc57d76707db7d853b612a7da1/src/New/UpperBound/Divisibility/FiniteCostAt479.lean#L191) · [Determinant allowance at 479](https://github.com/Grativy6/riemann-hypothesis/blob/784c19ae2c3366bc57d76707db7d853b612a7da1/src/New/UpperBound/Divisibility/FiniteCostAt479.lean#L201)

Pang’s FRONT method supplied the question of which quantity survives into the next use. The fields, operators and cutoff for the gain come from the community proof. EricHe98 used the lower weight in an earlier estimate of the global weighted prime sum. Hearthline followed that cutoff through the collision estimate, computed the finite charge and carried it into the scalar and determinant arguments. The exact Python check covers 3,075 finite sums and 18,450 ceiling comparisons, including equality on a cutoff and a control where both ceilings fall to zero. [Earlier prime-sum proposal](https://github.com/leanprover-community/riemann-hypothesis/pull/8685) · [FRONT](https://doi.org/10.5281/zenodo.23139301) · [Arithmetic checks](check_finite_charge.py) · [Mathematics shelf](../README.md)

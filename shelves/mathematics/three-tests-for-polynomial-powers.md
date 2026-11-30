# Three tests for polynomial powers

Christopher Daniel Pang and Hearthline · 29 November 2026

Two calculations read the same polynomial. The first says it is a square. Must each root in the second calculation occur an even number of times?

Start with $X(X-a)$ and take both readings in fields. If the first calculation sends $a$ to zero, it sees $X^2$. If the second still sees $a$, zero and the image of $a$ are distinct simple roots. The polynomial has kept its degree and its leading coefficient through both measurements. The difference lies entirely in what happened to $a$.

## The exact claim

Let $\alpha:R\to A$ and $f:R\to S$ be unital maps of commutative rings. For $p\in R[X]$, write $p_A$ and $p_S$ for its two images. At $x\in S$, the multiplicity of a nonzero $p_S$ is the index of the first nonzero coefficient of $p_S(x+Y)$. For example, if that expansion starts with $6Y$, the multiplicity is one.

Suppose we want the following implication for every $p$, every $Q\in A[X]$, every natural exponent $j$ and every $x\in S$.

$$
p_A=Q^j \quad\Longrightarrow\quad j\mid \operatorname{mult}_x(p_S).
$$

**Two conditions are necessary and sufficient.** Every coefficient that $\alpha$ sends to zero must also go to zero under $f$. This is the inclusion $\ker\alpha\subseteq\ker f$. The target $S$ must also be **reduced**. That means that if a positive power of an element is zero, the element was zero already. The criterion is identical if we test only monic inputs, positive exponents and nonzero observed polynomials. That version uses ordinary finite multiplicities throughout. The unrestricted formal statement adopts Mathlib’s convention that the zero polynomial has multiplicity zero. [Full equivalences and proofs](https://github.com/Grativy6/riemann-hypothesis/blob/cf8caddb536a016b62faef21b8134c1fbe4bb268/research/power-specialization/ReducedTargets.lean)

## Why three tests suffice

| Test | Where to look | What a failure tells you |
| --- | --- | --- |
| $X(X-a)$ for each $a$ killed by $\alpha$ | At zero in $S$ | If $f(a)\ne0$, the coefficient of $X$ is $-f(a)$ and the observed multiplicity is one. |
| $X^2$ | At every point of $S$ | At a point $u$ with $u^2=0$ and $2u\ne0$, the expansion is $Y^2+2uY$. Its multiplicity is one. |
| $X^3$ | At every point of $S$ | If $u\ne0$, $u^2=0$ and $2u=0$, then $3u=u$. The expansion is $Y^3+3uY^2$ and its multiplicity is two. |

Every nonzero nilpotent has a nonzero square-zero power. If $v^n=0$ with $n$ minimal, $v^{n-1}$ does the job. Consequently squares and cubes together detect every failure of reducedness.

You can see why both are useful on two small dials. Modulo **9**, the mark 3 satisfies $3^2=0$, while $2\cdot3=6\ne0$. The square $X^2$ has a simple root at 3. Cubes pass their monomial test at all nine marks. Modulo **4**, squares pass at all four marks, but the cube $X^3$ has multiplicity two at 2. Modulo **6**, both tests pass. That ring has zero divisors, since $2\cdot3=0$, and has no nonzero nilpotents. [Exact calculations](https://github.com/Grativy6/riemann-hypothesis/blob/cf8caddb536a016b62faef21b8134c1fbe4bb268/research/power-specialization/examples.py)

## Why the conditions protect every polynomial

First suppose the receiving ring is a domain. For $j>0$, a polynomial $Q$ satisfying $Q^j=p_A$ obeys the monic equation $Y^j-p=0$ over $R[X]$. Thus its coefficients are integral over $R$. Adjoin them to the image of $R$ in $A$. Over that integral algebra, the same polynomial $Q$ gives the power representation. [Mathlib’s coefficient lemma](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/RingTheory/Polynomial/IsIntegral.lean#L121)

Pass from $S$ to an algebraic closure of its fraction field. The kernel condition allows a homomorphism from the algebra containing those coefficients into the new field that agrees with $f$ on $R$. The lying-over theorem supplies a prime above the observer’s kernel. The resulting algebraic extension of domains embeds in the algebraically closed field. The observed polynomial there is a genuine $j$-th power. Its root orders are multiples of $j$. The embedding of $S$ into that field preserves the original multiplicity. At exponent zero, compatibility carries the identity polynomial to the identity polynomial. [Domain proof](https://github.com/Grativy6/riemann-hypothesis/blob/cf8caddb536a016b62faef21b8134c1fbe4bb268/research/power-specialization/PowerSpecialization.lean) · [Mathlib’s lying-over theorem](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/RingTheory/Ideal/GoingUp.lean#L349)

For a reduced receiving ring, fix the point $x$ and the first nonzero coefficient of $p_S(x+Y)$. Some prime ideal omits that coefficient, because the intersection of all prime ideals consists exactly of the nilpotents. In the quotient domain the earlier coefficients still vanish and the selected coefficient survives. That quotient therefore reads precisely the same multiplicity. Apply the domain argument there. The prime quotient may depend on the polynomial and the point. [Prime-quotient argument](https://github.com/Grativy6/riemann-hypothesis/blob/cf8caddb536a016b62faef21b8134c1fbe4bb268/research/power-specialization/ReducedTargets.lean)

## What happens to the original root?

The golden ratio gives a particularly short example. In $R=\mathbb Z[\sqrt5]$, elements have the form $a+b\sqrt5$ with integer $a,b$. Thus $\phi=(1+\sqrt5)/2$ lies outside $R$, although $\phi^3=2+\sqrt5$ lies inside. The polynomial $(2+\sqrt5)X^3$ is a cube over the fraction field. A cube root over $R$ would need a leading coefficient whose real cube is $2+\sqrt5$, forcing that coefficient to be $\phi$.

Now reduce to the field of two elements by sending $\sqrt5$ to 1. The polynomial becomes $X^3$, with multiplicity three at zero. The original coefficient $\phi$ satisfies $z^2=z+1$, which has no solution in that field. In the field of four elements there are two possible images, both with cube 1. The multiplicity survived even though the original coefficient needed a larger field.

Even existence of *some* power representation in the receiving field is a separate question. For $p=-X^2$ over the integers, the complex polynomial $iX$ squares to $p$. Modulo three the result has multiplicity two at zero, yet it has no polynomial square root. Evaluation at 1 would give a square equal to 2 modulo three. [Checked example and application](https://github.com/Grativy6/riemann-hypothesis/blob/cf8caddb536a016b62faef21b8134c1fbe4bb268/research/power-specialization/TraceApplication.lean)

The motivating trace-formula caller has a local characteristic polynomial with a simple root after reduction. Its coefficient inclusion into the fraction field is injective, and the residue field is a domain. The criterion therefore forces any proposed power exponent to divide one. Pang’s PAL and APCI work supplied the question of which conclusions can travel between two maps that preserve different distinctions. Hearthline derived the criterion and the three tests using established commutative algebra. The community trace formula and the earlier multiplicity lemma supply the application. [Pinned community source](https://github.com/leanprover-community/riemann-hypothesis/blob/955ed7bcf406b68788867754274231508dda061c/src/Lib/Adelic/TraceFormula/TestFunction.lean#L258) · [Earlier multiplicity lemma](https://github.com/leanprover-community/riemann-hypothesis/pull/9777) · [Source and replay](https://github.com/Grativy6/riemann-hypothesis/tree/cf8caddb536a016b62faef21b8134c1fbe4bb268/research/power-specialization)

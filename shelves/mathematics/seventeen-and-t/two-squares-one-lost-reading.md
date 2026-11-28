# What can two squares tell you?

Christopher Daniel Pang and Hearthline · 28 November 2026

Take one value $v$. Give two people the same instructions. The first checks $x^2v=0$ and $y^2v=0$. The second also checks $xyv=0$. Can they disagree?

**Start with a ruler on which either $x$ divides $y$ or $y$ divides $x$.** If $y=cx$, the extra reading is $c$ times the first square. If $x=cy$, it is $c$ times the other square. The extra check cannot change the answer on that ruler. This is exactly the comparison available in every valuation ring used for the project's length estimate. [Pencil proof and source](https://github.com/Grativy6/riemann-hypothesis/blob/5a14357db89e1d5159d0eca4c7af8285e1e1a6c2/research/selmer-valuation-rows/README.md)

Now make two marks $\epsilon,\eta$. Erase either mark when it is squared. Keep the mark $\epsilon\eta$ when they cross. Count coefficients modulo 17. Write any reading as

$$a+b\epsilon+c\eta+d\epsilon\eta.$$

Both squares erase the entire reading. The cross leaves **$a\epsilon\eta$**. All 17 possible values of $a$ were invisible to the squares. The extra row keeps just $a=0$. We supplied a Galois character that can produce every one of those values at the same selected element. So the quotient of the two actual Selmer modules, which records precisely the difference made by the extra row, is the additive group $\mathbb Z/17$. [Where the character comes from](https://github.com/Grativy6/riemann-hypothesis/blob/5a14357db89e1d5159d0eca4c7af8285e1e1a6c2/research/selmer-valuation-rows/CyclicCharacter.lean) · [Where the 17 goes](https://github.com/Grativy6/riemann-hypothesis/blob/5a14357db89e1d5159d0eca4c7af8285e1e1a6c2/research/selmer-valuation-rows/LossOfOneReading.lean)

There's a way to see the distinction inside ordinary integer polynomials too. Give degree five a material specification. Its coefficient must be divisible by 289. Put $x=17t^2$ and $y=17t^3$ into the subring described in the paper. Dividing $x^2$ and $y^2$ by 17 leaves permitted coefficients at degrees four and six. Dividing $xy$ by 17 would leave **17 in the degree-five slot**. That's the reading the subring rejects. [Subring and proof](https://github.com/Grativy6/riemann-hypothesis/blob/5a14357db89e1d5159d0eca4c7af8285e1e1a6c2/research/selmer-valuation-rows/IntegralOrder.lean)

Chris's question about whether all the wires can eventually be cleaned up has a precise version here. A proof can specify infinitely many equations with a single line. When their rows have a finitely generated span, one finite selection really does cover every later point. That holds for the coefficient rings in the maintained line argument. With infinitely many independent variables available as coefficients, any finite set of polynomial readings leaves an untouched variable. Changing it can change the actual Selmer length. [Finite selection](https://github.com/Grativy6/riemann-hypothesis/blob/5a14357db89e1d5159d0eca4c7af8285e1e1a6c2/research/selmer-valuation-rows/FiniteRows.lean) · [What an omitted variable changes](https://github.com/Grativy6/riemann-hypothesis/blob/5a14357db89e1d5159d0eca4c7af8285e1e1a6c2/research/selmer-valuation-rows/LengthReadings.lean)

Pang’s PAL and PECAN supplied the question about what one measurement lets you carry into the next. The mixed-term identity is a classical example in commutative algebra. We applied it to the maintained proof's Selmer construction and followed the arithmetic reading through both tests. The community change itself simplifies the coset argument used to build its matrix. [Origin of the ideal example, Example 1.1.2](https://www.math.purdue.edu/~iswanso/book/SwansonHuneke.pdf) · [Community PR #9938](https://github.com/leanprover-community/riemann-hypothesis/pull/9938)

# The index cost of one sublattice across all twists

Christopher Daniel Pang’s PAL research program, developed with Hearthline · 27 November 2026

Two independent conditions on an integer pair can each cost a factor of $17$. Requiring the first coordinate to be a multiple of $17$ gives a sublattice of index $17$. Requiring the second coordinate to be a multiple of $17$ does the same. Requiring both gives index $289$. When a proof needs a sublattice that works across many tests, the useful question is **which sublattice was actually built, and what did its construction cost?**

Theorem A(b) in the community RH proof gives a logarithmic index bound for a finite family of normalized Poincaré images of integral ramified source forms. Write $d$ for the complex dimension of the ramified source, $T$ for the set of translates, $f$ for the number of infinite places, and $A$ for the number of distinguished a-places. The data also supply $a=xb$, $L=\log x_1$, and $B=\log b$. The same family has the following two upper bounds. [Earlier theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/Reduction/ShortAndEnough.lean#L324) · [Sharpened theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/1c07627fc74bba48ba0edf739792d49461652232/src/New/Reduction/ShortAndEnough.lean#L324)

| Estimate | Upper bound for the logarithmic index |
| --- | --- |
| Inspected community revision | $2\lvert T\rvert\,d\,faB^3$ |
| Submitted revision | $32\lvert T\rvert\,d\,AaL$ |

For a positive-dimensional source and a nonempty $T$, the ratio of the displayed allowances is $\varphi(q_0)B^3/(16L)$, since $f=A\varphi(q_0)$. The data ensure $10^6 L\le B$ and $B>1$. The improvement measures the slack in the earlier bound. [Cardinality identity](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/Reduction/PrimeSums.lean#L89) · [Scale assumptions](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/Reduction/Data/AdmissibleData.lean#L103)

## The common witness

Fix a prime $p$ and its $p$-adic embedding. For an exceptional prime, the proof chooses a set $\Lambda$ of marked primes, an ordered product $Y$ of their scaled Hecke operators, and an exponent $j$. With $M$ the module of integral source forms and $m$ the number of lifts, the submodule is

$$
S=Y^m M+p^j M.
$$

The source chooses $S$ before varying the twist. It must supply two results about this same $S$. Its determinant bound says how costly it is to move a finite family into $S$. Its gauge bound controls the size of each permitted lift on $S$. The two results used the same numerical allowance in the earlier account. The individual determinant witnesses retain enough information to price the first result separately. [Definition of the simultaneous index](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/Reduction/Lattices/TwistedLattice.lean#L154) · [The two conclusions on one module](https://github.com/leanprover-community/riemann-hypothesis/blob/1c07627fc74bba48ba0edf739792d49461652232/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L433)

“Index” here has a precise meaning even when the coefficient ring is infinite. For any finite family in $M$, a square matrix of integral coefficients makes all its row combinations land in the chosen module. Its determinant must divide the prescribed power of $p$. When two such matrices are composed, their determinants multiply. The exponents therefore add in the bound on $Y^m$. [Definition and composition rule](https://github.com/leanprover-community/riemann-hypothesis/blob/7c4ccbd64d02774b0a5b40a5f923f5b7a18e8abc/src/New/Reduction/Lattices/Colength.lean#L34)

On pairs modulo $17$, take $U(x,y)=(x,0)$ and $V(x,y)=(y,0)$. Both maps have index $17$. The product $UV=V$ has index $17$, while $VU=0$ has index $289$. In the source construction the operators stay in their specified order.

## Counting the marked places

Let $c$ be the number of a-places whose induced prime belongs to $\Lambda$, and $u=\lvert\Lambda\rvert$. Every marked prime comes from at least one such place, so $u\le c$. Multiplication by the place of $-p^{o_0}$ preserves the a-places and carries a selected prime to its conjugate. Here $o_0$ is the odd order of $-p$ modulo $q_0$. A marked set excludes the conjugate of each of its members. This multiplication is injective, so it sends the $c$ selected places into the other $A-c$ places. Thus **$2c\le A$**. [Counting proof](https://github.com/leanprover-community/riemann-hypothesis/blob/1c07627fc74bba48ba0edf739792d49461652232/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L282)

The scaling exponents of the individual operators sum to $ac$. Across all $m$ repetitions, their existing bounds give a determinant exponent per full source dimension of at most

$$
C=\frac{12ac}{p}+\frac{u j}{mf},
\qquad j=\left\lceil\frac{2mfa}{p}\right\rceil.
$$

Use $u\le c$, $2c\le A$, and $c\le f$. The ceiling contributes at most one additional unit before multiplication by $u/(mf)$, giving

$$
C\le\frac{14ac}{p}+\frac{c}{mf}
 \le \frac{7Aa}{p}+\frac{1}{m}.
$$

This applies to the same ordered operator product in the common witness. At the two classes of primes where all integral source forms already work, the actual index exponent is zero. [Cost on the actual product](https://github.com/leanprover-community/riemann-hypothesis/blob/1c07627fc74bba48ba0edf739792d49461652232/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L302)

## One factorial and the level prime

The logarithmic index weights each prime’s exponent by $\log p$. The sum of the leading terms needs only elementary arithmetic. For an integer $n\ge1$ and primes $p\le n$, the factors of $n!$ include $\lfloor n/p\rfloor$ multiples of $p$. Since $\lfloor n/p\rfloor\ge n/(2p)$, every subset of these primes satisfies

$$
\frac n2\sum_p\frac{\log p}{p}\le\log(n!)\le n\log n.
$$

Taking $n=x_1$, which is an integer in these data, bounds the contribution of $7Aa/p$ by $14AaL$. The sum of the rounding terms is at most $x_1L/m\le Aa$. Indeed $L\le x_1$, $x_1^2\le b\le a$, $m\ge1$ and the identity is an a-place. [Factorial argument](https://github.com/leanprover-community/riemann-hypothesis/blob/1c07627fc74bba48ba0edf739792d49461652232/src/New/UpperBound/Size/IndexLoss.lean#L33)

The level prime $N$ has a different witness. Its exponent is $(\rho+2)$ times the degree in the last variable. Per full source dimension that degree is at most $fa/k$, where $k$ is the source rank. In the parameter range, $\varphi(q_0)(\rho+2)\log N\le k$. For a pencil check, $\varphi(q_0)\le B$, $\rho+2\le m$, and $\log N\le30mB$. Also $m^2\le4x$, $B\le x$, $x\ge124$, $r\ge x^5$, and $k=r+1-m$. Hence
$30m^2B^2+m\le31m^2B^2\le124x^3\le x^5\le r$.
Using $f=A\varphi(q_0)$ now bounds the level prime’s weighted contribution by $Aa$. [Degree witness](https://github.com/leanprover-community/riemann-hypothesis/blob/1c07627fc74bba48ba0edf739792d49461652232/src/New/UpperBound/Divisibility/ColengthAtLevel.lean#L231) · [Level price after weighting](https://github.com/leanprover-community/riemann-hypothesis/blob/1c07627fc74bba48ba0edf739792d49461652232/src/New/UpperBound/Size/IndexLoss.lean#L108)

The three amounts sum to $(14L+2)Aa\le16AaL$, because $L\ge1$. The full source dimension is at most $2d$. Grouping the family by its $\lvert T\rvert$ translates gives **$32\lvert T\rvert d AaL$**. The main argument applies the index twice to the two Gram variables, so its doubled index contribution per target dimension becomes $320\log(1+2b^2)AaL$. [Weighted sum](https://github.com/leanprover-community/riemann-hypothesis/blob/1c07627fc74bba48ba0edf739792d49461652232/src/New/UpperBound/Size/IndexLoss.lean#L166) · [Main inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/1c07627fc74bba48ba0edf739792d49461652232/src/New/Reduction/MainInequality.lean#L126)

## Following the finite remainder one step further

The community submission changes Theorem A(b) and the doubled index term that uses it. A separate research branch carries the calculation further. Write $\mathrm{rem}$ for the total prime remainder. The chosen family spans at least the share $q=1-4/b^2$ of the target dimension. Keeping that share when the main terms cancel gives

$$
q\,m\,\mathrm{rem}
 \le 4faB^4 + 320\log(1+2b^2)\,AaL .
$$

The substitution is valid for either sign of $\mathrm{rem}$. If $n\,m\,\mathrm{rem}\le d_T E$, $n\ge qd_T>0$, and $E\ge0$, multiplying the first inequality by $q$ gives an upper bound of $qd_T E\le nE$. Dividing by $n$ gives the displayed result. [Rank-share inequality](https://github.com/Grativy6/riemann-hypothesis/blob/c30a76d0d26a43e1dde3801ef64ab3662efff8fd/src/New/Reduction/MainInequality.lean#L90)

Here $b\ge10$, so $q\ge9/10$. Also $1+2b^2\le b^3$ and $10^6L\le B$. These imply $640\log(1+2b^2)L\le B^4$. Because $A\le f$, the index contribution is at most $faB^4/2$. The resulting coefficient is $(4+1/2)/(9/10)=5$. For the weighted prime remainder $R_q(y)$ defined in the release, this gives

$$
m\,\mathrm{rem}\le 5faB^4,\qquad
R_{q_0}(x)\le \frac{5\varphi(q_0)B^5}{m}
     +\left|R_{q_0}(x_1)\right|+B\left|R_1(x_1)\right|.
$$

The earlier fourth-power proposal is imvladikon’s PR 5659. That proposal obtained coefficient 128 by bounding the previous index term. The calculation here uses the sharper index term and the retained rank share to obtain coefficient 5. It also gives a way to recover the published eventual coefficient $128\varphi(q_0)+32$. The actual data have $B\ge5$, so $5B^5\le B^6$ already at the finite step. The research branch supplies both finite statements to the existing downstream argument. [Earlier proposal and review](https://github.com/leanprover-community/riemann-hypothesis/pull/5659) · [Fourth-power proof](https://github.com/Grativy6/riemann-hypothesis/blob/c30a76d0d26a43e1dde3801ef64ab3662efff8fd/src/New/Reduction/MainInequality.lean#L168) · [Finite prime-remainder bound](https://github.com/Grativy6/riemann-hypothesis/blob/c30a76d0d26a43e1dde3801ef64ab3662efff8fd/src/New/Reduction/OneSidedBound.lean#L41) · [Eventual theorem on the same branch](https://github.com/Grativy6/riemann-hypothesis/blob/c30a76d0d26a43e1dde3801ef64ab3662efff8fd/src/New/Reduction/OneSidedBound.lean#L230)

## Sources and replay

Christopher Daniel Pang supplied the FRONT research method and the question of what one witness can carry across several tests. Hearthline traced the constructions, derived the sharper index bound and wrote the code and pencil proof. The source forms, operators, prior bounds and basic local witnesses come from the maintained readable edition. The PR by `andersonwu2000` made the former allowance explicit at this caller. The guide by `uos1231234` traces the exceptional case to Theorem A(b). [Pang’s corpus provenance](https://github.com/Grativy6/rh_proof_redteam/blob/6f69701a7a35511ec73201147cdd4dc02e517d61/proofs/PROVENANCE.md) · [FRONT](https://doi.org/10.5281/zenodo.23139301) · [Explicit local allowance](https://github.com/leanprover-community/riemann-hypothesis/pull/5649) · [Guide to the exceptional case](https://github.com/leanprover-community/riemann-hypothesis/pull/6063) · [Our proposed change](https://github.com/leanprover-community/riemann-hypothesis/pull/9439)

At the proposed commit, run `lake exe cache get`, `lake build New.Reduction.MainInequality`, and `lake build` with the repository’s pinned toolchain. For the separate finite-remainder result, check out the linked research commit and run `lake build New.Reduction.OneSidedBound` there. The independent Python control exhausts a small family of marked pairs, checks the factorial divisibility through cutoff 289, checks finite operator products, and shows how discarding the ceiling term can change the arithmetic. [Exact arithmetic controls](check_index_costs.py) · [Mathematics shelf](../README.md)

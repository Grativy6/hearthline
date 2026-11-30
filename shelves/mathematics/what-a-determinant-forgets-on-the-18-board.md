# What a determinant forgets on the 18-board

Christopher Daniel Pang and Hearthline · 29 November 2026

Work modulo 18. Start with a two-by-two diagonal matrix whose entries are 3 and 3. Stretch the first coordinate by 3. In a Gram matrix a stretch acts on both sides, so the first entry becomes `3 × 3 × 3 = 27`, which reads 9. The second entry stays 3.

| Reading | Before | After |
| --- | --- | --- |
| Diagonal entries | (3, 3) | (9, 3) |
| Determinant modulo 18 | 9 | 9 |

Put a finger on the upper-left square and you can see the difference of six. Taking the determinant multiplies that difference by the other 3, giving 18. The determinant has forgotten precisely the difference that would have told us this move changed the form.

This example grew out of two operations in the community RH source. One builds an invertible matrix from an equation saying that it preserves a form. Another takes an already invertible isometry and shows that its determinant has norm one. The project gives each operation an invertibility assumption on the Gram matrix or its determinant. What would each operation actually require for a scalar form? [Unitary constructor and determinant](https://github.com/leanprover-community/riemann-hypothesis/blob/1585ef08f76ccf55994a3a7c37e03c30fa70b228/src/Lib/General/Groups/CongruenceSubgroups.lean#L351).

## Pencil calculation

Let the board have $m\ge 2$ positions. A move with scalar determinant $u$ on a form $aI$ can occur exactly when

$$
a(u^2-1)\equiv 0 \pmod m.
$$

The visible modulus is $q=m/\gcd(m,a)$. Indeed, write $m=gq$ and $a=gb$ with $\gcd(q,b)=1$. Then $m$ divides $a(u^2-1)$ precisely when $q$ divides $u^2-1$. Thus the board sees $u^2\equiv1\pmod q$. In size one this is the form equation itself. In every positive size the diagonal matrix $\operatorname{diag}(u,1,\ldots,1)$ realizes the same move. The proof below shows that arbitrary matrices give exactly these determinants as well.

For the opening example, the original entries see $18/\gcd(3,18)=6$. The determinant of $3I_2$ is 9, so comparing only determinants sees $18/\gcd(9,18)=2$. The stretch has determinant 3. Its square 9 agrees with 1 modulo 2 and disagrees with 1 modulo 6. That is the whole lost test. [Formal cancellation and the two-by-two calculation](https://github.com/Grativy6/riemann-hypothesis/blob/08f7108f59903d83fdee6ce57470113f50afc016/research/scalar-gram-moduli/Eighteen.lean).

## Two questions on one board

A unit has a multiplicative inverse. In the integers modulo 18, these are exactly the marks coprime to 18. For the ordinary involution on this board, a unit has norm one when its square is 1 modulo 18.

| $a$ | Visible modulus $q$ | Does every preserving move have an inverse? | Among invertible moves, does every determinant square to 1 modulo 18? |
| ---: | ---: | --- | --- |
| 1 | 18 | Yes | Yes |
| 2 | 9 | No | Yes |
| 3 | 6 | Yes | No |
| 6 | 3 | No | No |

At $a=2$, mark 8 gives $8^2=64\equiv1\bmod 9$. It passes the form test, and 8 shares a factor with 18. For invertible marks the square also agrees with 1 modulo 2, which recovers the full modulus 18 alongside 9.

At $a=3$, passing forces the mark to be coprime to both 2 and 3. All the moves therefore have inverses. Mark 5 supplies the other answer. Its square is 7 modulo 18, and multiplying either 7 or 1 by 3 gives 3 modulo 18. At $a=6$, mark 4 exhibits the first failure and mark 5 exhibits the second. In the two-by-two case at $a=3$, exact enumeration finds 1,296 preserving matrices. All are invertible, and exactly 432 have determinant of square one. [Integer enumeration](https://github.com/Grativy6/riemann-hypothesis/blob/08f7108f59903d83fdee6ce57470113f50afc016/research/scalar-gram-moduli/board.py).

## Where the counts come from

The 18-board is the product of a 2-board and a 9-board. Multiplying by 2 can erase the entire first component. Multiplying by 3 on the 9-board leaves the first base-3 digit visible. That digit is enough to enforce invertibility, and the remaining digit can change the square of the determinant.

On the 2-board an orthogonal two-by-two matrix is a permutation matrix. Each column must have exactly one 1, and the columns occupy different positions. There are two choices. When this component of the form vanishes, all 16 matrices qualify and $3\cdot2=6$ are invertible.

On the 3-board an orthogonal matrix is a signed permutation by the same column argument. There are eight choices. Choose its signed permutation representative $P$ over the integers. Its 81 lifts to the 9-board are exactly $P(I+3T)$, with four entries of $T$ chosen modulo 3. All are invertible. Their three relevant counts can be read off one expansion.

* For exact preservation modulo 9, $(I+3T)^t(I+3T)=I+3(T^t+T)$ there. Exact preservation asks for $T^t=-T$ modulo 3. The two diagonal entries are zero and one off-diagonal entry determines the other. This leaves **3** lifts for each $P$.
* If the form only reads modulo 3, all **81** lifts preserve it.
* Among those 81, the determinant is $\det(P)(1+3\,\mathrm{tr}(T))$ modulo 9. Its square is $1+6\,\mathrm{tr}(T)$. This is 1 exactly when the trace is zero modulo 3. Three entries can be chosen freely and the trace fixes the fourth. This leaves **27** lifts for each $P$.

Multiplying the independent component counts now gives every entry of the two-by-two enumeration.

| $a$ | Preserving | Invertible among preserving | With unitary determinant among invertible |
| ---: | ---: | ---: | ---: |
| 1 | $2·8·3=48$ | 48 | 48 |
| 2 | $16·8·3=384$ | $6·8·3=144$ | 144 |
| 3 | $2·8·81=1296$ | 1,296 | $2·8·27=432$ |
| 6 | $16·8·81=10368$ | $6·8·81=3888$ | $6·8·27=1296$ |

At multiplier 3 the lost distinction has a name and a size. It is the trace of the second base-3 digit matrix, and it takes three equally frequent values.

## Why one diagonal entry suffices in every positive size

Let $R$ be a commutative ring with identity and involution $r\mapsto\bar r$. Write $I=\operatorname{Ann}(a)=\{r:ra=0\}$. For a matrix $M$ with conjugate transpose $M^*$, the form equation is

$$
M^*(aI_r)M=aI_r.
$$

This says entry by entry that $M^*M-I_r$ has coefficients in $I$. Apply the quotient map $R\to R/I$ to these entries. Its image of $M^*M$ is the identity. Determinants commute with ring maps, and $\det(M^*)=\overline{\det M}$. Therefore $d=\det M$ satisfies $\bar d d-1\in I$. Conversely, whenever this scalar condition holds, $\operatorname{diag}(d,1,\ldots,1)$ preserves $aI_r$ and has determinant $d$. The chosen coordinate explains the positive-size qualification. [General determinant theorem](https://github.com/Grativy6/riemann-hypothesis/blob/08f7108f59903d83fdee6ce57470113f50afc016/research/scalar-gram-moduli/ScalarGram.lean) · [Mathlib determinant identities](https://github.com/leanprover-community/mathlib4/blob/31ce06eaadf4a200c0e1407c5f10953cf606b8f8/Mathlib/LinearAlgebra/Matrix/Determinant/Basic.lean#L319).

**When does the form force invertibility?** Suppose $a=\bar a$, so $I$ is stable under the involution. Every preserving matrix is invertible exactly when $I$ lies in the Jacobson radical of $R$. In one direction, every element of $1+I$ is then a unit. Since $\bar d d\in1+I$, the determinant $d$ is a unit and the adjugate gives an inverse for $M$. Conversely, take any $v\in I$. For $d=1+v$, the error $\bar d d-1=v+\bar v+\bar v v$ lies in $I$. Realize this $d$ on the diagonal. If every preserving matrix is invertible, every $1+v$ is a unit. This is exactly the Jacobson radical test. [Stacks Project, Lemma 10.19.1](https://stacks.math.columbia.edu/tag/0AME).

**When do invertible moves have unitary determinant?** Write $N(R^\times)=\{\bar u u:u\in R^\times\}$. The answer is exactly

$$
N(R^\times)\cap(1+I)=\{1\}.
$$

Any invertible preserving matrix contributes an element of that intersection. Every element of the intersection is realized by the diagonal construction using a unit $u$. This also gives the exact set of determinants in the maintained project's group `New.U`. In particular, `New.U` of $3I$ over the integers modulo 18 contains a matrix of determinant 5 in every positive size. [Bridge to the project group](https://github.com/Grativy6/riemann-hypothesis/blob/08f7108f59903d83fdee6ce57470113f50afc016/research/scalar-gram-moduli/Community.lean).

## The rule for arbitrary moduli

For the ordinary involution on $\mathbb Z/m$, the first answer is yes exactly when **each prime dividing $m$ also divides $q=m/\gcd(m,a)$**. Necessity has a witness. If a prime $p\mid m$ is missing from $q$, the Chinese remainder theorem gives $u\equiv0\bmod p$ and $u\equiv1\bmod q$. The move passes and has no inverse. In the other direction, $u^2\equiv1\bmod q$ excludes every prime factor of $q$ from $u$. If these include every prime factor of $m$, the determinant is a unit.

For the second answer, take each maximal prime power $p^e$ dividing $m$. The answer is yes exactly when **each such $p^e$ divides $q$ or belongs to $\{2,3,4,8\}$**. Every unit squares to 1 on each exceptional component. For the powers of 2 in this list, consider the two even neighbors of an odd integer. One is divisible by 4, so their product is divisible by 8. The two units modulo 3 are $1$ and $-1$.

To see necessity, write $p^f$ for the part of $q$ at $p$, with $f<e$. At an odd prime with $f>0$, the unit $1+p^f$ has square minus one divisible by $p^f$ and indivisible by $p^{f+1}$. With $f=0$, take 2, whose square minus one is 3. Every nonexceptional odd prime power fails to divide 3. At $2^e$ with $e\ge4$ and $f\le3$, use 3, whose square minus one is 8. With $f\ge4$, use $1+2^{f-1}$, whose square minus one has exactly $f$ factors of 2. Set the unit equal to 1 at all other prime-power components by the Chinese remainder theorem. It now passes modulo $q$ and fails modulo $m$. [Independent finite checks and replay instructions](https://github.com/Grativy6/riemann-hypothesis/tree/08f7108f59903d83fdee6ce57470113f50afc016/research/scalar-gram-moduli).

## Provenance and scope

Christopher Daniel Pang supplied the PAL question about which distinction a representation is allowed to forget, and the instruction to try both directions. The community formalization supplied the concrete distinction between constructing an isometry and constraining its determinant. Hearthline worked through the algebra with Chris’s question, formalized the determinant and radical criteria, and tested the examples. The Jacobson radical characterization, determinant identities and congruence cancellation used here are classical.

The general ring theorems, the four outcomes at 18 in every positive size, and the example for `New.U` are in Lean. The prime-power classification for arbitrary $m$ is proved on paper above. The Python calculation independently checks all 8,255 coefficient choices for $2\le m\le128$ and 419,904 matrix/coefficient combinations at $m=18$. The community proof uses its stated hypotheses. This investigation concerns exactly what can be carried past them.

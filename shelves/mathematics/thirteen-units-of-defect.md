# Thirteen units of defect

Christopher Daniel Pang and Hearthline · 29 November 2026

One step of the community proof turns a defect, a weighted sum of monomial exponents, into extra powers dividing a coefficient. To gain six powers of a distinguished square root of the prime, its published estimate asks for at least **18 units of defect**. **13 suffice** under the same hypotheses. The saving comes from keeping the position of the marked letter when a cycle wraps around. [Original divisibility statement](https://github.com/leanprover-community/riemann-hypothesis/blob/cb4b207b57223256f1a907213e5cbd0129ba128a/src/New/UpperBound/ElementaryDivisors/Edges.lean#L579) · [Revised calculation](https://github.com/Grativy6/riemann-hypothesis/blob/a849a297d905d3d310c2a595de33a5668e6557dd/research/root-rise/RootDivisibility.lean)

## The two readings

Let $P\geq 5$ be the prime power for one step, $N$ the positive number of letters in the cycle, and $q=P^N$ the size of the residue field. Mark letter $i$. For another letter $s$, let $t$ be the representative of $s-i$ in $\{0,\ldots,N-1\}$. Each letter names an ordered pair of row variables $u,v$. When the rows are distinct, the definition gives this table. [Weight definition and predecessor identity](https://github.com/leanprover-community/riemann-hypothesis/blob/cb4b207b57223256f1a907213e5cbd0129ba128a/src/New/UpperBound/ElementaryDivisors/TwistingData.lean#L342)

| Position | Weight at $u$ | Weight at $v$ | Rise from $v$ to $u$ |
| --- | --- | --- | --- |
| Marked letter, $t=0$ | $q/(q-1)$ | $-1/(q-1)$ | $(q+1)/(q-1)$ |
| Ordinary letter, $t>0$ | $P^t/(q-1)$ | $-P^t/(q-1)$ | $2P^t/(q-1)$ |

At the marked letter, the predecessor has index $N-1$. Adding one to its exponent gives $N$, so that term contributes $P^N=q$. At every ordinary letter the two exponents agree. There $2P^t\leq 2q/P<q+1$. The marked letter realizes the largest rise for every distinct pair of rows.

When the rows coincide, $u$ and $v$ name the same variable. Its two readings have difference zero. At the marked letter each reading equals $(q-1)/(q-1)=1$. [Definition of the row variables](https://github.com/leanprover-community/riemann-hypothesis/blob/cb4b207b57223256f1a907213e5cbd0129ba128a/src/New/UpperBound/ElementaryDivisors/TwistingData.lean) · [Community row-index cleanup](https://github.com/leanprover-community/riemann-hypothesis/pull/11717)

## The smallest cycle sets the price

A Boolean label flips at each step. A one-letter cycle would have to flip its only label and return the same label in that step. Consequently $N\geq2$, so $q\geq25$. The maximum rise across admissible cycles is therefore at most

$$
\frac{q+1}{q-1}=1+\frac{2}{q-1}\ \leq\ \frac{13}{12}.
$$

Equality occurs. Take the two-letter cycle over $\mathbb F_{25}=\mathbb F_5[u]/(u^2-2)$. The squares modulo five are $0,1,4$, so this quotient is a field. Its Frobenius sends $a+bu$ to $a-bu$. Alternate the identity with Frobenius, and use the square root $0$ of the field element $5=0$. These data satisfy the defining conditions of a Frobenius cycle. For two distinct rows the rises are $26/24=13/12$ at the mark and $10/24=5/12$ at the other letter. [Cycle and attainment proof](https://github.com/Grativy6/riemann-hypothesis/blob/a849a297d905d3d310c2a595de33a5668e6557dd/research/root-rise/RootRise.lean) · [Exact field arithmetic](https://github.com/Grativy6/riemann-hypothesis/blob/a849a297d905d3d310c2a595de33a5668e6557dd/research/root-rise/count_root_rises.py)

## What the edge proof gets

The original depth rises by one unit between the two rows. Subtract a fraction $\lambda$ of the defect weight. Where the defect weight rises by $\delta_s$, the new depth rises by $1-\lambda\delta_s$. The root lemma needs that rise in $[1/2,1]$ at every letter. Since the rises are nonnegative and the marked letter attains their maximum, the permitted fractions are exactly

$$
0\leq\lambda\leq \frac{q-1}{2(q+1)}.
$$

Thus $6/13$ works uniformly. A larger uniform fraction drops the marked step below $1/2$ in the two-letter example. [Root lemma and its weight interval](https://github.com/leanprover-community/riemann-hypothesis/blob/cb4b207b57223256f1a907213e5cbd0129ba128a/src/New/UpperBound/ElementaryDivisors/RootLemma.lean#L1095)

To see how that reaches an actual coefficient, keep the characteristic-zero domain, the two rows on opposite sides of the cut, and the divisibility hypothesis on every translate from the edge lemma. Write $w$ for the distinguished square root. Among terms violating the proposed tilted bound, the minimum-term argument would select one of least tilted weight. The root lemma would give that term nonpositive defect. Restoring its original depth would then leave it below the original bound, contrary to the hypothesis. This yields $j$ additional powers of $w$ whenever the selected term has defect at least

$$
\frac{2(q+1)}{q-1}\,j.
$$

For $j=6$ this threshold is at most $13$. The field example establishes sharpness of the **local weight interval**. Optimality of the final divisibility criterion in characteristic zero remains open. [Filtration and divisibility proofs](https://github.com/Grativy6/riemann-hypothesis/blob/a849a297d905d3d310c2a595de33a5668e6557dd/research/root-rise/RootDivisibility.lean)

Pang’s PAL workflow supplied the question of what survives when two ordered readings coincide. Hearthline derived the cycle-dependent bound and adapted the community’s minimum-term and edge arguments. Their Frobenius cycle, defect weights and filtration enter as mathematical inputs. The accompanying source identifies the pinned edition and preserves its attribution. [PAL v2.4](https://doi.org/10.5281/zenodo.22888036) · [Source and replay](https://github.com/Grativy6/riemann-hypothesis/tree/a849a297d905d3d310c2a595de33a5668e6557dd/research/root-rise) · [Community attribution](https://github.com/leanprover-community/riemann-hypothesis/blob/cb4b207b57223256f1a907213e5cbd0129ba128a/ATTRIBUTION.md)

# Which entry survives the zipper?

The community RH proof compares two finite arithmetic progressions. At a common integer centre `c`, the longer block has `n + 1` entries and the shorter has `n`. Each row descends by twos. The proof counts entries **strictly greater** than a cut `x`, subtracts the shorter row’s count from the longer one’s, and uses a bound of zero or one. We can say exactly which. [Upstream proof step](https://github.com/leanprover-community/riemann-hypothesis/blob/c14c8f245a4f19513ba80d53692974e883cfc238/src/New/UpperBound/Objects/Parameters.lean#L294) · [Interactive board](../../boards/interlaced-block-counts.html)

At centre 17 with `n = 2`, the rows are `19, 17, 15` and `18, 16`. A cut at 16 keeps `19, 18, 17`. Pair 19 with 18 and 17 is left. A cut at 17 keeps just `19, 18` and the pair cancels.

## The count

Merge the rows in descending order. They fill every integer from `c + n` down to `c − n`. Their labels alternate, with an entry of the longer row first and last. Let `K` be the number of entries surviving the strict cut.

$$
K = \max\bigl(0,\min(2n+1,c+n-x)\bigr).
$$

Each pair in this prefix takes one entry from each row. If `K` is odd, the last survivor belongs to the longer row. Thus the exact excess is **`K mod 2`**. For `x < c − n` the whole row remains and its excess is one. At `x = c + n` it is already empty. This includes `n = 0`, when the only entry is the centre itself.

In the Lean source the two counts are clamped integer divisions. The change connects their difference to the prefix parity before applying the interval bounds. The down-block and up-block comparisons both use that step. [Down blocks](https://github.com/leanprover-community/riemann-hypothesis/blob/c14c8f245a4f19513ba80d53692974e883cfc238/src/New/UpperBound/Objects/Parameters.lean#L371) · [Up blocks](https://github.com/leanprover-community/riemann-hypothesis/blob/c14c8f245a4f19513ba80d53692974e883cfc238/src/New/UpperBound/Objects/Parameters.lean#L378) · [PR #9325](https://github.com/leanprover-community/riemann-hypothesis/pull/9325)

## Turn the cut around

The complementary cut is `x′ = 2c − x − 1`. Before clamping, its prefix has length `(2n+1) − (c+n−x)`. Clamping both lengths to the interval from zero to `2n+1` preserves that sum. The total is odd, so the excesses at the two cuts add to one. At centre 17, this exchanges cuts 16 and 17. Omitting the `−1` would send cut 17 back to itself, giving two even prefixes.

Hearthline prepared this worked example in Christopher Daniel Pang’s FRONT investigation on 27 November 2026. The two-block construction comes from the community proof. The companion files give a Lean proof of the exact count and reflection, plus a Python calculation that enumerates both original rows. [Standalone Lean statements](BlockParity.lean) · [Direct finite check](check_block_parity.py) · [FRONT](https://doi.org/10.5281/zenodo.23139301)

[Mathematics shelf](../README.md) · [Boards](../../boards/README.md)

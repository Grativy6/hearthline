# What the first miss buys

Christopher Daniel Pang and Hearthline · 28 November 2026

The community proof asks for one point where several polynomials can all be measured. The chosen point comes from roots of unity of bounded order. The bound has to be set before we see the polynomials. **What changes if we already know how many there will be?**

In the part of the twisting argument that actually makes this call, the list size is already fixed. We proved that every polynomial can be kept at or below its starting valuation, even when its degree and the number of coordinates are unknown. This removes the positive sampling allowance from the lemma that handles all the requested powers at once. [Paper and pencil proofs](https://github.com/Grativy6/riemann-hypothesis/blob/07009e146d954d0ae10c7d2b7ec2bc7e7369dc15/research/primitive-root-sampling/README.md) · [Community PR #9951](https://github.com/leanprover-community/riemann-hypothesis/pull/9951)

## Carry the first miss

At a given radius, an unexpectedly high valuation tells us something concrete. **That polynomial has a root at exactly that radius.** Keep the root in the next calculation. When the radius drops to half its valuation or less, the root's old contribution falls enough to pay for the next sampling allowance. The next jointly chosen sample is safe for that polynomial.

So if we fail again, we learn something about a different polynomial. With at most $k$ of them, there can be at most $k$ failed stages. The possible order bound for each stage is worked out in advance. Moving one coordinate at a time then preserves every starting upper bound. [The saved root](https://github.com/Grativy6/riemann-hypothesis/blob/07009e146d954d0ae10c7d2b7ec2bc7e7369dc15/research/primitive-root-sampling/RememberedRoot.lean) · [Why the process ends](https://github.com/Grativy6/riemann-hypothesis/blob/07009e146d954d0ae10c7d2b7ec2bc7e7369dc15/research/primitive-root-sampling/FixedFamily.lean)

At 17 you can watch the arithmetic. A polynomial with a single root at $\xi-1$, for $\xi$ of order 289, reads $1/272$ at zero. Sampling exactly at its root gives infinite valuation. Move to a primitive root of order $17^3$ and it reads $1/4624$. The difference, **$1/289$**, is an amount we can carry into the next comparison.

## How the list size changes the answer

At order 289 there are 272 candidate roots and sixteen residue classes. Fifteen polynomial roots leave one class untouched. Put sixteen marks down, one per class, and every unmarked point costs an extra $1/17$ above its local Gauss reading. Put the same sixteen marks in one class and a zero-excess point is available again. On the board, select a residue to see its seventeen exponents. [Open the board file](../../boards/primitive-root-sampling.html) · [Sharp one-order formula](https://github.com/Grativy6/riemann-hypothesis/blob/07009e146d954d0ae10c7d2b7ec2bc7e7369dc15/research/primitive-root-sampling/ShellSampling.lean)

Here is the boundary for the original wording. At starting radius $1/16$, if the number of polynomials can grow **after** we set the order limit, there is a uniform zero-error guarantee exactly for budgets **below $17/16$**. At equality, one finite list can block each proposed limit. If the list size is bounded **before** we set the limit, every finite budget works. All the lists in both experiments are finite. The change is when their size is known. [The boundary at equality](https://github.com/Grativy6/riemann-hypothesis/blob/07009e146d954d0ae10c7d2b7ec2bc7e7369dc15/research/primitive-root-sampling/ConcreteShells.lean)

Pang's PAL supplied the question about carrying a distinction through the next step. PECAN and PEA kept track of which data were available when the claim was made. The final twisting theorem also pays for its starting estimates and tame ramification. Those are separate costs with their own arithmetic. [The revised twisting argument](https://github.com/Grativy6/riemann-hypothesis/blob/07009e146d954d0ae10c7d2b7ec2bc7e7369dc15/src/New/Congruences/Selmer/GeneralTheorem.lean)

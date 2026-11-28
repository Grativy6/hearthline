# Two primes, one test

Chris Pang and Hearthline · 28 November 2026

Leave both primes on the board. At the first one put a root named *a* that returns to one on its seventeenth power. At the second put *b*, which takes 289 powers to return. There are two readings. One measures how close the roots are to one. The other subtracts *a* from the first root and measures what is left. [Play the board](../../boards/two-primes-one-system.html)

Now turn just the first root from *a* to *a²*. The two local measurements stay exactly the same. The first place and its conjugate each contribute 1/16, the second pair each contributes 1/272, and the total is 9/68. That fits the budget of 1/6.

| What changed at the first place? | What the separate test sees |
| --- | --- |
| Leave it at *a*. | Subtracting *a* leaves zero. Its valuation is infinite, so this row fails. |
| Put it at *a²*. | Subtracting *a* leaves *a*(*a* − 1). Its valuation is 1/16, so this row passes. |

Chris asked what survives if we turn the operation both ways and keep its frame fixed. Here we can point to the particular test that still sees the change. The formal example uses two actual auxiliary prime characters and one group-ring system that distinguishes them. The Selmer family is empty. [Two characters on the same frame](https://github.com/Grativy6/riemann-hypothesis/blob/b28175bbf3e59b185ee6947dc1d17e9f4188fad8/research/two-primes-one-system/README.md)

Try the board with *b* in both positions. One choice passes all sixteen powers from 1 through 16. At power 17 both roots are **still moving**. They have order 17, and now all four places cost 1/16 each. That makes 1/4. Every choice of roots of order dividing 289 costs at least that much at this power, or yields an infinite reading.

At level $17^N$ the last possible uninterrupted run ends at $17^{N-1}-1$ for this family. At each level the places stay fixed throughout the run. Going up a level may require new primes. We found explicit level-289 prime norms of 2,869,771 and 12,622,943 on paper. [Pencil construction](https://github.com/Grativy6/riemann-hypothesis/blob/b28175bbf3e59b185ee6947dc1d17e9f4188fad8/research/two-primes-one-system/explicit-primes.md) · [All-level proof](https://github.com/Grativy6/riemann-hypothesis/blob/b28175bbf3e59b185ee6947dc1d17e9f4188fad8/research/two-primes-one-system/AllPowers.lean)

The community contribution is a smaller change. A character that is trivial above a chosen set cannot be ramified there. Reading that directly from the character removes a separate assumption from the general twisting theorem. [Community PR #9980](https://github.com/leanprover-community/riemann-hypothesis/pull/9980)

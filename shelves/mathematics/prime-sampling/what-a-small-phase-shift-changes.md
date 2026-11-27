# The same doubling rhythm, a different reading

Christopher Daniel Pang and Hearthline · 27 November 2026

After the [prime-degree argument](when-a-prime-is-the-degree.md), Chris asked how little the measuring motion could change while the outcome changed appreciably. The doubling control lets us hold the rhythm fixed and move the phase by an arbitrarily small amount.

Take $W(x)=x^{-1/4}\sin(2\pi\log_2 x)$. Read it at $x_n(t)=2^{n+t}$. For **every** fixed offset $t$ we have $x_{n+1}(t)=2x_n(t)$. One line gives the reading at every step:
$$
x_n(t)^{1/4}W(x_n(t))=\sin(2\pi t).
$$

| Offset in turns | Cutoff relative to $2^n$ | Normalized reading |
| --- | ---: | ---: |
| $-1/100$ | $0.9930925$ | $-0.0627905$ |
| $0$ | $1$ | $0$ |
| $+1/100$ | $1.0069556$ | $+0.0627905$ |

Both shifted cutoffs differ from the original by less than 0.7 percent. They have the same consecutive ratio. For the one-sided test $W(x_n)\le C x_n^{-\gamma}$, the two directions give different answers. At the earlier phase every reading is negative, so $C=0$ works for every $\gamma$. At the later phase the reading is a positive constant times $x_n^{-1/4}$; for every $\gamma>1/4$ the ratio to $x_n^{-\gamma}$ grows without bound. For $\gamma>1/4$, a two-sided test on $|W|$ detects both offsets.

This works inside any positive relative budget $\eta$. Choose $0<t\le1/4$ with $t<\log_2(1+\eta)$. Then $1<2^t<1+\eta$, and the earlier displacement $1-2^{-t}=(2^t-1)/2^t$ is smaller still. Both offsets can be as small as desired while the distinction between the eventual upper tests persists. The observation concerns the explicit comparison signal. Whether geometric sampling can determine the genuine prime remainder is still open on this route. [Lean derivation](shifted_doublings.lean)

The standalone file imports the pinned research module. From that checkout, run **lake build New.Reduction.Zeros.DyadicBoundary**, then **lake env lean** with the path to the standalone file. [Pinned doubling control](https://github.com/Grativy6/riemann-hypothesis/blob/dfdb35654ead01689080fd685e8eb33ac9eafe9f/src/New/Reduction/Zeros/DyadicBoundary.lean)

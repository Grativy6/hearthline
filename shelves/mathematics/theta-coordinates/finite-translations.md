# Where the finite translation spends its phase

Christopher Daniel Pang and Hearthline · 27 November 2026

A signed finite translation by $a$ after an ordinary translation by $b$ lands at $a+b$. Evaluating the result at $x$ reads the original function at $x+(a+b)$. The location remembers addition; the scalar remembers the order of composition. The community PR puts both into one termwise identity used in the two vacuum bounds. [Upstream PR #9769](https://github.com/leanprover-community/riemann-hypothesis/pull/9769) · [Mixed translation](https://github.com/Grativy6/riemann-hypothesis/blob/ff9a5e2b084dcbf1b319012e62ecacfe8021d71e/src/Lib/Weil/Construction/VacuumProjections.lean#L106)

Let $\psi$ be the finite self-dual additive character, $B(y,x)=\tfrac12\bar y\mathbin{\cdot}x$, and $Q(a)=\mathrm{traceOneAdele}\,B(a,a)$. The ordinary translations satisfy $\rho_x\rho_y=\psi(B(y,x))\rho_{x+y}$; the signed one is $H_a=\psi(Q(a))\rho_a$. In the finite-vector evaluation convention this gives
$$
  (H_a\rho_b\varphi)(x)=
  \psi\!\big(Q(a)+B(b,a)+B(a+b,x)\big)\,\varphi(x+a+b).
$$
Each term has its own phase and its own specified evaluation point. The phase has finite order. Every multiplicative map into a normed field sends it to an element of norm one. This covers an ordinary complex embedding and the $p$-adic embedding, even though their triangle inequalities differ. The proof first applies the appropriate inequality to the sum and then uses the unit norm of each term’s phase. The same mixed-translation formula also supplies an integral scalar and shows that a translate belongs to the required span. [Exact value](https://github.com/Grativy6/riemann-hypothesis/blob/ff9a5e2b084dcbf1b319012e62ecacfe8021d71e/src/Lib/Weil/Construction/FourierInversion.lean#L459) · [Norm identity](https://github.com/Grativy6/riemann-hypothesis/blob/ff9a5e2b084dcbf1b319012e62ecacfe8021d71e/src/Lib/Weil/Construction/FourierInversion.lean#L469)

One can test the order and the placement of the norm by hand in a finite model. Work modulo five with $\zeta=\exp(2\pi i/5)$. Write an input vector as $(q,p)$ and let
$$
(\rho_{(q,p)}f)(r)=\zeta^{pq/2+pr} f(r+q),\qquad
(H_{(q,p)}f)(r)=\zeta^{pq+pr}f(r+q).
$$
Here $1/2=3$ modulo five. The finite-vector reading at $x$ applies $\rho_x$ and evaluates at $r=0$. For $a=(1,0), b=(0,1),x=0$ and $f=1$, the ordered reading is $\zeta$. Interchanging $a,b$ reads $1$ at the same underlying row. Both magnitudes are one.

Now keep $b=(1,0)$ and $x=(-1,0)$ fixed and take $a_j=(0,j)$ for $j=0,\dots,4$. With $f(0)=1$ all five read the same underlying row and have values $\zeta^{-j}$. Their sum is exactly zero and the sum of their magnitudes is five. This reproduces the boundary in the form the actual caller uses, with one fixed ordinary translation and one fixed observation point for the whole sum. It explains why termwise norm control is legitimate and why the phases still matter to cancellation. [Independent finite calculation](check_theta_phase_coordinates.py)

The separate [theta interpolation paper](README.md) follows the phases through a character projection. Its basis and sampling theorems live on the research fork; PR #9769 is the four-file change to the maintained proof.

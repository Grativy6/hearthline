# Reading a theta function at exactly its dimension

Christopher Daniel Pang and Hearthline · 27 November 2026

**One well-placed set of ordinary point values determines the whole theta function.** For the scaled lattice in the community proof, the number of values is $M=N^r$, the complex dimension of the space. At a good anchor, any $M$ prescribed complex values interpolate to exactly one function. At a bad anchor, a specific nonzero translated vacuum can read zero at every one of those points. We prove which anchors work, give the inverse formula, and identify where it can amplify small errors. [Raw interpolation criterion](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaOrbitInterpolation.lean#L135) · [Explicit interpolation](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaPointDecoder.lean#L57) · [Two-mode board](../../boards/two-theta-readings.html)

## Which points and which functions

Let $L$ be the proof’s ideal lattice in rational vectors over its CM field $E$. Take an element $\delta$ integral at the finite places with $\delta\bar\delta=N$ a positive integer. The smaller lattice is $H=\bar\delta L$ and the larger lattice is $K=\delta^{-1}L$. Let $\gamma_j$ represent the quotient $L/H$ and $y_i$ represent $K/L$. Each quotient has $M$ elements. Here $r$ is the number of infinite places of $E$ times the number of vector coordinates. Both quotients are allowed arbitrary complete representative systems. [Community count of the two quotients](https://github.com/leanprover-community/riemann-hypothesis/blob/8c828edadfd659acdec2107f13ecf010284f919a/src/Lib/Weil/Construction/FourierInversion.lean#L311)

A theta function here is an entire function fixed by the project’s signed translations $S_\ell$ for every $\ell\in H$. Fix a standard space with its nonzero vacuum theta function $\Theta$. Put $v_i=T_{-y_i}\Theta$, where $T$ is the rational translation with its exponential multiplier. The community inversion theorem already expands every such function in the $v_i$. We show independence, give the basis as a Lean object, and read the coefficients back. [Community spanning theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/8c828edadfd659acdec2107f13ecf010284f919a/src/Lib/Weil/Construction/FourierInversion.lean#L356) · [Translated vacuum basis](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaPhaseBasis.lean#L63) · [Exact dimension](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaPhaseBasis.lean#L80)

## How the phase picks a class

Write $\psi(g,u)$ for the project’s commutator phase. Its magnitude is one. Since $S_g\Theta=\Theta$ for $g\in L$, the shift $S_g$ acts on $v_i$ by multiplication by $\psi(g,-y_i)$. Weight the same signed shifts by a reference phase and average:
$$
 P_uF=\frac1M\sum_j\psi(\gamma_j,u)\,S_{\gamma_j}F.
$$
On $v_i$ the product of the two phases is $\psi(\gamma_j,u-y_i)$. The character sum is $M$ when $u-y_i\in L$ and zero otherwise. Thus $P_{y_i}$ returns precisely the $i$-th component. These projections sum to the identity on the theta space; composing two different ones gives zero. If one class is omitted, its basis vector and zero agree on all the remaining projections. [Calculation on one mode](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaPhaseSelector.lean#L41) · [Resolution of the identity](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaPhaseProjection.lean#L34) · [Omission witness](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaPhaseBasis.lean#L109)

Moving both $u$ and $v$ by the same admissible vector leaves the detection test unchanged because their difference stays fixed. Moving a reference by a lattice vector leaves the selector itself unchanged. Changing the lift of a basis translate can still multiply that vector by a scalar of magnitude one. [Moving both positions](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaPhaseObservations.lean#L42) · [Exactly identical selectors](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaPhaseSelector.lean#L97) · [Change of basis lift](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaPhaseObservations.lean#L33)

## From function-valued projections to ordinary point values

A projection $P_uF$ is a *function*. To count the actual scalar measurements, fix an anchor $z$, write $r_j=\operatorname{realImage}(\gamma_j)$, and read the **same** $M$ numbers $d_j=F(z+r_j)$ for all the coefficients. The signed translation in the analytic model has a known nonzero multiplier $m_j(z)$:
$$
  (S_{\gamma_j}F)(z)=m_j(z)\,F(z+r_j).
$$
It includes an exponential of the Hermitian form. Its magnitude belongs in the calculation. For the basis functions the row identity is
$$
  m_j(z)\,v_i(z+r_j)=\psi(\gamma_j,-y_i)\,v_i(z).
$$
The evaluation matrix has an invertible diagonal row factor, a finite Fourier matrix, and a diagonal column factor with entries $v_i(z)$. If $F=\sum_i c_i v_i$ and $v_i(z)\ne0$, the inverse gives
$$
  c_i=\frac{\sum_j\psi(\gamma_j,y_i)\,m_j(z)\,d_j}{M\,v_i(z)}.
$$
Each coefficient uses the same raw readings; only the phase weights and the final calibration change. [Matrix entry](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaPointDecoder.lean#L28) · [Coefficient decoder](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaPointDecoder.lean#L42)

The raw evaluation map is injective **if and only if every $v_i(z)$ is nonzero**. If $v_i(z)=0$, the row identity makes that mode vanish at every orbit point $z+r_j$. Conversely, the displayed inverse recovers every coefficient at a good anchor. Good anchors form an open dense set: each translate is a nonzero holomorphic function, and finitely many open dense nonvanishing sets have open dense intersection. At such an anchor the evaluation map is bijective, since its domain and codomain both have dimension $M$. Fewer than $M$ complex-linear scalar measurements cannot be injective on this space. This is an existence and sharpness theorem. It gives an explicit calibration test at a proposed anchor. [Open dense set of interpolation anchors](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaOrbitInterpolation.lean#L151) · [Lower bound for any linear measuring scheme](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaOrbitInterpolation.lean#L165)

There is an alternative when one wants to follow the mode physically. Take one point $z_0$ at which the original $\Theta$ is nonzero. Evaluating $P_{y_i}F$ at $z_0+\operatorname{realImage}(y_i)$ returns to the same underlying $\Theta(z_0)$ after the shift in $v_i$. The exponential factor is nonzero. This gives a separate calibrated point for every mode. More general scalar surveys work precisely when each class is probed at least once where its basis value is nonzero. [Moving anchor](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaScalarReadings.lean#L31) · [Complete scalar surveys](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaScalarReadings.lean#L69)

## What exact recovery costs in precision

If the raw readings have errors $e_j$, the change in decoded coordinate $i$ satisfies
$$
  |\Delta c_i|\le\frac{\sum_j |m_j(z)|\,|e_j|}{M\,|v_i(z)|}
$$
at a calibrated anchor. The denominator can matter. If a given basis mode has a node, then in **every** neighborhood of that node there are bijective anchors where every raw reading of that same unit-coordinate mode is smaller than any prescribed positive tolerance. This follows from continuity on the finite orbit and density of good anchors. The node is an explicit hypothesis of this last statement. [Decoder error bound](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaPointDecoder.lean#L76) · [Near-node witness](https://github.com/Grativy6/riemann-hypothesis/blob/0d41039190f5393c84b1814f388971b357c8a75a/src/Lib/Weil/Construction/ThetaPointDecoder.lean#L92)

For a pencil example take two calibrated Fourier rows, $3+b c$ and $3-b c$. With $b=1/100$ and $c=-2$ the readings are $2.98$ and $3.02$. Add $0.01$ to the first and subtract $0.01$ from the second. Now the recovered $c$ is $-1$. At $b=0$ changing $c$ leaves both exact readings equal to $3$. These numbers illustrate the two-mode algebra. The theorem uses the actual translated vacuum values for its chosen field, space and anchor. [Recompute the finite examples](check_theta_phase_coordinates.py)

## How this connects to the maintained proof

In a related part of the finite adelic Weil representation the multiplier **is** a root of unity. Its image under every multiplicative map to a normed field has magnitude one. Our upstream change combines the two translations before applying that fact in the ordinary and $p$-adic vacuum bounds. The analytic theta row above retains its own multiplier $m_j(z)$ throughout. [Read the finite translation calculation](finite-translations.md) · [Community PR #9769](https://github.com/leanprover-community/riemann-hypothesis/pull/9769)

Chris Pang’s PAL and FRONT question was which distinctions a moved measuring point can still read and what the method must carry to reconstruct its input. The community credits Levent Alpöge and Claude for the underlying RH proof. Its theta dictionary, dual-lattice character sums and vacuum inversion are the mathematical inputs here. The general Frobenius/Appell–Humbert dimension formula is already formalized in the maintained tree. This research extension provides the basis, selectors, exact observation tests and point decoder for these particular lattices. [Existing dimension formula](https://github.com/leanprover-community/riemann-hypothesis/blob/8c828edadfd659acdec2107f13ecf010284f919a/src/Lib/Shimura/ComplexTheta/DimensionFormula.lean#L586) · [Typed dependency reader](trace_theta_inputs.lean)

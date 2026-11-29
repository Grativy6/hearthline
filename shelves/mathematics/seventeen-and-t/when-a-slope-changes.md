# What survives a change of slope?

On a 17-by-17 board, the rule at one position used to be “the first reading is zero.” Change it to “the two readings agree.” The point $(1,1)$ now gets through and $(0,1)$ drops out. Keep both rules and only the origin survives. Chris’s question about what gets carried made us look at the position of the rule as well as the numbers written in it. [Try both operations](../../boards/when-a-slope-changes.html)

The community descent has two lists. One says where a class may ramify. The other says where it must pass a tie. At a genuinely fresh prime, applying slope zero leaves the old group exactly intact. If the position is empty in the tie list but already on the ramification list, that same zero rule can cut out a real class. We exhibited the strict cut in the named two-prime example. The separate community contribution also shows why the local length comparison only needs a prime away from $\ell$, its chosen tame generator, and freshness at the relevant places. [Pencil proof](https://github.com/Grativy6/riemann-hypothesis/blob/8f60768c396e906019fbd90ca615deaf423c9a23/research/changing-a-slope/slope-changes.md) · [The two lists in the example](https://github.com/Grativy6/riemann-hypothesis/blob/8f60768c396e906019fbd90ca615deaf423c9a23/research/changing-a-slope/UntiedAllowance.lean) · [Community change](https://github.com/leanprover-community/riemann-hypothesis/pull/11183)

At the prime 2,869,771 we found two classes at the very same generator and arithmetic Frobenius. Each has an invertible reading that picks out exactly one slope modulo 289. Each passes a slope that excludes the other. Multiply either class by 17 and the reading still exists. It now accepts exactly the slopes agreeing with the original modulo 17. On the displayed quadratic board that leaves 289 possible lifts out of 83,521. This count belongs to the board’s coefficient ring. [Two actual classes](https://github.com/Grativy6/riemann-hypothesis/blob/8f60768c396e906019fbd90ca615deaf423c9a23/research/changing-a-slope/TwoSurvivingSlopes.lean) · [The surviving digit](https://github.com/Grativy6/riemann-hypothesis/blob/8f60768c396e906019fbd90ca615deaf423c9a23/research/changing-a-slope/ScaledReading.lean)

The paper also identifies what two slope tests can retain in any module. After factoring out classes invisible to both measurements, their common part consists exactly of the realized Frobenius readings killed by the difference of the slopes. [The quotient and its inverse correspondence](https://github.com/Grativy6/riemann-hypothesis/blob/8f60768c396e906019fbd90ca615deaf423c9a23/research/changing-a-slope/SharedTies.lean)

Christopher Daniel Pang and Hearthline · 29 November 2026. [Earlier study of the tame selector](what-fixes-the-frobenius-lift.md)

## Follow-up on the full module

The paired readings now identify every class in this named untied module. The paired tame kernel consists of the zero class. [Whole-module calculation](which-slopes-can-we-keep.md).

## Unresolved

Which numerical choices occur together in a complete auxiliary tuple, including its cross-prime character and neighbourhood conditions?

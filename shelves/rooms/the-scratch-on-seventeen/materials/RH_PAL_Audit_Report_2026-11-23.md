# PAL/APCI-guided audit of the announced RH proof

**Date:** 23 November 2026  
**Prepared for:** Christopher Daniel Pang  
**Purpose:** Look for multiple concrete failures in the RH proof using PAL's Mathematical Realization Atlas and the existing PAL/APCI Lean work.

## Result

**No RH-proof-invalidating defect was established in this pass.** Eight concrete attack routes were examined, along with two additional atlas-derived patterns for which no offending RH step was located. Several initially plausible attacks are blocked by explicit hypotheses and constructions in the inspected source.

The most consequential correction is the proposed zero/infinity collision. A conversion that sends both zero and infinity to natural zero loses information on its unrestricted domain. But the actual `VVle` interface requires the relevant lengths to be finite, and the consumer uses that finiteness proof before converting. The unrestricted collision therefore does **not** refute that interface. Further upstream, finiteness and nonzero-cardinality guards also survive in the inspected arithmetic calculations.

The research produced something reusable: a source-level map of the attempted attacks, exact remaining review boundaries, and a fresh native build of the APCI project plus seven new interface-test theorems. All seven new theorems report no axiom dependencies. They include successful repairs and domain restrictions, so the tests distinguish a harmful loss from a harmless conversion.

**Primary verdict for a complete audit of the RH proof: incomplete.** This was a targeted adversarial reading and a separate APCI test build. It was not a full RH rebuild, kernel audit, or independent reconstruction of the whole argument. The absence of a defect in these inspected routes is the result of this pass, not a whole-proof certificate.

## Sources and execution scope

| Material | Exact source inspected |
|---|---|
| RH source | `leanprover-community/riemann-hypothesis`, commit `40e56bab026552e089d7afcfeff08d2defb9c005` |
| PAL Lean repository | `Grativy6/PAL-Lean-Audit`, commit `5d5f88d283cd3fdab27aa2c7d91ceb0745653cd0` |
| Historical APCI repository | `Grativy6/APCI-Lean-Audit`, commit `217112def9767cb5dbddf616491e1d9c704a37cc` |
| APCI build input | Migrated `projects/APCI` at the pinned PAL revision |
| Conceptual audit sources | Supplied PAL v2.4 Atlas, Mechanical Structural Spine, Conformance Tests, Obligation and Decision Ledger, and Compatibility Note |
| Navigation aid | `nasqret/riemann-rev`, pinned reading map; original RH files were inspected for the findings below |

The historical and migrated APCI `Interface.lean` and `Controls.lean` have matching Git blob identities. The historical PAL Attack Run 0003 concerns v2.1; it has not been relabelled as verification of the entire v2.4 atlas.

The RH source endpoint declares `riemannHypothesis : RiemannHypothesis` unconditionally. Finding a named input in an intermediate lemma does not establish that the final theorem assumes that input without proof. Throughout this report, **uninspected dependency** means a boundary of this review, not an identified missing premise in the source.

Sources: [RH endpoint][main], [PAL repository][pal], [historical APCI][apci]. Source identities and build logs are included in the accompanying research pack.

## What PAL and APCI contribute

The useful test is sharper than asking whether a representation loses any information. Let

\[
\tau:W\to T,\qquad q:W\to Q
\]

be the retained representation and the requested answer, on the **actual admissible input domain**. An exact decoder on the reachable image exists precisely when

\[
\tau(u)=\tau(v)\ \Longrightarrow\ q(u)=q(v).
\]

A defect needs two admissible inputs with the same retained representation but different required answers. The full retained representation includes side data. The admissible domain includes the theorem's hypotheses. A proof of finiteness can exclude an infinity witness; an independently retained tag can separate it; a weaker requested answer may never have needed the lost information.

This is the substance of **M-INTERFACE-FIBER** and the inspected APCI interface theorems. PAL's transport controls add another requirement: a carrier equivalence must preserve the specific readout and requested answer, and extension transport must preserve admissibility. The uniformity and generator cards provide separate tests for quantifier order and coverage.

Sources: [APCI interface][interface], [PAL transport controls][transport], [PAL quantifier controls][quantifiers]; supplied Atlas **M-INTERFACE-FIBER**, **M-GEN-COVER**, **M-COMP-NOHIDE**, and Tests **T45–T48, T54–T57, T62**.

## Findings at actual RH interfaces

| ID | Attempted failure | Result at the inspected locations |
|---|---|---|
| RH-01 | Infinity becomes zero through length conversion | Finiteness is required and used before conversion; the proposed unrestricted collision is inadmissible there. |
| RH-02 | Infinite cardinality or zero logarithm erases a size | Finite torsion is supplied; nonzero factors are proved before logarithms. No such erasure found at these sites. |
| RH-03 | Universal statements range over empty hosts or a substitute object | Concrete `LData` and character-field/host witnesses are constructed and applied to matching objects. Deeper assembly remains a review boundary. |
| RH-04 | A parameter-dependent estimate is silently made uniform | The zero is fixed before epsilon; the source retains the allowed dependencies. |
| RH-05 | Averaging cancels the offending zero or omits its character | The target character is retained, weights are positive, and the relevant residue sum is proved positive. |
| RH-06 | Sparse points become complete windows, or uncontrolled tails disappear | Complete windows, tail bounds, and pole conditions are retained in the inspected analytic chain. |
| RH-07 | A rank bound depending on varying auxiliary primes is used as a common bound | The concrete producer chooses one rank before the primes; the finite-to-infinite passage uses a common bound and an increasing union. |
| RH-08 | Pointwise nilpotence is promoted to global nilpotence | The code uses a finite torsion set to prove a weaker modulo-prime property; it does not make that stronger inference. |

### RH-01: the zero/infinity conversion

In `CharacterBoxes/ExistsPageN.lean`, `VVle` carries both a finiteness condition and a numerical bound. Its relevant logical shape is:

\[
\bigl(\forall\ell,e\text{ in scope},\ \operatorname{shaLen}(\ell,e)\ne\top\bigr)
\quad\land\quad
\text{bound on the converted finite lengths}.
\]

`DivinNOfHypV.lean` applies this to the actual `NData` algebraic closure and local data. Its `vvRecord` uses the finiteness result in `ENat.coe_toNat` before the `sha_eq` identification. The source also preserves the corresponding conjunction in `LayeredIsomorphisms/Vvat.lean` and `PartB.lean`.

There is an upstream instance of the same discipline: `ClassCounting/NumThree.lean` first proves the original `shaInv` is not infinity from an extended-number inequality and a finite upper witness. It then takes `toNat` and proves the value agrees with the original extended length.

**Verdict:** the unrestricted conversion is lossy, but no invalid use was established at these call sites. To revive this attack, a new example must satisfy the full actual hypotheses or identify a failure in a specific finiteness producer.

Sources: [VVle][vvle], [vvRecord][vvrecord], [NumThree][numthree].

### RH-02: natural cardinality, torsion, and logarithms

The search also followed a different potential sentinel: natural cardinality of an infinite object. `SUpperOf.lean` obtains finite torsion information before using its cardinality. `TorsStab.lean` transports this through an actual additive equivalence and proves torsion membership is preserved.

In `NumThree.lean`, the two torsion-cardinality factors are proved nonzero before their logarithms are split. In `SFinal.lean`, an upper bound in extended natural numbers gives finite module length. A separate finite-length calculation identifies cardinality with a prime power, and the source derives actual finiteness from that nonzero cardinality.

These are distinct checked locations, not several independent bugs. They answer both the unrestricted `Nat.card` concern and the idea that a zero-valued logarithm is doing the work of a positive size bound at these sites.

Sources: [SUpperOf][supper], [TorsStab][torsstab], [NumThree][numthree], [SFinal][sfinal].

### RH-03: empty domains and object fidelity

`LDataNonempty.lean` constructs the relevant finite set of places, place data, and cyclotomic character. The `LData` type is not just a label for an assumed object. `NData` stores an actual algebraic closure and actual local data for every prime; its length-identification field applies when the mathematical extended length equals a finite natural number, which the consumer establishes.

The character-field route also supplies an object. `supplyOfAdmOf` obtains a field/host and proves `IsChiField` for that same field before applying the window bound. The inspected construction uses an actual fixed field of a character-kernel map inside a cyclotomic field, a quotient-by-kernel Galois equivalence, and the intermediate-field embedding. The sign-twist route handles odd characters.

**Verdict:** the elementary vacuity and unrelated-host objections are answered at these interfaces. The full construction of all geometric and `D7`/`NData` records was not independently audited.

Exact files and locators are recorded in `notes/domain_audit.md` in the research pack. Primary starting sources: [LData definitions][ldata], [LData existence][ldataexists], [IsChiField construction][ischifield], [supplyOfAdmOf][supply].

### RH-04: epsilon and the alleged off-line zero

`TopWin.lean` fixes a hypothetical zero with real part above one half. It then chooses an intermediate exponent and a sufficiently small positive epsilon. Epsilon, the auxiliary family, and the threshold may depend on that fixed zero. This is enough to contradict that zero; one epsilon working simultaneously for every possible zero is unnecessary.

The source takes minimum epsilon cutoffs where several requirements must hold, and preserves whole-window membership. There is no passage to epsilon equal to zero at this bridge.

**Verdict:** the suspected quantifier swap is absent here. A different upstream constant-dependence defect would need its own source exhibit.

Source: [TopWin, `level_of_tiedWin`][topwin].

### RH-05: positive averaging and coverage

The source does not conclude that every individual summand satisfies the bound merely because their average does. Its analytic construction tracks the poles of a weighted transform. At a relevant zero, the multiplicities occur with positive weights in a positive scalar sum; the residue has a common factor multiplying that sum. Coincident zero contributions therefore do not cancel through opposite weights. At real zeros, the needed real-residue sign is proved separately.

The target character's membership is not left to intuition: `Level.mem_cyc` proves it is in the cyclic family's retained set. `LevelFamily` relates the weighted function and the zero-free conclusion to the same level data.

**Verdict:** neither the proposed omission nor the suggested cancellation was found at this bridge. The exact pole computation and coverage proof matter; positivity alone, without those identifications, would not suffice.

Sources: [character membership][membership], [poleData][poledata], [LevelFamily][levelfamily].

### RH-06: sparse windows, tails, and poles

The inspected analytic argument assumes complete late windows, not just isolated good points. Its pole data include a global growth bound, a transform identity in a right half-plane, analytic continuation away from specified poles, nonzero residues, and the necessary real-pole sign.

The localization proof selects its derivative order from the window location and bounds the complement of the window. A single selected order works for the needed frequencies. The one-sided estimate uses the combination of an absolute value and a real part, matching the positive-part information actually available.

Two useful falsifiers of **weakened statements** are retained in the notes:

- Without the real-residue sign, a negative exponential can be bounded above everywhere while its transform still has a right-hand pole.
- Replacing whole windows by isolated late points admits oscillating exponentials with right-hand poles.

Neither is an admissible counterexample to the inspected theorem as stated.

Sources: [landauWindow][landauwindow] and the exact tail, pole, and localization dependencies listed in `notes/analytic_window_findings.md` in the research pack.

### RH-07: common rank and a genuine finite-to-infinite bridge

The concrete dyadic producer fixes the base datum, obtains one bound `g`, and chooses

\[
R=4\bigl(g+6\,M.\mathrm{deg}\bigr)
\]

before introducing the varying primes `q,d`. The costs of permitting those primes are bounded using their specified congruence classes. The two quadratic extensions then account for the factor four in the exponent.

The finite-to-infinite step also retains the missing ingredient that an invalid argument would discard. Each character extends to some finite layer; the images increase; every image has the **same** cardinality bound. Any finite collection of characters belongs to a common layer by taking the maximum of its finitely many extension stages. If the whole space exceeded the common bound, a finite subset would already exceed it. This is the argument implemented by `CardUnion`, rather than a demand that one finite layer contain everything in advance.

The local definitions are strong enough for their use: `CardLe` includes actual finiteness, and `GenLE` gives a surjective linear map from a finite free module. The transport preserves the intended module and the rank bound.

An independent finite diagnostic enumerated subgroup indices for 117 allowed primes below 2000 and exponents 0 through 12: **1,521 checks passed**. This checks those finite quotients only; the source's infinite argument still needs its compactness and extension results.

Sources: [concrete rank producers][rankproducer], [CardUnion][cardunion], [finite-layer transfer][infrk], and the detailed `notes/rank_uniformity_followup.md` in the research pack.

### RH-08: local nilpotence is not being read as global nilpotence

There is a real general distinction: on the space of finitely supported sequences, the left shift kills each vector after enough shifts, but no one power kills every vector. Thus pointwise eventual vanishing does not alone imply nilpotence of the whole operator.

`DualUnip.lean` does something narrower. Finite generation of the dual gives a finite prime-torsion set. The proof takes the maximum of the vanishing exponents over that finite set, then uses divisibility of the dual. Its `Unip` conclusion means a power maps into the prime multiple of the module. It does **not** say that power is the zero operator.

**Verdict:** the general left-shift counterexample attacks a stronger statement than the one used here.

Sources: [DualUnip][dualunip], [TorsFin][torsfin], [the actual Unip definition][unip].

## Two further atlas tests, with no offending RH step located

### Finite compression floors can hide different completed kernels

This is a useful exact countermodel from the atlas direction. In the Hilbert space of square-summable sequences, let `H_n` consist of the first n coordinate directions and define

\[
S_1 e_j=4^{-j}e_j,\qquad
u_j=\sqrt3\,2^{-j},\qquad
S_2=I-u\otimes u.
\]

The geometric series gives `||u||=1`. `S_1` is injective, whereas `S_2 u=0`. Yet both finite compression floors are exactly

\[
a_n=4^{-n}>0.
\]

For `S_2`, this follows from

\[
1-\|P_nu\|^2
=1-\sum_{j=1}^n3\,4^{-j}
=4^{-n}.
\]

So even the entire sequence of finite minimum eigenvalues does not determine whether the completed operator has a kernel. This does **not** say that the full compression matrices agree. Nor does injectivity itself require a uniform positive floor: `S_1` is the counterexample to that stronger requirement.

**Use against RH:** find a particular inference that relies on finite floors alone to exclude a completed kernel. Arbitrarily large finite towers used separately at each scale do not make that inference. No such invalid passage was located in this pass. The rank-union argument above, for example, has a different and explicit uniform-bound mechanism.

Source: supplied Atlas **M-COMP-NOHIDE**, Tests **T46/T48**, and the elementary derivation here. The finite geometric-sum check for n=1 through 16 is included as a diagnostic, not as a proof of the infinite statement.

### Equality after projection need not preserve the requested property

The matrices `diag(1,-1)` and `diag(0,0)` have the same trace, while their kernels differ. Likewise, an abstract equivalence between carriers does not establish that an arbitrary chosen readout commutes with it.

This gives a separate search pattern for a change of host, coefficient field, norm, spectrum, or quotient. At the transports inspected here, actual equivalences and compatibility conditions were present. No specific invalid replacement of the required invariant by a weaker one was established.

Sources: supplied Atlas **M-RETURN-PROJ**, Tests **T62**, and [PAL's explicit transport hypotheses][transport].

## What was actually checked in Lean

Official Lean **4.32.1** was installed only in an isolated local runtime for this task. The official archive SHA-256 matched. The following commands completed successfully in the inspected APCI project:

```text
lake build
lake env lean Audit.lean
lake env lean ReuseCanaries.lean
```

The fresh APCI audit printed dependencies for 15 upstream declarations. The constructive obstruction directions have no axiom dependencies; some converse/existence statements use classical choice, and the total-decoder equivalence uses the standard foundational axioms. These results are recorded individually in the log.

All seven newly printed interface-test theorems have no axiom dependencies:

| New theorem | Purpose |
|---|---|
| `collision_forbids_reachable` | An admissible equal-trace/different-answer pair blocks exact reachable decoding. |
| `collision_forbids_total` | The same pair also blocks total decoding. |
| `missing_status_not_recoverable` | A missing value and known zero cannot be distinguished after both become zero. |
| `postprocessing_does_not_repair` | A function of the same erased value cannot restore the lost status. |
| `retained_status_restores_certificate` | An independent status label supplies the requested distinction. |
| `known_only_domain_has_certificate` | Restricting inputs to known values removes that collision. |
| `erased_quantity_itself_is_recoverable` | A coarser requested question can survive a lossy representation. |

These are tests of the exact interface claims in the new file, not checks of the RH proof. The larger PAL/Mathlib project and the RH project were not rebuilt. The RH source uses its separately pinned toolchain; the APCI runtime is not being presented as an RH build environment.

## Where the next focused investigation should begin

The remaining targets are now specific source dependencies rather than repetitions of the rejected objections:

1. **Geometric supply and `TopG`:** reconstruct the precise construction that turns theta-lift/host data and slope/divisibility estimates into the bound consumed by the analytic argument. Check the exact numerical invariant and its transport. The full geometric production chain was not audited here.
2. **The lower compactness/extension inputs:** inspect `homExt` and `decCompact` consumed by `XdualExt`. The wrapper retains local constancy, closedness, and nonzero modulus; a successful attack must engage the actual lower statements.
3. **The fixed-field Iwasawa producer:** inspect the internal `FW.cyc` dependencies `memZ`, `ambCyc`, `stickH`, and `sgnCyc`. The repository contains a concrete unconditional Ferrero–Washington producer; a theorem name resembling literature is not evidence of an axiom.
4. **The deeper arithmetic producers for `LemmaK`:** inspect the exact finite-level-to-Selmer bound and the K-theory/torsion inputs behind `lemmaK_of_steps`. The local final steps inspected here preserve extended lengths, finiteness, and nonzero guards; the entire dependency closure has not been reconstructed.

For each target, the useful deliverable is either an admissible counterexample to an exact statement, a precise definition/transport mismatch, or a reconstruction explaining why the candidate survives. No expectation of a particular outcome should replace that test.

## Handoff to Codex

The accompanying pack contains a short handoff, detailed analyst notes, the compiled `ReuseCanaries.lean` source, exact finite diagnostics, revision/source identities, and native logs. It excludes downloaded runtimes and public repository checkouts. Fetch the pinned public sources when continuing.

The immediate practical correction is: **do not report the unrestricted zero/infinity collision as an RH flaw at `VVle` or `vvRecord`.** The guard is present and used. A new claim needs a new admissible witness or a demonstrable failure of a named producer.

---

[main]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean
[pal]: https://github.com/Grativy6/PAL-Lean-Audit/tree/5d5f88d283cd3fdab27aa2c7d91ceb0745653cd0
[apci]: https://github.com/Grativy6/APCI-Lean-Audit/tree/217112def9767cb5dbddf616491e1d9c704a37cc
[interface]: https://github.com/Grativy6/PAL-Lean-Audit/blob/5d5f88d283cd3fdab27aa2c7d91ceb0745653cd0/projects/APCI/APCILeanAudit/Interface.lean
[transport]: https://github.com/Grativy6/PAL-Lean-Audit/blob/5d5f88d283cd3fdab27aa2c7d91ceb0745653cd0/Experiments/CompactificationProfile.lean
[quantifiers]: https://github.com/Grativy6/PAL-Lean-Audit/blob/5d5f88d283cd3fdab27aa2c7d91ceb0745653cd0/Experiments/FiniteAbstractionControls.lean
[vvle]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean
[vvrecord]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/DivinNOfHypV.lean
[numthree]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/NumThree.lean
[supper]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/SUpperOf.lean
[torsstab]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/TorsionRankCounts/TorsStab.lean
[sfinal]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/SFinal.lean
[ldata]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GaloisCohomology/Statement.lean
[ldataexists]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GaloisCohomology/GaloisCohomologyProofs/LdataNonempty.lean
[ischifield]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/IsChiField.lean
[supply]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean
[topwin]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean
[membership]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean
[poledata]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean
[levelfamily]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelFamily.lean
[landauwindow]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean
[rankproducer]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/QuadraticExtensions/IsAlgClosureRat.lean
[cardunion]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/QuadraticExtensions/CardUnion.lean
[infrk]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/QuadraticExtensions/LevUAnti.lean
[dualunip]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AdditiveValuationNorms/DualUnip.lean
[torsfin]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AdditiveValuationNorms/TorsFin.lean
[unip]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AdditiveValuationNorms/CokLenLeOfRangeLe.lean

/-
SPDX-License-Identifier: Apache-2.0
Modified by Christopher Daniel Pang and Hearthline, 28 November 2026.
The original distribution notice for the adapted transform and continuation proofs follows.

GRH: a Lean 4 proof of the Generalized Riemann Hypothesis for Dirichlet L-functions (readable edition)
Copyright 2026 Anthropic, PBC

This product is licensed under the Apache License, Version 2.0 (see LICENSE).

This product is a rewriting of Levent Alpöge's Lean proof (see README.md). src/Statements.lean and the names and
types of the five theorems in src/Main.lean are taken from that proof unchanged; lakefile.toml is adapted from it.

This product depends on, but does not include, Lean 4 (https://github.com/leanprover/lean4) and Mathlib
(https://github.com/leanprover-community/mathlib4), both under the Apache License, Version 2.0, and Mathlib's
dependencies. The build tool fetches Mathlib and its dependencies from their public repositories at the revisions
pinned in lake-manifest.json: batteries, aesop, Qq, ProofWidgets4, import-graph, LeanSearchClient and plausible
under the Apache License, Version 2.0, and Cli (leanprover/lean4-cli) under the MIT License (Copyright (c) 2021
mhuisi).

Some declarations, or parts of their proofs, adapt definitions, statements and proofs from Mathlib, with changes
(copyright the Mathlib authors, Apache License, Version 2.0).
See ATTRIBUTION.md.
-/
import New.Reduction.Zeros.PrimeError
import Lib.Analytic.Landau

/-!
Christopher Daniel Pang and Hearthline, 28 November 2026.
The general transform calculation adapts the orthogonality and two Laplace evaluations in
New/Reduction/Zeros/PrimeError.lean at 38dc5337b9244e83d252781133df8c4871f7d0f4, Apache 2.0.
Here the number of principal twists is retained, including at the prime two and at divisors of q.
-/

noncomputable section
open ArithmeticFunction DirichletCharacter Complex Finset Filter MeasureTheory Nat Real Set New vonMangoldt
open scoped Topology Classical
namespace Hearthline.PrincipalCost

def principalCount (d q : ℕ) [Fact d.Prime] [NeZero q] : ℕ :=
  #{ψ : DirichletCharacter ℂ q | quadTwist ψ d = 1}

lemma series_with_principal_count (d q : ℕ) [Fact d.Prime] [NeZero q] {s : ℂ} (hs : 1 < s.re) :
    LSeries (fun n : ℕ ↦ lambdaKResidueClass d q n) s =
      (s - principalCount d q) / (q.totient * (s - 1)) + logDerivMean d q s := by
  -- Orthogonality of the characters mod `q` expresses `λ` through `ψ Λ - ψ χ_K Λ`.
  let a (ψ : DirichletCharacter ℂ q) : ℕ → ℂ :=
    (fun n : ℕ ↦ ψ n * vonMangoldt n) - fun n : ℕ ↦ quadTwist ψ d n * vonMangoldt n
  have h_orth (n : ℕ) :
      (lambdaKResidueClass d q n : ℂ) = ((φ q : ℂ)⁻¹ • ∑ ψ : DirichletCharacter ℂ q, a ψ) n := by
    have h_twist (ψ : DirichletCharacter ℂ q) : quadTwist ψ d n = ψ n * legendreSym d n :=
      mod_cast quadTwist_apply ψ d n
    simp [a, lambdaKResidueClass, chiK_eq_legendreSym, residueClass_apply, h_twist, ← sum_mul,
      field]
  -- Keep the principal-character contribution on both sides of the subtraction.
  let D (ψ : DirichletCharacter ℂ q) : ℂ :=
    logDeriv (entireL (quadTwist ψ d)) s - logDeriv (entireL ψ) s
  have h_series (ψ : DirichletCharacter ℂ q) :
      LSeriesHasSum (a ψ) s (((if ψ = 1 then 1 else 0) - (if quadTwist ψ d = 1 then 1 else 0)) /
        (s - 1) + D ψ) := by
    convert (LSeriesHasSum_mul_vonMangoldt ψ hs).sub
      (LSeriesHasSum_mul_vonMangoldt (quadTwist ψ d) hs)
    ring
  have h_total : LSeriesHasSum (∑ ψ : DirichletCharacter ℂ q, a ψ) s
      ((1 - principalCount d q) / (s - 1) + ∑ ψ, D ψ) := by
    simpa [principalCount, sum_add_distrib, ← sum_div, sum_sub_distrib, sum_boole] using
      LSeriesHasSum.sum (S := univ) fun ψ _ ↦ h_series ψ
  have hs_sub_ne : s - 1 ≠ 0 := sub_ne_zero.2 (ne_of_apply_ne re hs.ne')
  rw [LSeries_congr (fun _ ↦ h_orth _), (h_total.smul (φ q : ℂ)⁻¹).LSeries_eq, logDerivMean]
  field

lemma transform_with_principal_count (d q : ℕ) [Fact d.Prime] [NeZero q] {s : ℂ} (hs : 2 < s.re) :
    ∫ v : ℝ in Set.Ioi 0, primeRemainder d q (Real.exp v) * Complex.exp ((1 - s) * v) =
      (logDerivMean d q s / s - re (logDerivMean d q 1)) / (s - 1) -
        principalCount d q / ((q.totient : ℂ) * s * (s - 1) ^ 2) := by
  -- Transform the four terms of `primeRemainder d q (exp v)`: two sums, `v` and a constant.
  have hs_one : 1 < s.re := by linarith
  let F (r : ℕ) (v : ℝ) : ℂ := lambdaKSum d q r (rexp v) * cexp ((1 - s) * v)
  let P (k : ℕ) (v : ℝ) : ℂ := v ^ k * cexp ((1 - s) * v)
  let c : ℂ := re (logDerivMean d q 1)
  have hF_val (r : ℕ) :
      (s - principalCount d q) / (φ q * (s - 1)) + logDerivMean d q s = (s + r - 1) * ∫ v in Set.Ioi 0, F r v :=
    (series_with_principal_count d q hs_one).symm.trans
      (LSeries_lambdaKResidueClass hs r)
  have hF_int (r : ℕ) : IntegrableOn (F r) (Set.Ioi 0) := integrableOn_laplace_of_abs_le
    (by fun_prop [lambdaKSum]) (fun v _ ↦ abs_lambdaKSum_exp_le d q r v) hs
  have hs_sub_ne : s - 1 ≠ 0 := sub_ne_zero.2 (ne_of_apply_ne re hs_one.ne')
  have hs_ne : s ≠ 0 := ne_zero_of_re_pos (by linarith)
  have hP_val (k : ℕ) : ∫ v in Set.Ioi 0, P k v = k ! / (s - 1) ^ (k + 1) := by
    simpa only [neg_sub] using laplace_pow (s := s - 1) (by simpa using hs_one) k
  have hP_int (k : ℕ) : IntegrableOn (P k) (Set.Ioi 0) :=
    -- The integral of a function that is not integrable is `0`.
    .of_integral_ne_zero (by simp [hP_val, k.factorial_ne_zero, hs_sub_ne])
  have h_split (v : ℝ) : primeRemainder d q (rexp v) * cexp ((1 - s) * v) =
      F 0 v - F 1 v - (φ q : ℂ)⁻¹ * P 1 v - c * P 0 v := by
    simp [F, P, c, primeRemainder, field]
  have h_integral : ∫ v : ℝ in Set.Ioi 0, primeRemainder d q (rexp v) * cexp ((1 - s) * v) =
      (∫ v in Set.Ioi 0, F 0 v) - (∫ v in Set.Ioi 0, F 1 v) -
        (φ q : ℂ)⁻¹ * (∫ v in Set.Ioi 0, P 1 v) - c * ∫ v in Set.Ioi 0, P 0 v := by
    -- `fun_prop` works with `Integrable` for the restricted measure.
    unfold IntegrableOn at hF_int hP_int
    simp (disch := fun_prop) only [h_split, integral_sub, integral_const_mul]
  -- The terms `r = 0` and `r = 1` are the Dirichlet series divided by `s - 1` and by `s`.
  have hF_zero : ∫ v in Set.Ioi 0, F 0 v =
      ((s - principalCount d q) / (φ q * (s - 1)) + logDerivMean d q s) / (s - 1) := by simp [hF_val 0, hs_sub_ne]
  have hF_one : ∫ v in Set.Ioi 0, F 1 v = ((s - principalCount d q) / (φ q * (s - 1)) + logDerivMean d q s) / s := by
    simp [hF_val 1, hs_ne]
  simp [h_integral, hF_zero, hF_one, hP_val, field]
  ring


/-- The Legendre twist is the product with a fixed character after an injective change of level. -/
theorem twist_injective (d q : ℕ) [Fact d.Prime] [NeZero q] :
    Function.Injective (fun ψ : DirichletCharacter ℂ q ↦ quadTwist ψ d) := by
  intro x y h
  apply DirichletCharacter.changeLevel_injective (dvd_mul_right q d)
  exact mul_right_cancel (by simpa only [quadTwist] using h)

/-- There is exactly one principal twist when the prime divides the level or equals two. -/
theorem principal_count_eq (d q : ℕ) [Fact d.Prime] [NeZero q] :
    principalCount d q = if d ≠ 2 ∧ q.Coprime d then 0 else 1 := by
  split_ifs with good
  · simp [principalCount, fun ψ : DirichletCharacter ℂ q ↦ quadTwist_ne_one ψ d good.1 good.2]
  · have found : ∃ ψ : DirichletCharacter ℂ q, quadTwist ψ d = 1 := by
      by_cases hd : d = 2
      · subst d
        have trivial : (chiK 2).ringHomComp (algebraMap ℤ ℂ) = 1 := by
          ext u
          have hu : u = 1 := by decide +revert
          simp [hu]
        refine ⟨1, ?_⟩
        unfold quadTwist
        rw [trivial, map_one, map_one, one_mul]
      have hdq : d ∣ q := by
        by_contra hnd
        exact good ⟨hd, (Nat.Prime.coprime_iff_not_dvd Fact.out |>.2 hnd).symm⟩
      let ε : DirichletCharacter ℂ d := (chiK d).ringHomComp (algebraMap ℤ ℂ)
      refine ⟨(ε.changeLevel hdq)⁻¹, ?_⟩
      change (changeLevel (dvd_mul_right q d) ((ε.changeLevel hdq)⁻¹)) *
        (changeLevel (dvd_mul_left d q) ε) = 1
      rw [map_inv, ← changeLevel_trans, inv_mul_cancel]
    obtain ⟨w, hw⟩ := found
    have filter_eq : Finset.univ.filter (fun ψ : DirichletCharacter ℂ q ↦ quadTwist ψ d = 1) = {w} := by
      ext x
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
      exact ⟨fun hx ↦ twist_injective d q (hx.trans hw.symm), fun hx ↦ hx ▸ hw⟩
    rw [principalCount, filter_eq, Finset.card_singleton]

set_option maxHeartbeats 600000 in
/-- Any at-most-simple-pole continuation of this actual remainder forces the number of principal
twists to be zero. The square of s-1 measures the remaining Laurent coefficient at one. -/
theorem count_zero_of_polar (d q : ℕ) [Fact d.Prime] [NeZero q] {r : ℂ → ℂ}
    (h : IsPolar (fun v : ℝ ↦ primeRemainder d q (Real.exp v)) r) : principalCount d q = 0 := by
  obtain ⟨_, _, Φ, hm, _, hfar, hr⟩ := h
  let F (z : ℂ) := logDerivMean d q z / z - (logDerivMean d q 1).re
  let G (z : ℂ) := F z / (z - 1) - principalCount d q / ((q.totient : ℂ) * z * (z - 1) ^ 2)
  have eq_near : Φ =ᶠ[𝓝[≠] (1 : ℂ)] G :=
    eventuallyEq_of_eq_far_right (f := Φ) (g := G) (a := 0) (b := 2) (fun z _ ↦ hm z)
      (fun z _ ↦ by dsimp only [G, F]; fun_prop [logDerivMean])
      (fun z hz ↦ (hfar z hz).trans (transform_with_principal_count d q hz)) (by norm_num)
  have diff : Tendsto (fun z : ℂ ↦ z - 1) (𝓝[≠] 1) (𝓝 0) := by
    have ct : ContinuousAt (fun z : ℂ ↦ z - 1) 1 := by fun_prop
    simpa only [sub_self] using (show Tendsto (fun z : ℂ ↦ z - 1)
      (𝓝[≠] 1) (𝓝 ((1 : ℂ) - 1)) from ct.tendsto.mono_left nhdsWithin_le_nhds)
  have simple : Tendsto (fun z : ℂ ↦ (z - 1) ^ 2 * Φ z) (𝓝[≠] 1) (𝓝 0) := by
    simpa only [pow_two, mul_assoc, zero_mul] using diff.mul (hr 1 (by norm_num))
  have fc : ContinuousAt F 1 :=
    ((analyticAt_logDerivMean_of_one_le_re d q (by simp : 1 ≤ (1 : ℂ).re)).div
      analyticAt_id (by norm_num)).continuousAt.sub continuousAt_const
  have hφ : (q.totient : ℂ) ≠ 0 := by exact_mod_cast (Nat.totient_pos.2 (NeZero.pos q)).ne'
  have den : ContinuousAt (fun z : ℂ ↦ (principalCount d q : ℂ) / ((q.totient : ℂ) * z)) 1 := by
    fun_prop (disch := simp [hφ])
  have actual : Tendsto (fun z : ℂ ↦ (z - 1) ^ 2 * Φ z) (𝓝[≠] 1)
      (𝓝 (-(principalCount d q : ℂ) / q.totient)) := by
    have lim := (diff.mul (fc.tendsto.mono_left nhdsWithin_le_nhds)).sub
      (den.tendsto.mono_left nhdsWithin_le_nhds)
    apply (show Tendsto (fun z : ℂ ↦ (z - 1) * F z -
        principalCount d q / ((q.totient : ℂ) * z)) (𝓝[≠] 1)
          (𝓝 (-(principalCount d q : ℂ) / q.totient)) by
      simpa only [zero_mul, mul_one, zero_sub, neg_div] using lim).congr'
    have away : ∀ᶠ z : ℂ in 𝓝[≠] (1 : ℂ), z ≠ 0 :=
      eventually_nhdsWithin_of_eventually_nhds (eventually_ne_nhds (by norm_num : (1 : ℂ) ≠ 0))
    filter_upwards [eq_near, self_mem_nhdsWithin, away] with z he hz hz0
    change z ≠ 1 at hz
    rw [he]
    dsimp only [G]
    field_simp [sub_ne_zero.mpr hz, hz0, hφ]
  have e := tendsto_nhds_unique simple actual
  simpa [div_eq_zero_iff, hφ] using e.symm

/- The positive direction uses the original polar proof; its transform and regularity lemmas
already take d ≠ 2 and q.Coprime d on the unchanged community revision. -/
private lemma polar_of_eligible (d q : ℕ) [Fact d.Prime] [NeZero q] (hd_ne : d ≠ 2)
    (h_cop : q.Coprime d) :
    IsPolar (fun v : ℝ ↦ primeRemainder d q (Real.exp v)) fun s : ℂ ↦
      (∑ ψ : DirichletCharacter ℂ q,
        (analyticOrderNatAt (entireL ψ) s - analyticOrderNatAt (entireL (quadTwist ψ d)) s : ℂ)) /
        φ q / (s * (1 - s)) := by
  -- The continuation is `F s / (s - 1)` with `F s = G_q(s) / s - c_q`, which vanishes at `1`.
  let c : ℝ := re (logDerivMean d q 1)
  let F (s : ℂ) : ℂ := logDerivMean d q s / s - c
  have h_meas : Measurable fun v : ℝ ↦ primeRemainder d q (rexp v) := by
    fun_prop [primeRemainder, lambdaKSum]
  have h_mero : Meromorphic fun s : ℂ ↦ F s / (s - 1) := fun _ ↦ by fun_prop [logDerivMean]
  have h_transform (s : ℂ) (hs : 2 < s.re) : F s / (s - 1) =
      ∫ v : ℝ in Set.Ioi 0, primeRemainder d q (rexp v) * cexp ((1 - s) * v) :=
    (integral_primeRemainder hd_ne h_cop hs).symm
  have h_growth (v : ℝ) (hv : 0 ≤ v) : |primeRemainder d q (rexp v)| ≤ (|c| + 5) * rexp v :=
    abs_primeRemainder_exp_le d q hv
  refine ⟨h_meas, |c| + 5, fun s ↦ F s / (s - 1), h_mero, h_growth, h_transform, fun ρ hρ ↦ ?_⟩
  obtain rfl | hρ₁ := eq_or_ne ρ 1
  · have hF : AnalyticAt ℂ F 1 := ((analyticAt_logDerivMean_of_one_le_re d q one_re.ge).div
      analyticAt_id one_ne_zero).sub analyticAt_const
    have hF_one : F 1 = 0 := by simp [F, c, ofReal_re_logDerivMean_one hd_ne h_cop]
    have h_lim : Tendsto F (𝓝[≠] 1) (𝓝 0) := by
      simpa [hF_one] using hF.continuousAt.continuousWithinAt.tendsto
    simp only [sub_self, mul_zero, div_zero]
    exact h_lim.congr' (eventually_nhdsWithin_of_forall fun z hz ↦
      (mul_div_cancel₀ (F z) (sub_ne_zero.2 hz)).symm)
  · exact tendsto_logDerivMean_residue c (ne_zero_of_re_pos hρ) hρ₁

/-- For the project's prime remainder, continuation with only simple poles is possible
exactly for odd primes coprime to the character level. -/
theorem exists_polar_iff (d q : ℕ) [Fact d.Prime] [NeZero q] :
    (∃ r : ℂ → ℂ, IsPolar (fun v : ℝ ↦ primeRemainder d q (Real.exp v)) r) ↔
      d ≠ 2 ∧ q.Coprime d := by
  constructor
  · rintro ⟨r, h⟩
    have hc := count_zero_of_polar d q h
    by_contra bad
    simp [principal_count_eq, bad] at hc
  · rintro ⟨h2, hcop⟩
    exact ⟨_, polar_of_eligible d q h2 hcop⟩

example : ¬∃ r : ℂ → ℂ, IsPolar (fun v : ℝ ↦ primeRemainder 2 1 (Real.exp v)) r := by
  rw [exists_polar_iff]
  simp

local instance : Fact (Nat.Prime 5) := ⟨by decide⟩
local instance : Fact (Nat.Prime 17) := ⟨by decide⟩

example : ¬∃ r : ℂ → ℂ, IsPolar (fun v : ℝ ↦ primeRemainder 5 5 (Real.exp v)) r := by
  rw [exists_polar_iff]
  decide

example : ∃ r : ℂ → ℂ, IsPolar (fun v : ℝ ↦ primeRemainder 17 5 (Real.exp v)) r := by
  rw [exists_polar_iff]
  decide

end Hearthline.PrincipalCost

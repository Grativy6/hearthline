import New.Reduction.Zeros.DyadicBoundary
import Mathlib.Tactic

/-! A small change of phase with exactly the same doubling ratio. -/

open Real Nat Filter Topology
namespace Hearthline.Phase

noncomputable def sample (τ : ℝ) (n : ℕ) : ℝ := (2 : ℝ) ^ ((n : ℝ) + τ)

theorem same_ratio (τ : ℝ) (n : ℕ) : sample τ (n + 1) = 2 * sample τ n := by
  simp only [sample, Nat.cast_add_one]
  rw [show (n : ℝ) + 1 + τ = ((n : ℝ) + τ) + 1 by ring, Real.rpow_add (by norm_num : (0 : ℝ) < 2), Real.rpow_one]
  ring

theorem at_phase (τ : ℝ) (n : ℕ) :
    New.PrimeCutoff.DyadicBoundary.wave (sample τ n) =
      (sample τ n) ^ (-(1 / 4) : ℝ) * Real.sin (2 * π * τ) := by
  rw [New.PrimeCutoff.DyadicBoundary.wave]
  congr 1
  rw [sample, Real.logb_rpow (by norm_num) (by norm_num),
    show 2 * π * ((n : ℝ) + τ) = 2 * π * τ + (n : ℝ) * (2 * π) by ring, Real.sin_add_nat_mul_two_pi]

theorem shifted_reading_escapes {τ γ C : ℝ} (τp : 0 < τ) (hτ : τ < 1 / 2) (hγ : 1 / 4 < γ) :
    ¬ ∀ᶠ n : ℕ in atTop, New.PrimeCutoff.DyadicBoundary.wave (sample τ n) ≤ C * (sample τ n) ^ (-γ) := by
  intro bound
  let y := sample τ
  let a := Real.sin (2 * π * τ)
  have ap : 0 < a := Real.sin_pos_of_pos_of_lt_pi (by positivity) (by nlinarith [mul_lt_mul_of_pos_left hτ Real.pi_pos])
  have yp (n : ℕ) : 0 < y n := Real.rpow_pos_of_pos (by norm_num) _
  have grows : Tendsto y atTop atTop := by
    apply tendsto_atTop_mono _ (tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1 : ℝ) < 2))
    intro n
    rw [← Real.rpow_natCast (2 : ℝ) n]
    exact Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith : (n : ℝ) ≤ (n : ℝ) + τ)
  have exceed := ((tendsto_rpow_atTop (sub_pos.2 hγ)).comp grows).eventually_gt_atTop (C / a)
  obtain ⟨n, h, large⟩ := (bound.and exceed).exists
  rw [at_phase] at h
  have mul := mul_le_mul_of_nonneg_right h (Real.rpow_nonneg (yp n).le γ)
  change (y n) ^ (-(1 / 4) : ℝ) * a * (y n) ^ γ ≤ C * (y n) ^ (-γ) * (y n) ^ γ at mul
  rw [mul_right_comm ((y n) ^ (-(1 / 4) : ℝ)) a, ← Real.rpow_add (yp n), mul_assoc,← Real.rpow_add (yp n),
    neg_add_cancel, Real.rpow_zero, mul_one, show -(1 / 4 : ℝ) + γ = γ - 1 / 4 by ring] at mul
  exact ((div_lt_iff₀ ap).1 large).not_ge mul

/-- Flipping the offset makes every reading negative. Hence any upper - only
decay test on the shifted sequence holds with constant zero. -/
theorem earlier_reading {τ : ℝ} (τp : 0 < τ) (hτ : τ < 1 / 2) (n : ℕ) :
    New.PrimeCutoff.DyadicBoundary.wave (sample (-τ) n) < 0 := by
  have ap : 0 < Real.sin (2 * π * τ) := Real.sin_pos_of_pos_of_lt_pi (by positivity)
    (by nlinarith [mul_lt_mul_of_pos_left hτ Real.pi_pos])
  have yp : 0 < sample (-τ) n := Real.rpow_pos_of_pos (by norm_num) _
  rw [at_phase, mul_neg, Real.sin_neg]
  exact mul_neg_of_pos_of_neg (Real.rpow_pos_of_pos yp _) (neg_neg_of_pos ap)

theorem earlier_passes {τ : ℝ} (τp : 0 < τ) (hτ : τ < 1 / 2) (γ : ℝ) :
    ∃ C : ℝ, ∀ n : ℕ, New.PrimeCutoff.DyadicBoundary.wave (sample (-τ) n) ≤ C * (sample (-τ) n) ^ (-γ) :=
  ⟨0, fun n ↦ by simpa using (earlier_reading τp hτ n).le⟩

/-- Every positive budget permits a fixed phase shift whose cutoff multiplier
is strictly inside the budget and whose trace escapes every faster decay. -/
theorem arbitrarily_small_offset {η : ℝ} (hp : 0 < η) :
    ∃ τ : ℝ, 0 < τ ∧ τ < 1 / 2 ∧ 1 < (2 : ℝ) ^ τ ∧ (2 : ℝ) ^ τ < 1 + η ∧
      (∀ n, sample τ (n + 1) = 2 * sample τ n) ∧
      ∀ γ C : ℝ, 1 / 4 < γ → ¬ ∀ᶠ n : ℕ in atTop,
        New.PrimeCutoff.DyadicBoundary.wave (sample τ n) ≤ C * (sample τ n) ^ (-γ) := by
  let u := Real.logb 2 (1 + η)
  have up : 0 < u := Real.logb_pos (by norm_num) (by linarith)
  let τ := min (1 / 4 : ℝ) (u / 2)
  have τp : 0 < τ := lt_min (by norm_num) (by positivity)
  have τh : τ < 1 / 2 := lt_of_le_of_lt (min_le_left _ _) (by norm_num)
  have τu : τ < u := lt_of_le_of_lt (min_le_right _ _) (by linarith)
  refine ⟨τ, τp, τh, Real.one_lt_rpow (by norm_num) τp,?_, same_ratio τ, fun _ _ h ↦ shifted_reading_escapes τp τh h⟩
  calc (2 : ℝ) ^ τ < (2 : ℝ) ^ u := Real.rpow_lt_rpow_of_exponent_lt (by norm_num) τu
       _ = _ := Real.rpow_logb (by norm_num) (by norm_num) (by linarith)

/-- The same small phase magnitude gives opposite verdicts for upper - only
tests. Both sequences continue to double and both percentage displacements
are smaller than the prescribed positive budget. -/
theorem opposite_upper_tests {η : ℝ} (hp : 0 < η) :
    ∃ τ : ℝ, 0 < τ ∧ τ < 1 / 2 ∧ 1 - η < (2 : ℝ) ^ (-τ) ∧ (2 : ℝ) ^ τ < 1 + η ∧
      (∀ n, sample (-τ) (n + 1) = 2 * sample (-τ) n ∧ sample τ (n + 1) = 2 * sample τ n) ∧
      ∀ γ : ℝ, 1 / 4 < γ →
        (∃ C : ℝ, ∀ n, New.PrimeCutoff.DyadicBoundary.wave (sample (-τ) n) ≤ C * (sample (-τ) n) ^ (-γ)) ∧
        (∀ C : ℝ, ¬ ∀ᶠ n : ℕ in atTop, New.PrimeCutoff.DyadicBoundary.wave (sample τ n) ≤ C * (sample τ n) ^ (-γ)) := by
  obtain ⟨τ, τp, τh, large, budget, ratio, late⟩ := arbitrarily_small_offset hp
  have zp : 0 < (2 : ℝ) ^ τ := zero_lt_one.trans large
  have early : 1 - η < (2 : ℝ) ^ (-τ) := by
    rw [Real.rpow_neg (by norm_num : (0 : ℝ) ≤ 2), inv_eq_one_div, lt_div_iff₀ zp]
    nlinarith only [mul_lt_mul_of_pos_right budget zp, sq_nonneg ((2 : ℝ) ^ τ - 1)]
  exact ⟨τ, τp, τh, early, budget, fun n ↦ ⟨same_ratio (-τ) n, ratio n⟩,
    fun γ hg ↦ ⟨earlier_passes τp τh γ, fun C ↦ late γ C hg⟩⟩

#print axioms opposite_upper_tests
end Hearthline.Phase

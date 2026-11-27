import New.Reduction.Zeros.FifthBootstrapApplication
import Lean.Util.FoldConsts
import Lean.Elab.Command

open Lean Elab Command

/-- Follow the types and available values of named declarations in the imported environment. -/
private def used (env : Environment) (root : Name) : Std.HashSet Name := Id.run do
  let mut seen : Std.HashSet Name := {}
  let mut todo : List Name := [root]
  while !todo.isEmpty do
    let n := todo.head!
    todo := todo.tail!
    if seen.contains n then continue
    seen := seen.insert n
    if let some c := env.find? n then
      for d in c.getUsedConstantsAsSet do
        if !seen.contains d then todo := d :: todo
  return seen

run_cmd do
  let env ← getEnv
  let core := `New.TwistSelection.arbitrarily_light_fifth_power_RH
  let applied := `New.TwistSelection.riemannHypothesis_via_fifth_power_tests
  for (root, usesInteger) in [(core, false), (applied, true)] do
    let graph := used env root
    logInfo m!"{root}: {graph.size} reachable constants"
    let expected := [
      `New.PrimeCutoff.real_two_fifths, `New.TwistSelection.nonvanishing_of_selected_count,
      `New.zero_density_quadTwist, `New.TwistSelection.clear_twists_of_coarse,
      `New.sum_entireL_orders_eq_twisted_of_primeRemainder_le, `New.IsPolar.landau,
      `Complex.norm_logDeriv_le_of_forall_mem_ball_norm_le_mul,
      `TauCeti.LSeries.norm_tsum_mul_smoothCutoff_sub_residue_le_of_norm_le_mul_log,
      `TauCeti.norm_sum_sub_tsum_mul_smoothCutoff_le, `New.LSeries_lambdaKResidueClass_eq_add_logDerivMean,
      `New.PrimeCutoff.count_of_clear_families, `New.PrimeCutoff.local_fifths_of_count,
      `New.PrimeCutoff.real_of_fifths_and_counts]
    for n in expected do
      unless graph.contains n do throwError "Missing input {n} from {root}."
      logInfo m!"  {n}: true"
    for n in [`New.eventually_primeRemainder_natCast_le,
              `New.eventually_primeRemainder_le_mul_rpow, `New.grh, `riemannHypothesis,
              `New.TwistSelection.riemannHypothesis_via_fourth_power_tests] do
      let shouldAppear := n == `New.eventually_primeRemainder_natCast_le && usesInteger
      unless graph.contains n == shouldAppear do throwError "Unexpected dependency status for {n}."
      logInfo m!"  {n}: {graph.contains n}"

#print axioms New.TwistSelection.arbitrarily_light_fifth_power_RH
#print axioms New.TwistSelection.riemannHypothesis_via_fifth_power_tests

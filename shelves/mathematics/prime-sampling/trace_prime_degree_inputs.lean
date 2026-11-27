import New.Reduction.Zeros.SampledApplication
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
  let one := `New.PrimeCutoff.matched_of_nearby
  let family := `New.TwistSelection.light_prime_own_degree_RH
  let application := `New.TwistSelection.riemannHypothesis_via_prime_degrees
  for root in [one, family, application] do
    let graph := used env root
    logInfo m!"{root} has {graph.size} reachable declarations"
    for n in [`New.PrimeCutoff.real_of_nearby_count, `New.PrimeCutoff.count_of_matched,
        `New.PrimeCutoff.rectangle_of_matched, `New.PrimeCutoff.family_divisors_eq,
        `New.PrimeCutoff.analytic_fill_of_zero_residue, `New.PrimeCutoff.regularMean_analytic,
        `AnalyticOnNhd.norm_logDeriv_sub_finsum_divisor_le, `New.PrimeCutoff.count_of_fixed_strip,
        `New.PrimeCutoff.weighted_count_of_rectangle, `New.sum_entireL_orders_eq_twisted_of_primeRemainder_le,
        `New.IsPolar.landau] do
      unless graph.contains n do throwError "Expected mathematical input {n} in {root}"
      logInfo m!"  {n}: present"
    for n in [`New.zero_density_quadTwist, `New.PrimeCutoff.nearby_of_powers] do
      unless graph.contains n == (root != one) do throwError "Unexpected selection or grid dependency {n} in {root}"
      logInfo m!"  {n}: {graph.contains n}"
    for n in [`New.eventually_primeRemainder_natCast_le, `New.TwistSelection.community_power_samples] do
      unless graph.contains n == (root == application) do throwError "Unexpected arithmetic dependence for {n}"
      logInfo m!"  {n}: {graph.contains n}"
    for n in [`riemannHypothesis, `New.grh, `New.eventually_primeRemainder_le_mul_rpow,
        `New.TwistSelection.riemannHypothesis_via_fifth_power_tests, `New.TwistSelection.riemannHypothesis_via_fourth_power_tests,
        `New.PrimeCutoff.shared_zero_example, `New.PrimeCutoff.DyadicBoundary.no_faster_decay] do
      if graph.contains n then throwError "Unexpected final result or example {n}"
    logInfo "Previous final results, community real bound and comparison examples are absent."

#print axioms New.PrimeCutoff.matched_of_nearby
#print axioms New.TwistSelection.light_prime_own_degree_RH
#print axioms New.TwistSelection.riemannHypothesis_via_prime_degrees

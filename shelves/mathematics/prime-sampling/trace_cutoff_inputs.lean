import New.Reduction.Zeros.PowerGridApplication
import New.Reduction.Zeros.CutoffSign
import New.Reduction.Zeros.FifthPowerCounterexample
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
  for (root,hard) in [(`New.TwistSelection.light_prime_power_grids_imply_RH,false),
      (`New.TwistSelection.riemannHypothesis_via_fourth_power_tests,true)] do
    let graph := used env root
    logInfo m!"{root}: {graph.size} reachable constants"
    for n in [`New.PrimeCutoff.integrated_eq_ramps, `New.PrimeCutoff.remainder_le_of_endpoint_bounds,
        `New.PrimeCutoff.small_power_mesh, `New.lambdaKResidueClass_nonneg,
        `New.TwistSelection.thin_no_power_saving, `New.zero_density_quadTwist, `New.IsPolar.landau] do
      unless graph.contains n do throwError "Missing expected ingredient: {n}"
      logInfo m!"  {n}: true"
    for n in [`New.eventually_primeRemainder_le_mul_rpow, `New.grh, `riemannHypothesis,
        `New.PrimeCutoff.exact_chord_with_entropy] do
      logInfo m!"  {n}: {graph.contains n}"
    unless graph.contains `New.eventually_primeRemainder_le_mul_rpow == hard do
      throwError "Unexpected arithmetic estimate."
    if graph.contains `New.grh || graph.contains `riemannHypothesis then
      throwError "Earlier final result entered the derivation."
  let sign := used env `New.PrimeCutoff.sign_recovers_support
  for n in [`New.PrimeCutoff.unit_bend_eq,`New.PrimeCutoff.second_difference,`InformationTheory.klDiv] do
    unless sign.contains n do throwError "Sign reader did not reach {n}"
  let fifth := used env `New.PrimeCutoff.FifthModel.fifth_grid_counterexample
  unless fifth.contains `New.PrimeCutoff.log_chord_quadratic do
    throwError "Missing countermodel curvature bound."
  if fifth.contains `New.lambdaKResidueClass then throwError "Countermodel should be purely geometric."
  logInfo "Sign reader reaches second differences and KL. The fifth-power countermodel uses log curvature independently of the arithmetic prime weights."

import New.Reduction.Zeros.ThinPrimeCommunityApplication
import New.Reduction.Zeros.SquareSample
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
  for (root,needsBound,usesSquares) in [(`New.TwistSelection.riemannHypothesis_of_selected_remainders,false,false),
      (`New.TwistSelection.arbitrarily_light_RH_criterion,false,false),
      (`New.TwistSelection.arbitrarily_light_square_RH_criterion,false,true),
      (`New.TwistSelection.riemannHypothesis_via_square_samples,true,true)] do
    let graph := used env root
    logInfo m!"{root}: {graph.size} reachable constants"
    for n in [`New.zero_density_quadTwist, `New.IsPolar.landau,
        `New.sum_entireL_orders_eq_twisted_of_primeRemainder_le, `New.TwistSelection.thin_no_power_saving,
        `New.abs_primeRemainder_sub_le, `New.TwistSelection.next_square_mesh,
        `New.eventually_primeRemainder_le_mul_rpow, `New.grh, `riemannHypothesis] do
      logInfo m!"  {n}: {graph.contains n}"
    for n in [`New.zero_density_quadTwist, `New.IsPolar.landau,
        `New.sum_entireL_orders_eq_twisted_of_primeRemainder_le, `New.TwistSelection.thin_no_power_saving] do
      unless graph.contains n do throwError "Missing named mathematical input: {n}"
    unless graph.contains `New.TwistSelection.next_square_mesh == usesSquares do
      throwError "Unexpected dependency on the square mesh."
    if usesSquares && !graph.contains `New.abs_primeRemainder_sub_le then
      throwError "The square route must use the actual remainder variation estimate."
    unless graph.contains `New.eventually_primeRemainder_le_mul_rpow == needsBound do
      throwError "Unexpected dependency on the community arithmetic estimate."
    if graph.contains `New.grh || graph.contains `riemannHypothesis then
      throwError "Prior final result occurs on this path."

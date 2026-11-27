import New.Reduction.Zeros.FiveWindowMarks
import New.Reduction.Zeros.FifthCountCriterion
import New.Reduction.Zeros.BoundedCountPackets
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
  for id in [`New.grh,`riemannHypothesis,`New.eventually_primeRemainder_le_mul_rpow] do
    if env.contains id then throwError "Prior conclusion or arithmetic assumption imported: {id}"
  let obligations : List (Name × List Name) := [
    (`New.PrimeWindow.increment_eq_iff_prefix_eq,
      [`New.PrimeWindow.log_code,`New.PrimeWindow.prime_dvd_code_iff,`New.PrimeWindow.recover_power]),
    (`New.PrimeWindow.all_five_with_clear_box,
      [`New.PrimeWindow.refine_symbols,`New.zero_density_quadTwist,`legendreSym.quadratic_reciprocity_one_mod_four]),
    (`New.TwistSelection.light_fifths_with_counts,
      [`New.PrimeCutoff.chord_eq_local_mean_drop,`New.PrimeCutoff.countError_drop_eq,
       `New.PrimeCutoff.chord_le_of_count_drawdown,`New.TwistSelection.thin_no_power_saving,
       `New.zero_density_quadTwist,`New.IsPolar.landau]),
    (`New.PrimeCutoff.Packets.no_faster_decay,
      [`New.PrimeCutoff.Packets.packet_midpoint,`New.PrimeCutoff.Packets.unit_integer])]
  for (root,required) in obligations do
    let graph := used env root
    logInfo m!"{root}: {graph.size} reachable constants"
    for n in required do
      unless graph.contains n do throwError "Missing input {n} from {root}"
      logInfo m!"  {n}: true"
    for n in [`New.grh,`riemannHypothesis,`New.eventually_primeRemainder_le_mul_rpow] do
      if graph.contains n then throwError "Unexpected final input {n}"
    logInfo "  Prior final theorem and community real remainder estimate absent."

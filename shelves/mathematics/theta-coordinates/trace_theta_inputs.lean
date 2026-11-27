import Lib.Weil.Construction.ThetaPointDecoder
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
  for n in [`New.grh, `riemannHypothesis, `New.Space.finHeisenbergOp_rho_finVec] do
    if env.contains n then throwError "Unexpected dependency in the research environment: {n}"
  let required : List (Name × List Name) := [
    (`New.ThetaCoordinates.finrank_thetaFunctions,
     [`New.ThetaCoordinates.vacuumBasis, `New.ThetaCoordinates.independent_translates,
      `New.ThetaCoordinates.selector_translate, `New.Space.exists_smul_entireTheta_vacElem_eq,
      `New.card_representatives_idealLattice, `New.sum_ratPhase_star_smul]),
    (`New.ThetaCoordinates.injective_readings_iff_cover,
     [`New.ThetaCoordinates.selector_eq_iff, `New.ThetaCoordinates.existsUnique_coordinates]),
    (`New.ThetaCoordinates.interpolate_raw_data,
     [`New.ThetaCoordinates.orbit_bijective_iff, `New.ThetaCoordinates.injective_scalar_iff_visible,
      `New.ThetaCoordinates.decode_expansion, `New.ThetaCoordinates.projected_value_eq_sum,
      `New.ThetaCoordinates.finrank_thetaFunctions, `New.ThetaCoordinates.read_expansion]),
    (`New.ThetaCoordinates.near_node_weak_readings,
     [`New.ThetaCoordinates.open_dense_good_anchors, `AnalyticOnNhd.dense_setOf_ne_zero,
      `New.ThetaCoordinates.following_anchor, `New.ThetaCoordinates.basis_zero_on_orbit]),
    (`New.ThetaCoordinates.scalar_count_lower_bound,
     [`New.ThetaCoordinates.finrank_thetaFunctions, `LinearMap.finrank_le_finrank_of_injective]),
    (`New.ThetaCoordinates.decode_error_bound, [`New.ThetaCoordinates.decode, `norm_sum_le])]
  for (root, expected) in required do
    let g := used env root
    logInfo m!"{root}: {g.size} reachable declarations"
    for n in expected do
      unless g.contains n do throwError "Missing {n} from {root}."
      logInfo m!"  {n}: present"
    for n in [`New.grh, `riemannHypothesis] do
      if g.contains n then throwError "Unexpected previous conclusion {n}."

#check New.ThetaCoordinates.open_dense_interpolation
#check New.ThetaCoordinates.orbit_bijective_iff
#check New.ThetaCoordinates.scalar_count_lower_bound
#print axioms New.ThetaCoordinates.interpolate_raw_data
#print axioms New.ThetaCoordinates.near_node_weak_readings
#print axioms New.ThetaCoordinates.scalar_count_lower_bound

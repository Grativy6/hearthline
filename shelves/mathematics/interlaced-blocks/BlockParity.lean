import Lean.Elab.Tactic.Omega

namespace BlockParity

/-- Number of slots above the integer cutoff in the merged descending row. -/
def retained (n c x : Int) : Int := max 0 (min (2*n+1) (c+n-x))

/-- Each complete pair contributes equally to both rows. -/
theorem excess (n c x : Int) :
    max 0 (min (n+1) ((c+n+1-x)/2)) - max 0 (min n ((c+n-x)/2)) =
      retained n c x % 2 := by
  unfold retained
  omega

/-- Reflect a strict integer cutoff to get the complementary prefix. -/
theorem retained_reflect (n c x : Int) (hn : 0 ≤ n) :
    retained n c (2*c-x-1) = (2*n+1) - retained n c x := by
  unfold retained
  omega

theorem parity_reflect (n c x : Int) (hn : 0 ≤ n) :
    retained n c (2*c-x-1) % 2 + retained n c x % 2 = 1 := by
  rw [retained_reflect n c x hn]
  omega

/-- Zero-length short row and the equality-at-the-cut convention. -/
example : retained 0 17 17 = 0 ∧ retained 0 17 16 = 1 := by decide

/-- The unshifted reflection at the center gives two even prefixes. -/
example : retained 2 17 17 % 2 + retained 2 17 (2*17-17) % 2 = 0 := by decide

end BlockParity

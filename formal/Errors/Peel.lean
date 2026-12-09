import Series.PieriRule

/-! Removing the first row gives a triangular Pieri expansion at fixed mass. -/
namespace FixedRank.Errors

variable {d : ℕ} {δ l : Shape d}

/-- Remove the first row, padding the result with one zero. -/
def peel (δ : Shape d) : Shape d :=
  Fin.lastCases (motive := fun _ => ℕ) 0 (fun i : Fin d => δ i.succ)

@[simp] theorem peel_last (δ : Shape d) : peel δ (Fin.last d) = 0 := by
  simp [peel]

@[simp] theorem peel_castSucc (δ : Shape d) (i : Fin d) :
    peel δ i.castSucc = δ i.succ := by
  simp [peel]

theorem peel_anti (hd : Antitone δ) : Antitone (peel δ) := by
  intro i j hij
  cases j using Fin.lastCases with
  | last => rw [peel_last]; exact Nat.zero_le _
  | cast j =>
    cases i using Fin.lastCases with
    | last => exact ((Fin.castSucc_lt_last j).not_ge hij).elim
    | cast i =>
      rw [peel_castSucc, peel_castSucc]
      exact hd (Fin.succ_le_succ_iff.mpr (Fin.castSucc_le_castSucc_iff.mp hij))

theorem peel_mass (δ : Shape d) : mass (peel δ) + δ 0 = mass δ := by
  unfold mass
  rw [Fin.sum_univ_castSucc (peel δ), Fin.sum_univ_succ δ]
  simp only [peel_castSucc, peel_last, Nat.add_zero]
  exact Nat.add_comm _ _

theorem peel_interlaces (hd : Antitone δ) : Interlaces δ (peel δ) := by
  constructor
  · intro i
    cases i using Fin.lastCases with
    | last => rw [peel_last]; exact Nat.zero_le _
    | cast i =>
      rw [peel_castSucc]
      exact hd (show i.val ≤ i.val + 1 from Nat.le_succ _)
  · intro i
    exact (peel_castSucc δ i).symm.le

/-- Only δ itself can occur with first part at most δ₀. -/
theorem peel_strict (he : mass l = mass δ) (hne : l ≠ δ)
    (hi : Interlaces l (peel δ)) : δ 0 < l 0 := by
  by_contra hn
  have hle : ∀ i, l i ≤ δ i := by
    intro i
    cases i using Fin.cases with
    | zero => exact le_of_not_gt hn
    | succ i => exact (hi.2 i).trans_eq (peel_castSucc δ i)
  have heq := (Finset.sum_eq_sum_iff_of_le (s := Finset.univ) (f := l) (g := δ)
    (fun i _ => hle i)).mp he
  exact hne (funext fun i => heq i (Finset.mem_univ i))

end FixedRank.Errors

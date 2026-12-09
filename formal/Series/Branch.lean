import Series.PieriRule
import Series.Expansion

/-! When extracting a coefficient after multiplication by h_j,
only horizontal strips survive. If the added first part is large
enough, the test becomes the branching inequalities on the tail. -/
namespace FixedRank.Series
noncomputable section
open Finset
variable {d n : ℕ}

/-- The interlacing conditions with the upper bound on the first part removed. -/
def Branches (m : Shape (d+1)) (t : Shape d) : Prop :=
  ∀ i : Fin (d+1), m i.succ ≤ t i ∧ t i ≤ m i.castSucc

instance branchesDec (m : Shape (d+1)) (t : Shape d) : Decidable (Branches m t) := by
  unfold Branches
  infer_instance

theorem interlaces_iff {l m : Shape (d+1)} :
    Interlaces l m ↔ m 0 ≤ l 0 ∧ Branches m (tail l) := by
  constructor
  · exact fun h => ⟨h.1 0, fun i => ⟨h.1 i.succ,h.2 i⟩⟩
  · intro h
    refine ⟨?_,fun i => (h.2 i).2⟩
    intro i
    cases i using Fin.cases with
    | zero => exact h.1
    | succ i => exact (h.2 i).1

theorem branch_mass {m : Shape (d+1)} {t : Shape d} (h : Branches m t) :
    m 0 ≤ t 0 + (mass m - mass t) := by
  have hh : ∑ i : Fin d, t i.succ ≤ ∑ i : Fin d, m i.succ.castSucc :=
    sum_le_sum fun i _ => (h i.succ).2
  have hm : ∑ i : Fin d, m i.succ.castSucc ≤ ∑ i : Fin (d+1), m i.succ := by
    rw [Fin.sum_univ_castSucc (fun i : Fin (d+1) => m i.succ)]
    exact Nat.le_add_right _ _
  unfold mass
  rw [Fin.sum_univ_succ m,Fin.sum_univ_succ t]
  omega

theorem pieri_branch (j : ℕ) (l m : Shape (d+1)) (hl : Antitone l) (hm : Antitone m)
    (hdeg : mass l = mass m + j) (h : tail l 0 + (mass m - mass (tail l)) ≤ l 0) :
    timesH j (numerator m) (shifted l) = if Branches m (tail l) then 1 else 0 := by
  rw [timesH_numerator,horizontal_exact j l m hl hm]
  simp only [interlaces_iff]
  by_cases hb : Branches m (tail l)
  · simp [hdeg,hb,(branch_mass hb).trans h]
  · simp [hb]

/-- The first part of the tail bounds the strip length needed to
eliminate the upper cutoff, uniformly in the inner partition. -/
theorem branch_of_long_strip (j : ℕ) (l m : Shape (d+1)) (hl : Antitone l) (hm : Antitone m)
    (hdeg : mass l = mass m + j) (hj : tail l 0 ≤ j) :
    timesH j (numerator m) (shifted l) = if Branches m (tail l) then 1 else 0 := by
  apply pieri_branch j l m hl hm hdeg
  have hle : tail l 0 ≤ l 0 := hl (Fin.zero_le _)
  rw [mass_tail l] at hdeg
  omega

theorem timesH_expansion (j : ℕ) (l : Shape d) (hl : Antitone l)
    (F : Exponent d → ℤ) (hs : Symmetric F) (hn : Homogeneous n F) :
    ∃ S : Finset (Shape d), (∀ m, m ∈ S ↔ IsShape n 1 m) ∧
      timesH j (clear F) (shifted l) =
        ∑ m ∈ S, if mass l = mass m + j ∧ Interlaces l m then clear F (shifted m) else 0 := by
  obtain ⟨S,hS,hF⟩ := expansion hs hn
  refine ⟨S,hS,?_⟩
  conv_lhs => rw [show clear F = _ from funext hF]
  unfold timesH
  rw [sum_comm]
  refine sum_congr rfl fun m hm => ?_
  rw [← mul_sum]
  change clear F (shifted m) * timesH j (numerator m) (shifted l) = _
  rw [timesH_numerator, horizontal_exact j l m hl ((hS m).mp hm).1]
  split <;> simp

theorem timesH_nonneg (j : ℕ) (l : Shape d) (hl : Antitone l)
    (F : Exponent d → ℤ) (hs : Symmetric F) (hn : Homogeneous n F)
    (hp : ∀ m : Shape d, Antitone m → 0 ≤ clear F (shifted m)) :
    0 ≤ timesH j (clear F) (shifted l) := by
  obtain ⟨S,hS,he⟩ := timesH_expansion j l hl F hs hn
  rw [he]
  apply sum_nonneg
  intro m hm
  split
  · exact hp _ ((hS m).mp hm).1
  · exact le_rfl

/-- One common sum for all large first parts with the same tail and
the same difference between first part and strip size. -/
theorem first_part_stability (j k : ℕ) (l l' : Shape (d+1))
    (hl : Antitone l) (hl' : Antitone l') (ht : tail l = tail l')
    (hj : tail l 0 ≤ j) (hk : tail l' 0 ≤ k)
    (he : l 0 + k = l' 0 + j) (F : Exponent (d+1) → ℤ) (hs : Symmetric F)
    (hn : Homogeneous n F) :
    timesH j (clear F) (shifted l) = timesH k (clear F) (shifted l') := by
  obtain ⟨S,hS,hF⟩ := expansion hs hn
  rw [show clear F = _ from funext hF]
  unfold timesH
  rw [sum_comm, sum_comm (s := monomials (d+1) k)]
  refine sum_congr rfl fun m hm => ?_
  rw [← mul_sum, ← mul_sum]
  congr 1
  change timesH j (numerator m) (shifted l) = timesH k (numerator m) (shifted l')
  have hmono := ((hS m).mp hm).1
  have heq : mass l = mass m + j ↔ mass l' = mass m + k := by
    rw [mass_tail l,mass_tail l',ht]
    omega
  by_cases h : mass l = mass m + j
  · rw [branch_of_long_strip j l m hl hmono h hj,
      branch_of_long_strip k l' m hl' hmono (heq.mp h) hk, ht]
  · rw [timesH_numerator,timesH_numerator]
    simp [horizontalTerm,h,mt heq.mpr h]

end
end FixedRank.Series

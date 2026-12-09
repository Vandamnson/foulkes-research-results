import FixedRank.Padding
import FixedRank.Binary

/- The equivalence below was drafted with Claude Code and checked locally.
The alternating coefficient is unchanged on swapping the two degrees. -/
namespace FixedRank

/-- Clamp the single coordinate of a rank-one slot into `Fin (b+1)`. -/
def toFin (b : ℕ) (v : Slot 1) : Fin (b + 1) :=
  ⟨min (v 0) b, Nat.lt_succ_of_le (min_le_right _ _)⟩

/-- Read a bounded row length back as a rank-one slot. -/
def ofFin {b : ℕ} (x : Fin (b + 1)) : Slot 1 := fun _ => x.val

lemma mass_one (v : Slot 1) : mass v = v 0 := by
  simp [mass]

lemma ofFin_toFin {b : ℕ} {v : Slot 1} (h : mass v ≤ b) : ofFin (toFin b v) = v := by
  rw [mass_one] at h
  funext i
  obtain rfl : i = 0 := Subsingleton.elim _ _
  exact min_eq_left h

lemma toFin_ofFin {b : ℕ} (x : Fin (b + 1)) : toFin b (ofFin x) = x :=
  Fin.ext (min_eq_left (Nat.le_of_lt_succ x.isLt))

lemma sum_eval (s : Multiset (Slot 1)) : s.sum 0 = (s.map fun v => v 0).sum := by
  induction s using Multiset.induction_on with
  | empty => simp
  | cons v s ih => simp [ih]

lemma weight_toFin {b : ℕ} {s : Multiset (Slot 1)} (h : ∀ v ∈ s, mass v ≤ b) :
    ((s.map (toFin b)).map Fin.val).sum = s.sum 0 := by
  rw [sum_eval, Multiset.map_map]
  congr 1
  refine Multiset.map_congr rfl fun v hv => ?_
  have hv' := h v hv
  rw [mass_one] at hv'
  exact min_eq_left hv'

lemma sum_ofFin {b : ℕ} (m : Multiset (Fin (b + 1))) :
    (m.map ofFin).sum 0 = (m.map Fin.val).sum := by
  rw [sum_eval, Multiset.map_map]
  rfl

/-- Rank two bridge: padded rank-one configurations are bounded multisets of row
lengths of the prescribed binary weight. -/
def binaryPaddedEquiv {a b : ℕ} {l : Shape 1} {σ : Equiv.Perm (Fin 2)} :
    Padded a b l σ ≃
      {s : Sym (Fin (b + 1)) a // binaryWeight s + 1 = l 1 + (σ 1).val} where
  toFun s :=
    ⟨Sym.mk (s.1.map (toFin b)) (by rw [Multiset.card_map]; exact s.2.1), by
      have h := s.2.2.2 0
      show ((s.1.map (toFin b)).map Fin.val).sum + 1 = _
      rw [weight_toFin s.2.2.1]
      simpa using h⟩
  invFun t :=
    ⟨(t.1 : Multiset (Fin (b + 1))).map ofFin, by
      refine ⟨by rw [Multiset.card_map]; exact t.1.2, ?_, ?_⟩
      · intro v hv
        obtain ⟨x, -, rfl⟩ := Multiset.mem_map.mp hv
        rw [mass_one]
        exact Nat.le_of_lt_succ x.isLt
      · intro i
        obtain rfl : i = 0 := Subsingleton.elim _ _
        have h := t.2
        rw [sum_ofFin]
        simpa [binaryWeight] using h⟩
  left_inv s := by
    apply Subtype.ext
    show (s.1.map (toFin b)).map ofFin = s.1
    rw [Multiset.map_map]
    exact (Multiset.map_congr rfl fun v hv => ofFin_toFin (s.2.2.1 v hv)).trans
      (Multiset.map_id' _)
  right_inv t := by
    apply Subtype.ext
    apply Sym.coe_injective
    show ((t.1 : Multiset (Fin (b + 1))).map ofFin).map (toFin b) = t.1
    rw [Multiset.map_map]
    exact (Multiset.map_congr rfl fun x _ => toFin_ofFin x).trans (Multiset.map_id' _)



private theorem weight_card (a b n : ℕ) :
    Nat.card {s : Sym (Fin (b+1)) a // binaryWeight s + 1 = n} =
    Nat.card {s : Sym (Fin (a+1)) b // binaryWeight s + 1 = n} := by
  classical
  rw [Nat.card_eq_fintype_card, Nat.card_eq_fintype_card,
    Fintype.card_subtype, Fintype.card_subtype]
  cases n with
  | zero => simp
  | succ r => simpa [binaryCount] using binaryCount_swap a b r

theorem binary_config_swap (a b : ℕ) (l : Shape 1) (σ : Equiv.Perm (Fin 2)) :
    Nat.card (Config a b l σ) = Nat.card (Config b a l σ) := by
  rw [Nat.card_congr ((paddedEquiv a b l σ).trans binaryPaddedEquiv),
      Nat.card_congr ((paddedEquiv b a l σ).trans binaryPaddedEquiv)]
  exact weight_card a b _

theorem binary_coeff_swap (a b : ℕ) (l : Shape 1) : coeff a b l = coeff b a l := by
  unfold coeff
  refine Finset.sum_congr rfl fun σ _ => ?_
  rw [binary_config_swap a b l σ]

theorem rank_two : Asymptotic 2 :=
  ⟨0, fun a b _ _ l _ => le_of_eq (binary_coeff_swap a b l)⟩
end FixedRank


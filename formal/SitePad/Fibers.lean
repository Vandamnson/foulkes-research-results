import ColumnGrid.Transport

/-! Add exactly enough sites to each row to reach the common degree.
Filling all new sites with the first letter leaves the tail unchanged. -/
namespace FixedRank.SitePad
open Finset Radial.Words
variable {R α : Type} [Fintype R] [DecidableEq R] [Fintype α] {b : ℕ}

def load (s : α → R) (r : R) : ℕ := ∑ z, if s z = r then 1 else 0

abbrev Pads (s : α → R) (b : ℕ) := Σ r : R, Fin (b - load s r)

def extend (s : α → R) (b : ℕ) : α ⊕ Pads s b → R := Sum.elim s Sigma.fst

theorem uniform {s : α → R} (hs : ∀ r, load s r ≤ b) (r : R) :
    load (extend s b) r = b := by
  have hp : (∑ z : Pads s b, if z.1 = r then (1 : ℕ) else 0) = b - load s r := by
    rw [Fintype.sum_sigma,sum_eq_single_of_mem r (mem_univ r)]
    · simp
    · intro k _ hk
      simp [hk]
  rw [load,Fintype.sum_sum_type]
  change load s r + (∑ z : Pads s b, if z.1 = r then (1 : ℕ) else 0) = b
  rw [hp,Nat.add_sub_of_le (hs r)]

theorem load_total (s : α → R) : ∑ r, load s r = Fintype.card α := by
  unfold load
  rw [sum_comm]
  simp

theorem card_pads {s : α → R} (hs : ∀ r, load s r ≤ b) :
    Fintype.card (Pads s b) + Fintype.card α = Fintype.card R * b := by
  rw [Nat.add_comm,← Fintype.card_sum,← load_total (extend s b)]
  simp [uniform hs]

theorem counts_extend {d : ℕ} (s : α → R) (b : ℕ) (w : Word (α ⊕ Pads s b) d)
    (hw : ∀ z, w (.inr z) = 0) (r : R) :
    tail (ColumnGrid.counts (extend s b) w r) =
      tail (ColumnGrid.counts s (w ∘ Sum.inl) r) := by
  funext i
  rw [tail,ColumnGrid.counts,Fintype.sum_sum_type]
  have hz : (∑ z : Pads s b, if extend s b (.inr z) = r ∧ i.succ = w (.inr z) then 1 else 0) = 0 := by
    exact sum_eq_zero fun z _ => ite_eq_right fun h => Fin.succ_ne_zero i (h.2.trans (hw z))
  rw [hz,add_zero]
  rfl

end FixedRank.SitePad

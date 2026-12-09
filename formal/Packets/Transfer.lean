import Packets.Divide
import Pieces.Combine
import Mathlib.Order.Interval.Finset.Fin

/-! Conversion between rows and column multiplicities, followed by a
reduction of occurrence to a bounded range of outer degrees. -/

namespace FixedRank.Packets
open Finset

variable {n d a b B K : ℕ}

/-- Read the row after index `i`, padding on the right by zero. -/
def nextRow (l : Fin n → ℕ) (i : Fin n) : ℕ :=
  if h : i.val + 1 < n then l ⟨i.val + 1, h⟩ else 0

/-- The number of columns of height `i.val+1`. -/
def columns (l : Fin n → ℕ) (i : Fin n) : ℕ := l i - nextRow l i

/-- Each column contributes one box to each row up to its height. -/
def ofColumns (D : Fin n → ℕ) (i : Fin n) : ℕ := ∑ j ∈ Ici i, D j

theorem ofColumns_anti (D : Fin n → ℕ) : Antitone (ofColumns D) := by
  intro i j hij
  unfold ofColumns
  apply sum_le_sum_of_subset_of_nonneg
  · intro k hk
    exact mem_Ici.mpr (hij.trans (mem_Ici.mp hk))
  · intro k _ _
    exact Nat.zero_le _

theorem ofColumns_split (D : Fin n → ℕ) (i : Fin n) :
    ofColumns D i = D i + nextRow (ofColumns D) i := by
  have hset : Ici i = insert i (Ioi i) := by
    ext j
    simp only [mem_Ici, mem_insert, mem_Ioi]
    omega
  change (∑ j ∈ Ici i, D j) = _
  rw [hset, sum_insert (by simp)]
  apply congrArg (D i + ·)
  unfold nextRow
  split
  next hi =>
    have he : Ioi i = Ici (⟨i.val + 1, hi⟩ : Fin n) := by
      ext j
      simp only [mem_Ioi, mem_Ici]
      change i.val < j.val ↔ i.val + 1 ≤ j.val
      exact Iff.rfl
    unfold ofColumns
    rw [he]
  next hi =>
    have he : Ioi i = ∅ := by
      ext j
      simp only [mem_Ioi, notMem_empty, iff_false]
      omega
    rw [he, sum_empty]

theorem columns_ofColumns (D : Fin n → ℕ) : columns (ofColumns D) = D := by
  funext i
  unfold columns
  rw [ofColumns_split D i, Nat.add_sub_cancel]

theorem ofColumns_columns {l : Fin n → ℕ} (hl : Antitone l) :
    ofColumns (columns l) = l := by
  have aux (r : ℕ) : ∀ i : Fin n, n ≤ i.val + r → ofColumns (columns l) i = l i := by
    induction r with
    | zero => intro i hi; omega
    | succ r ih =>
      intro i hi
      rw [ofColumns_split]
      change l i - nextRow l i + nextRow (ofColumns (columns l)) i = l i
      unfold nextRow
      by_cases h : i.val + 1 < n
      · rw [dite_eq_left h, dite_eq_left h]
        let j : Fin n := ⟨i.val + 1, h⟩
        have hij : i ≤ j := by change i.val ≤ i.val + 1; omega
        have hj : n ≤ j.val + r := by change n ≤ i.val + 1 + r; omega
        rw [ih j hj, Nat.sub_add_cancel (hl hij)]
      · rw [dite_eq_right h, dite_eq_right h, Nat.sub_zero, Nat.add_zero]
  funext i
  exact aux n i (Nat.le_add_left _ _)

theorem ofColumns_mass (D : Fin n → ℕ) :
    (∑ i, ofColumns D i) = ∑ i : Fin n, (i.val + 1) * D i := by
  have he (i : Fin n) : ofColumns D i = ∑ j, if i ≤ j then D j else 0 := by
    unfold ofColumns
    rw [← sum_filter, filter_le_eq_Ici]
  simp only [he]
  rw [sum_comm]
  refine sum_congr rfl fun j _ => ?_
  rw [← sum_filter, filter_ge_eq_Iic, sum_const, Fin.card_Iic, smul_eq_mul]

theorem columns_mass {l : Fin n → ℕ} (hl : Antitone l) :
    (∑ i : Fin n, (i.val + 1) * columns l i) = ∑ i, l i := by
  rw [← ofColumns_mass, ofColumns_columns hl]

theorem sum_ofColumns {q : ℕ} (w : Fin q → Fin n → ℕ) (D : Fin n → ℕ)
    (hw : ∀ i, (∑ j, w j i) = D i) :
    (∑ j, ofColumns (w j)) = ofColumns D := by
  funext i
  rw [Finset.sum_apply]
  change (∑ j, ∑ h ∈ Ici i, w j h) = ∑ h ∈ Ici i, D h
  rw [sum_comm]
  exact sum_congr rfl fun h _ => hw h

/-- The assumption concerns only bounded outer degrees and a fixed buffer.
The large degree requires a buffer linear in its number of slots. -/
theorem transfer {l : Shape d} (m : Fin (d+1)) (hK : 0 < K)
    (hdiv : ∀ i : Fin (d+1), i.val + 1 ∣ K) (hb : K ≤ b)
    (hl : IsShape b a l) (hgap : b * B ≤ columns l m)
    (hbase : ∀ k, K ≤ k → k < (d+2)*K → ∀ μ : Shape d, IsShape k a μ →
      B ≤ columns μ m → 0 < coeff k a μ) :
    0 < coeff b a l := by
  obtain ⟨q,hq,k,w,hk,hw,hpack⟩ :=
    packets m (columns l) hK hdiv hb ((columns_mass hl.1).trans hl.2) hgap
  have hp (j : Fin q) : IsShape (k j) a (ofColumns (w j)) ∧
      (0 : ℝ) < (coeff (k j) a (ofColumns (w j)) : ℝ) := by
    obtain ⟨hlo,hhi,hm,hB⟩ := hpack j
    have hs : IsShape (k j) a (ofColumns (w j)) :=
      ⟨ofColumns_anti _, (ofColumns_mass _).trans hm⟩
    have hg : B ≤ columns (ofColumns (w j)) m := by
      rw [columns_ofColumns]
      exact (Nat.le_mul_of_pos_left B (hK.trans_le hlo)).trans hB
    exact ⟨hs, Int.cast_pos.mpr (hbase (k j) hlo hhi _ hs hg)⟩
  have hc := Pieces.combine hq k (fun j => ofColumns (w j)) (le_refl (0 : ℝ)) hp
  rw [hk, sum_ofColumns w (columns l) hw, ofColumns_columns hl.1] at hc
  exact Int.cast_pos.mp hc

/-- Variant taking the bounded-degree input directly in column notation. -/
theorem transfer_columns {l : Shape d} (m : Fin (d+1)) (hK : 0 < K)
    (hdiv : ∀ i : Fin (d+1), i.val + 1 ∣ K) (hb : K ≤ b)
    (hl : IsShape b a l) (hgap : b * B ≤ columns l m)
    (hbase : ∀ k, K ≤ k → k < (d+2)*K → ∀ D : Fin (d+1) → ℕ,
      (∑ i : Fin (d+1), (i.val + 1) * D i) = k*a →
      B ≤ D m → 0 < coeff k a (ofColumns D)) :
    0 < coeff b a l := by
  refine transfer m hK hdiv hb hl hgap ?_
  intro k hlo hhi μ hμ hg
  have h := hbase k hlo hhi (columns μ) ((columns_mass hμ.1).trans hμ.2) hg
  rwa [ofColumns_columns hμ.1] at h

end FixedRank.Packets

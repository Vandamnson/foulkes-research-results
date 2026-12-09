import Conditioned.Contract
import Conditioned.ComplexChar
import Conditioned.Recurrence
import Extraction.AverageBounds

/-! Fourier coefficients in the count variable. Boundedness and the geometric
recurrence kill the negative frequencies. On the remaining frequencies the
same recurrence constructs the complete homogeneous character. -/
namespace FixedRank.Conditioned
open Finset Extraction
noncomputable section
variable {n : ℕ}

theorem count_bounded (w : Fin n → ℂ) (hw : ∀ i, ‖w i‖ < 1) :
    ∃ M : ℝ, ∀ k : ℤ, ‖atCount w k‖ ≤ M := by
  have hs : (Set.Icc (-Real.pi) Real.pi).Nonempty := ⟨0, neg_nonpos.mpr Real.pi_pos.le, Real.pi_pos.le⟩
  obtain ⟨u,_,hu⟩ := isCompact_Icc.exists_isMaxOn hs (raw_continuous w hw).norm.continuousOn
  refine ⟨‖raw w u‖,fun k => mean_norm_le_on _ ?_⟩
  intro t ht
  have h : ‖Complex.exp (-(k:ℂ)*Complex.I*(t:ℂ))‖ = 1 := by
    rw [Complex.norm_exp]
    simp
  rw [norm_mul,h,mul_one]
  exact hu ht

theorem count_negative (w : Fin n → ℂ) (hw : ∀ i, ‖w i‖ < 1) :
    ∀ k : ℤ, k < 0 → atCount w k = 0 := by
  induction n with
  | zero =>
    intro k hk
    rw [atCount_empty, ite_eq_right (ne_of_gt hk)]
  | succ n ih =>
    obtain ⟨M,hM⟩ := count_bounded w hw
    refine bounded_backwards (hw 0) hM ?_
    intro k hk
    have htail : ∀ i, ‖Fin.tail w i‖ < 1 := fun i => hw i.succ
    have he := atCount_cons (w 0) (Fin.tail w) (hw 0) htail k
    rw [Fin.cons_self_tail, ih (Fin.tail w) htail k hk, zero_add] at he
    exact he

theorem count_zero (w : Fin n → ℂ) (hw : ∀ i, ‖w i‖ < 1) : atCount w 0 = 1 := by
  induction n with
  | zero => simp [atCount_empty]
  | succ n ih =>
    have htail : ∀ i, ‖Fin.tail w i‖ < 1 := fun i => hw i.succ
    have he := atCount_cons (w 0) (Fin.tail w) (hw 0) htail 0
    rw [Fin.cons_self_tail, count_negative w hw (0-1) (by norm_num), mul_zero, add_zero] at he
    exact he.trans (ih _ htail)

theorem count_fin (w : Fin (n+1) → ℂ) (hw : ∀ i, ‖w i‖ < 1) (a : ℕ) :
    atCount w a = cChar w a := by
  induction n generalizing a with
  | zero =>
    rw [cChar_one]
    induction a with
    | zero => simpa using count_zero w hw
    | succ a ih =>
      have htail : ∀ i, ‖Fin.tail w i‖ < 1 := fun i => hw i.succ
      have he := atCount_cons (w 0) (Fin.tail w) (hw 0) htail (↑(a+1 : ℕ))
      rw [Fin.cons_self_tail, atCount_empty, ite_eq_right (by omega),
        Nat.cast_succ, add_sub_cancel_right, zero_add (w 0 * _), ih, ← pow_succ'] at he
      simpa only [Nat.cast_succ] using he
  | succ n ih =>
    induction a with
    | zero => rw [Nat.cast_zero, count_zero w hw, cChar_zero]
    | succ a iha =>
      have htail : ∀ i, ‖Fin.tail w i‖ < 1 := fun i => hw i.succ
      have he := atCount_cons (w 0) (Fin.tail w) (hw 0) htail (↑(a+1 : ℕ))
      have hc := cChar_cons (w 0) (Fin.tail w) a
      rw [Fin.cons_self_tail] at hc
      rw [Fin.cons_self_tail, ih _ htail (a+1), Nat.cast_succ, add_sub_cancel_right, iha] at he
      rw [Nat.cast_succ, he, hc]

theorem mean_product {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι]
    (w : ι → ℂ) (hw : ∀ i, ‖w i‖ < 1) (a : ℕ) :
    mean (fun t => (∏ i, (1 - w i * wave t)⁻¹) *
      Complex.exp (-((a : ℕ) : ℂ)*Complex.I*(t:ℂ))) = cChar w a := by
  obtain ⟨n,hn⟩ := Nat.exists_eq_succ_of_ne_zero (Fintype.card_pos (α := ι)).ne'
  let e : Fin (n+1) ≃ ι := (Fintype.equivFinOfCardEq hn).symm
  have he (t : ℝ) : raw (w ∘ e) t = ∏ i, (1 - w i * wave t)⁻¹ :=
    e.prod_comp (fun i => (1 - w i * wave t)⁻¹)
  have h := count_fin (w ∘ e) (fun i => hw (e i)) a
  simp only [atCount, he, Int.cast_natCast, cChar_equiv] at h
  exact h

end
end FixedRank.Conditioned

import TripleCode.Labels
import TripleCode.Extract
import Mathlib.Algebra.MvPolynomial.Funext

/-! A coefficient of the signed evaluation separates the codes even
after a finite sum of permutations, including exchanges of the two labels. -/
namespace FixedRank.TripleCode
open Finset MvPolynomial
noncomputable section
variable {ι : Type} [Fintype ι] {L : ℕ}

def key (p q : ι → ℕ) : (ι ⊕ ι) →₀ ℕ :=
  Finsupp.equivFunOnFinite.symm (Sum.elim p (fun i => q i - 1))

def factor (q : ι → ℕ) : ℂ := ∏ i, -2 * (q i : ℂ)

theorem key_eval (p q : ι → ℕ) (a : ℂ) (v : ι ⊕ ι → ℂ) :
    eval v (monomial (key p q) (a * factor q)) =
      a * signature p q (v ∘ Sum.inl) (v ∘ Sum.inr) := by
  rw [eval_monomial,Finsupp.prod_fintype _ _ (fun _ => pow_zero _),Fintype.prod_sum_type]
  simp only [key,Finsupp.equivFunOnFinite_symm_apply_apply,Sum.elim_inl,Sum.elim_inr,
    signature,factor,prod_mul_distrib,Function.comp_apply]
  ring

def Matches (e : Code L) (p q : Cells L → ℕ) : Prop :=
  ∃ σ : Equiv.Perm (Cells L), (p = left ∘ σ ∧ q = right e ∘ σ) ∨
    (p = right e ∘ σ ∧ q = left ∘ σ)

theorem Matches.even_pos {e : Code L} {p q : Cells L → ℕ} (h : Matches e p q)
    (z : Cells L) : Even (q z) ∧ 0 < q z := by
  obtain ⟨σ,⟨_,rfl⟩|⟨_,rfl⟩⟩ := h
  · exact ⟨right_even e _,right_pos e _⟩
  · exact ⟨left_even _,left_pos _⟩

theorem recover {e f : Code L} {p q : Cells L → ℕ} (h : Matches e p q)
    (hk : key p q = key left (right f)) : e = f ∧ q = right f := by
  have hx (z : Cells L) : p z = left z :=
    congrArg (fun k : (Cells L ⊕ Cells L) →₀ ℕ => k (.inl z)) hk
  have hy (z : Cells L) : q z = right f z := by
    have he : q z - 1 = right f z - 1 :=
      congrArg (fun k : (Cells L ⊕ Cells L) →₀ ℕ => k (.inr z)) hk
    have := (h.even_pos z).2
    have := right_pos f z
    omega
  refine ⟨?_,funext hy⟩
  obtain ⟨σ,⟨rfl,rfl⟩|⟨rfl,rfl⟩⟩ := h
  · exact decode σ hx hy
  · funext ij
    exact (left_ne_right e (ij,false) (σ (ij,false)) (hx _).symm).elim

theorem separate {α : Type} (s : Finset α) (p q : Code L → α → Cells L → ℕ)
    (hs : ∀ e i, i ∈ s → Matches e (p e i) (q e i))
    (hi : ∃ i ∈ s, ∀ e, p e i = left ∧ q e i = right e)
    (c : Code L → ℂ)
    (hz : ∀ x y, ∑ e, c e * ∑ i ∈ s, signature (p e i) (q e i) x y = 0) :
    ∀ e, c e = 0 := by
  classical
  let P : MvPolynomial (Cells L ⊕ Cells L) ℂ :=
    ∑ e, ∑ i ∈ s, monomial (key (p e i) (q e i)) (c e * factor (q e i))
  have hP : P = 0 := by
    let : Infinite ℂ := Infinite.of_injective (fun n : ℕ => (n : ℂ)) Nat.cast_injective
    apply MvPolynomial.funext
    intro v
    simp only [P,map_sum,key_eval,map_zero,← mul_sum]
    exact hz _ _
  intro f
  let k := key left (right f)
  have hh := congrArg (fun Q : MvPolynomial (Cells L ⊕ Cells L) ℂ => Q.coeff k) hP
  simp only [P,coeff_sum,coeff_monomial] at hh
  rw [sum_eq_single_of_mem f (mem_univ _)] at hh
  · rw [← sum_filter] at hh
    let J := s.filter (fun i => key (p f i) (q f i) = k)
    have hJ : J.Nonempty := by
      obtain ⟨i,his,hid⟩ := hi
      exact ⟨i,mem_filter.mpr ⟨his,by rw [(hid f).1,(hid f).2]⟩⟩
    have he : ∑ i ∈ J, c f * factor (q f i) = ∑ _i ∈ J, c f * factor (right f) := by
      apply sum_congr rfl
      intro i hiJ
      obtain ⟨his,hik⟩ := mem_filter.mp hiJ
      rw [(recover (hs f i his) hik).2]
    rw [he,sum_const,nsmul_eq_mul] at hh
    have hn : (J.card : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (card_pos.mpr hJ).ne'
    have hf : factor (right f) ≠ 0 := by
      apply prod_ne_zero_iff.mpr
      intro i _
      exact mul_ne_zero (by norm_num) (Nat.cast_ne_zero.mpr (right_pos f i).ne')
    exact (mul_eq_zero.mp ((mul_eq_zero.mp hh).resolve_left hn)).resolve_right hf
  · intro e _ hne
    apply sum_eq_zero
    intro i his
    exact ite_eq_right fun hik => hne (recover (hs e i his) hik).1

end
end FixedRank.TripleCode

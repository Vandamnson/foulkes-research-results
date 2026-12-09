import TripleChart.Anchors

/-! A surviving term becomes a product of differences of coordinates.
Interchanging the first two positions interchanges the two labels. -/
namespace FixedRank.TripleChart
open Finset TripleCode
noncomputable section
variable {L : ℕ} {ι : Type}

def coord (x : ι → ℂ) (t : ℂ) : Pos ι → ℂ := Sum.elim (fun _ => t) x

theorem outer_chart {i : Pos ι} (ho : Outer i) (x y : ι → ℂ) (t : ℂ) :
    chart x y t i = ![1,coord x 0 i,coord y t i] := by
  rcases split_outer ho with rfl|⟨z,rfl⟩ <;> rfl

def differences [Fintype ι] (σ : Equiv.Perm (Pos ι)) (p q : ι → ℕ)
    (x y : ι → ℂ) (t : ℂ) : ℂ :=
  ∏ z, (coord x 0 (σ (W z)) - coord x 0 (σ C)) ^ p z *
    (coord y t (σ (W z)) - coord y t (σ C)) ^ q z

theorem pair_form (e : Code L) {σ : Equiv.Perm (Pos (Cells L))} (hp : Pair σ) :
    ∃ p q, ((p = left ∧ q = right e) ∨ (p = right e ∧ q = left)) ∧
      (σ = 1 → p = left ∧ q = right e) ∧ ∀ x y t,
        form e (chart x y t ∘ σ) = differences σ p q x y t := by
  have hc := hp.outer (i:=C) ⟨by simp [C,A],by simp [C,B]⟩
  have hw (z : Cells L) := hp.outer (i:=W z) ⟨by simp [W,A],by simp [W,B]⟩
  rcases hp with ⟨ha,hb⟩|⟨ha,hb⟩
  · refine ⟨left,right e,.inl ⟨rfl,rfl⟩,fun _ => ⟨rfl,rfl⟩,fun x y t => ?_⟩
    rw [form,Function.comp_apply,outer_chart hc]
    simp only [Matrix.cons_val_zero,one_pow,one_mul,differences]
    refine prod_congr rfl fun z _ => ?_
    simp only [piece,Function.comp_apply,ha,hb,outer_chart (hw z),outer_chart hc]
    simp [tri,chart,A,B,neg_add_eq_sub]
  · refine ⟨right e,left,.inr ⟨rfl,rfl⟩,?_,fun x y t => ?_⟩
    · rintro rfl
      simp [A,B] at ha
    rw [form,Function.comp_apply,outer_chart hc]
    simp only [Matrix.cons_val_zero,one_pow,one_mul,differences]
    refine prod_congr rfl fun z _ => ?_
    simp only [piece,Function.comp_apply,ha,hb,outer_chart (hw z),outer_chart hc]
    have hh : Even (height L) := even_two_mul _
    have hsub {n : ℕ} (hn : Even n) (a b : ℂ) : (a-b)^n = (b-a)^n := by
      rw [← neg_sub b a,hn.neg_pow]
    simp [tri,chart,A,B,hh.neg_pow,← sub_eq_add_neg]
    rw [hsub (left_even z) (coord y t (σ C)),hsub (right_even e z) (coord x 0 (σ C)),mul_comm]

end
end FixedRank.TripleChart

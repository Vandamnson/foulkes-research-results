import Concentration.Bounds

/-! Lower bound on the mass of fixed-count multisets with many marked
letters and no large letter. The polynomial cost occurs only in the
first error. The second uses one deletion. -/
namespace FixedRank.Concentration
open Finset Real SourceMode
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

def Retained {a : ℕ} (P T : Finset ι) (m : ℕ) (s : Sym ι a) : Prop :=
  m < markedCount P s.val ∧ ∀ i ∈ T, i ∉ s.val

instance {a : ℕ} (P T : Finset ι) (m : ℕ) (s : Sym ι a) : Decidable (Retained P T m s) :=
  inferInstanceAs (Decidable (_ ∧ ∀ i ∈ T, i ∉ s.val))

private theorem cover_ite {p l b : Prop} [Decidable p] [Decidable l] [Decidable b]
    {x : ℝ} (hx : 0 ≤ x) (h : p ∨ l ∨ b) :
    x ≤ (if p then x else 0) + (if l then x else 0) + (if b then x else 0) := by
  by_cases hp : p <;> by_cases hl : l <;> by_cases hb : b <;>
    simp [hp,hl,hb] at * <;> linarith

theorem coverage (P T : Finset ι) (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (a m : ℕ) :
    charSum w a ≤
      (∑ s : Sym ι a with Retained P T m s, mass w s.val) +
      (∑ s : Sym ι a with markedCount P s.val ≤ m, mass w s.val) +
      (∑ s : Sym ι a with ∃ i ∈ T, i ∈ s.val, mass w s.val) := by
  classical
  simp only [charSum, sum_filter, ← sum_add_distrib]
  refine sum_le_sum fun s _ => ?_
  have hn : 0 ≤ mass w s.val := Multiset.prod_map_nonneg (fun i _ => hw i)
  apply cover_ite hn
  by_cases h : markedCount P s.val ≤ m
  · exact Or.inr (Or.inl h)
  by_cases h' : ∃ i ∈ T, i ∈ s.val
  · exact Or.inr (Or.inr h')
  exact Or.inl ⟨Nat.lt_of_not_ge h, fun i hi hin => h' ⟨i,hi,hin⟩⟩

def lowError (z S : ℝ) (n a m : ℕ) : ℝ :=
  (2:ℝ)^m * (((n*a:ℕ):ℝ)+1) * exp (-(z*S)/4)

theorem retained_bound {n a : ℕ} (P T : Finset (Fin (n+1))) (w : Fin (n+1) → ℝ)
    (hw : ∀ i, 0 ≤ w i ∧ w i ≤ 1) (h1 : w (Fin.last n) = 1)
    (ho : Fin.last n ∉ P) (ha : 0 < a) (m : ℕ) :
    (1 - lowError (zstar w a) (∑ i ∈ P, w i) (n+1) a m -
      (∑ i ∈ T, w i)*zstar w a) * charSum w a ≤
      ∑ s : Sym (Fin (n+1)) a with Retained P T m s, mass w s.val := by
  let R := ∑ s : Sym (Fin (n+1)) a with Retained P T m s, mass w s.val
  let A := ∑ s : Sym (Fin (n+1)) a with markedCount P s.val ≤ m, mass w s.val
  let B := ∑ s : Sym (Fin (n+1)) a with ∃ i ∈ T, i ∈ s.val, mass w s.val
  have H : charSum w a ≤ R + A + B := by
    convert! coverage P T w (fun i => (hw i).1) a m using 2
    unfold B
    congr 1
    ext s
    simp
  have HA : A ≤ lowError (zstar w a) (∑ i ∈ P, w i) (n+1) a m * charSum w a :=
    low_bound P hw h1 ho ha m
  have HB : B ≤ ((∑ i ∈ T, w i)*zstar w a) * charSum w a := high_bound T hw h1 ha
  change _ ≤ R
  linarith only [H, HA, HB]

end
end FixedRank.Concentration

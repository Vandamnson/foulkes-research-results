import FixedRank.Center
import FixedRank.Cap

/-! The row multiplicities of the LR arrays in fixed-comparable, §§7–8.
The prefix tests below are the inequalities on those arrays. This file
does not assume the LR multiplication rule or the analytic estimates. -/
namespace FixedRank
open Finset
variable {n ℓ : ℕ}
abbrev Row (n : ℕ) := Fin (n+1)
abbrev Counts (n : ℕ) := Row n → Row n → ℕ

def diagRows (t : Shape n) : Counts n := fun i j => if i = j then t i else 0

structure ArrayConditions (η β t : Shape n) (j : ℕ) (N : Counts n) : Prop where
  outer : Antitone η
  inner : Antitone β
  parts : ∀ i, β i + t i = η i
  rows : ∀ i, ∑ u, N i u = t i
  evenContent : ∀ u, Even (∑ i, N i u)
  size : 2*j = ∑ i, t i
  strictCols : ∀ i i' : Row n, i'.val = i.val + 1 → ∀ u : Row n,
    β i' + (∑ v, if v ≤ u then N i' v else 0) ≤
      β i + (∑ v, if v < u then N i v else 0)
  lattice : ∀ u u' : Row n, u'.val = u.val + 1 → ∀ i : Row n,
    (∑ r, if r ≤ i then N r u' else 0) ≤ ∑ r, if r < i then N r u else 0

theorem diag_conditions {η β t : Shape n} {j : ℕ} (hη : Antitone η) (hβ : Antitone β)
    (ht : Antitone t) (he : ∀ u, Even (t u)) (hp : ∀ i, β i + t i = η i)
    (hs : 2*j = ∑ i, t i) : ArrayConditions η β t j (diagRows t) := by
  refine ⟨hη,hβ,hp,?_,?_,hs,?_,?_⟩
  · intro i
    simp [diagRows]
  · intro u
    simpa [diagRows] using he u
  · intro i i' hii u
    have hlt : i < i' := Fin.lt_def.mpr (by omega)
    have row (r : Row n) (P : Row n → Prop) [DecidablePred P] :
        (∑ v, if P v then diagRows t r v else 0) = if P r then t r else 0 := by
      rw [Finset.sum_eq_single r]
      · simp [diagRows]
      · intro v _ hv
        simp [diagRows,Ne.symm hv]
      · simp
    rw [row i' (fun v => v ≤ u),row i (fun v => v < u)]
    by_cases h : i' ≤ u
    · rw [ite_eq_left h, ite_eq_left (lt_of_lt_of_le hlt h), hp, hp]
      exact hη hlt.le
    · rw [ite_eq_right h,add_zero]
      exact (hβ hlt.le).trans (Nat.le_add_right _ _)
  · intro u u' huu i
    have hlt : u < u' := Fin.lt_def.mpr (by omega)
    have col (v : Row n) (P : Row n → Prop) [DecidablePred P] :
        (∑ r, if P r then diagRows t r v else 0) = if P v then t v else 0 := by
      rw [Finset.sum_eq_single v]
      · simp [diagRows]
      · intro r _ hr
        simp [diagRows,hr]
      · simp
    rw [col u' (fun r => r ≤ i),col u (fun r => r < i)]
    by_cases h : u' ≤ i
    · rw [ite_eq_left h, ite_eq_left (lt_of_lt_of_le hlt h)]
      exact ht hlt.le
    · rw [ite_eq_right h]
      exact Nat.zero_le _

structure TableauPoint (τ : Shape n) (ℓ : ℕ) where
  g : Shape n
  η : Shape n
  t : Shape n
  β : Shape n
  N : Counts n
  m : ℕ
  j : ℕ
  k : ℕ
  strip : ∀ i, g i ≤ stripBound τ i
  interlace : ∀ i, η i + g i = τ i
  letters : m = ∑ i, g i
  count : m + j + k = ℓ
  array : ArrayConditions η β t j N

theorem center_tableau (τ : Shape n) (h B μ : ℝ) (v g : ExponentReal n)
    (hτ : Antitone τ) (hg : ∀ i, 0 ≤ g i)
    (hb : ∀ i, g i ≤ (stripBound τ i : ℝ))
    (hlo : ∀ i, h < v i → g i = 0)
    (hhi : ∀ i, v i < h → g i = (stripBound τ i : ℝ))
    (hB : 0 ≤ B) (hη : Antitone (fun i => (τ i : ℝ) - g i))
    (hact : ∀ i, B < (τ i : ℝ) - g i → h = 2 * v i)
    (hμ : μ = ℓ - (∑ i, g i) - (∑ i, max ((τ i : ℝ) - g i - B) 0) / 2)
    (hp : 0 < μ) :
    ∃ w : TableauPoint τ ℓ, 0 < w.k ∧ priceLoss τ h v w.g w.t = 0 ∧
      μ ≤ (w.k : ℝ) ∧ (w.k : ℝ) - μ ≤ ((n+1 : ℕ) : ℝ) + 3*((n+1 : ℕ) : ℝ)^2 / 2 ∧
      ∀ i, 0 ≤ (w.β i : ℝ) - min ((τ i : ℝ) - g i) B ∧
        (w.β i : ℝ) - min ((τ i : ℝ) - g i) B ≤ 1 + 3*((n+1 : ℕ) : ℝ) := by
  obtain ⟨t,β,m,j,k,hstrip,ha,ht,he,hβ,hparts,hm,hj,hk,hpos,hzero,hclose⟩ :=
    central_integer_point τ h B μ v g hτ hg hb hlo hhi hB hη hact hμ hp
  exact ⟨⟨_,_,t,β,diagRows t,m,j,k,hstrip,
    fun i => Nat.sub_add_cancel ((hstrip i).trans (strip_le τ i)),hm,hk,
    diag_conditions ha hβ ht he hparts hj⟩,hpos,hzero,hclose⟩

end FixedRank

namespace FixedRank.TableauPoint
open Finset
variable {n ℓ : ℕ} {τ : Shape n}

theorem loss_nonneg (w : TableauPoint τ ℓ) (h : ℝ) (v : ExponentReal n)
    (hv : ∀ i, h ≤ 2 * v i) : 0 ≤ priceLoss τ h v w.g w.t := by
  apply sum_nonneg
  intro i _
  have hs := Cap.strip_term (u := v i) (h := h)
    (Nat.cast_nonneg (α := ℝ) (w.g i)) (Nat.cast_le.mpr (w.strip i))
  apply add_nonneg _ (mul_nonneg (by linarith [hv i]) (Nat.cast_nonneg _))
  linarith only [hs]

theorem exponent (w : TableauPoint τ ℓ) (P h : ℝ) (v : ExponentReal n) :
    -h * (w.k : ℝ) + (∑ i, v i * w.β i) =
    Cap.objective P h ℓ v (fun i => τ i) (fun i => stripBound τ i) - P -
      priceLoss τ h v w.g w.t := by
  have hcount : (w.m : ℝ) + w.j + w.k = ℓ := by exact_mod_cast w.count
  have hm : (w.m : ℝ) = ∑ i, (w.g i : ℝ) := by exact_mod_cast w.letters
  have hj : 2*(w.j : ℝ) = ∑ i, (w.t i : ℝ) := by exact_mod_cast w.array.size
  have hsum : (∑ i, v i * w.β i) + h * (∑ i, (w.g i : ℝ)) +
      h/2 * (∑ i, (w.t i : ℝ)) =
      (∑ i, v i * τ i) + (∑ i, (stripBound τ i : ℝ) * max (h - v i) 0) -
        priceLoss τ h v w.g w.t := by
    unfold priceLoss
    rw [mul_sum,mul_sum,← sum_add_distrib,← sum_add_distrib,← sum_add_distrib,
      ← sum_sub_distrib]
    apply sum_congr rfl
    intro i _
    have hi : (w.β i : ℝ) + w.t i + w.g i = τ i := by
      exact_mod_cast (show w.β i + w.t i + w.g i = τ i by rw [w.array.parts,w.interlace])
    rw [← hi]
    ring
  rw [← hm,← hj] at hsum
  unfold Cap.objective
  rw [← hcount]
  linarith only [hsum]

end FixedRank.TableauPoint

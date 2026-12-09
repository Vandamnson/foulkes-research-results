import Saddle.Ordinary
import Saddle.Radii

/-! Positive ordered real radii attaining every positive ordered set of row
means with the requisite total degree. The sum of all expected cell counts
is the prescribed outer degree. -/
namespace FixedRank.Saddle
open Finset
noncomputable section
variable {g n : ℕ}

def monomialParam (z : ℝ) (x : Fin (n+1) → ℝ) (k : Cell (n+1) g) : ℝ :=
  z * ∏ i, x i ^ power k i

def monomialMean (z : ℝ) (x : Fin (n+1) → ℝ) (k : Cell (n+1) g) : ℝ :=
  monomialParam z x k / (1-monomialParam z x k)

theorem exists_positive_radii (hg : 0 < g) (m : ℝ) (l : Fin (n+1) → ℝ)
    (hl : Antitone l) (hp : ∀ i, 0 < l i) (hs : (∑ i, l i) = m*(g:ℝ)) :
    ∃ (z : ℝ) (x : Fin (n+1) → ℝ), 0 < z ∧ z < 1 ∧ x 0 = 1 ∧ Antitone x ∧
      (∀ i, 0 < x i ∧ x i ≤ 1) ∧
      (∀ k : Cell (n+1) g, 0 < monomialParam z x k ∧ monomialParam z x k < 1) ∧
      (∑ k : Cell (n+1) g, monomialMean z x k) = m ∧
      ∀ i, (∑ k : Cell (n+1) g, (power k i : ℝ)*monomialMean z x k) = l i := by
  obtain ⟨t,ht,htmon,hc,_,hm,hrow⟩ := exists_ordinary hg m l hl hp hs
  let z := zOf t
  let x := xOf g t
  have h0 : 0 < (g:ℝ) := by exact_mod_cast hg
  have hmono : Antitone x := by
    intro i j hij
    apply Real.exp_le_exp.mpr
    exact div_le_div_of_nonneg_right (neg_le_neg (sub_le_sub_right (htmon hij) _)) h0.le
  have hx0 : x 0 = 1 := by simp [x,xOf]
  have he (k : Cell (n+1) g) : monomialParam z x k = Real.exp (-cost weight t k) :=
    radii_identity hg t k
  have hmean (k : Cell (n+1) g) : monomialMean z x k = occupation (cost weight t k) :=
    radii_occupation hg t k
  refine ⟨z,x,Real.exp_pos _,Real.exp_lt_one_iff.mpr (neg_neg_of_pos (ht 0)),hx0,hmono,
    (fun i => ⟨Real.exp_pos _, (hmono (radii_fin_zero_le i)).trans_eq hx0⟩),?_,?_,?_⟩
  · intro k
    rw [he]
    exact ⟨Real.exp_pos _,Real.exp_lt_one_iff.mpr (neg_neg_of_pos (hc k))⟩
  · simpa only [hmean] using hm
  · intro i
    simpa only [hmean] using hrow i

end
end FixedRank.Saddle

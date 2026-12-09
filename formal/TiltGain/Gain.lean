import Extraction.Density
import Mathlib.Analysis.SpecialFunctions.Exp
import Growth.Alphabet
import TiltGain.Marks
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

/-! Power sums of basis weights over the bounded letter alphabet are
complete homogeneous character sums of the powered weights, and raising the
degree by one multiplies them by at most `1 + (d+1)/(g+1)` when the weights
lie in `[0,1]`. -/

namespace FixedRank.TiltGain
open Finset Concentration Growth Extraction Conditioned

/-- The multiplicative mass of a multiset over `Fin n` is the product of the
weights raised to their multiplicities. -/
theorem mass_eq_prod_pow_count {n : ℕ} (w : Fin n → ℝ) (m : Multiset (Fin n)) :
    Concentration.mass w m = ∏ i, w i ^ Multiset.count i m := by
  unfold Concentration.mass
  rw [Finset.prod_multiset_map_count]
  refine Finset.prod_subset (Finset.subset_univ _) ?_
  intro i _ hi
  rw [Multiset.count_eq_zero.mpr (fun h => hi (Multiset.mem_toFinset.mpr h)), pow_zero]

theorem basis_power (d g j : ℕ) (x : Fin (d+2) → ℝ) :
    (∑ v : Concentration.Letters d g, Extraction.basisWeight x v ^ j) =
      Concentration.charSum (fun i => x i ^ j) g := by
  have hc : ∀ (v : Concentration.Letters d g) (i : Fin (d+2)),
      Multiset.count i
          (((Conditioned.cellEquiv d g).trans (Growth.cellSymEquiv (d+2) g)) v).val
        = ((Conditioned.cellEquiv d g v).val i).val :=
    fun v i => Growth.count_cellMultiset (Conditioned.cellEquiv d g v) i
  have key : ∀ v : Concentration.Letters d g, Extraction.basisWeight x v ^ j =
      Concentration.mass (fun i => x i ^ j)
        (((Conditioned.cellEquiv d g).trans (Growth.cellSymEquiv (d+2) g)) v).val := by
    intro v
    rw [TiltGain.mass_eq_prod_pow_count]
    unfold Extraction.basisWeight Extraction.mon
    rw [← Finset.prod_pow]
    refine Finset.prod_congr rfl (fun i _ => ?_)
    rw [hc v i]
    show (x i ^ ((Conditioned.cellEquiv d g v).val i).val) ^ j
      = (x i ^ j) ^ ((Conditioned.cellEquiv d g v).val i).val
    rw [← pow_mul, ← pow_mul, Nat.mul_comm]
  calc (∑ v : Concentration.Letters d g, Extraction.basisWeight x v ^ j)
      = ∑ v : Concentration.Letters d g, Concentration.mass (fun i => x i ^ j)
          (((Conditioned.cellEquiv d g).trans (Growth.cellSymEquiv (d+2) g)) v).val :=
        Finset.sum_congr rfl (fun v _ => key v)
    _ = ∑ s : Sym (Fin (d+2)) g, Concentration.mass (fun i => x i ^ j) s.val :=
        Equiv.sum_comp ((Conditioned.cellEquiv d g).trans (Growth.cellSymEquiv (d+2) g))
          (fun s => Concentration.mass (fun i => x i ^ j) s.val)
    _ = Concentration.charSum (fun i => x i ^ j) g := rfl

/-- Degree step for character sums of weights in `[0,1]`. -/
theorem charSum_step_le {n : ℕ} {w : Fin n → ℝ} (h0 : ∀ i, 0 ≤ w i) (h1 : ∀ i, w i ≤ 1)
    (g : ℕ) :
    ((g:ℝ)+1) * Concentration.charSum w (g+1) ≤
      ((n:ℝ) + g) * Concentration.charSum w g := by
  have hC : 0 ≤ Concentration.charSum w g := TiltGain.char_nonneg h0 g
  have hterm : ∀ v, TiltGain.marked w (g+1) v ≤
      Concentration.charSum w g + TiltGain.marked w g v := by
    intro v
    rw [TiltGain.marked_succ]
    have hin : 0 ≤ Concentration.charSum w g + TiltGain.marked w g v :=
      add_nonneg hC (TiltGain.marked_nonneg h0 g v)
    calc w v * (Concentration.charSum w g + TiltGain.marked w g v)
        ≤ 1 * (Concentration.charSum w g + TiltGain.marked w g v) :=
          mul_le_mul_of_nonneg_right (h1 v) hin
      _ = Concentration.charSum w g + TiltGain.marked w g v := one_mul _
  calc ((g:ℝ)+1) * Concentration.charSum w (g+1)
      = ∑ v, TiltGain.marked w (g+1) v := by
        rw [TiltGain.marked_sum, Nat.cast_add, Nat.cast_one]
    _ ≤ ∑ v, (Concentration.charSum w g + TiltGain.marked w g v) :=
        Finset.sum_le_sum fun v _ => hterm v
    _ = (n:ℝ) * Concentration.charSum w g + (g:ℝ) * Concentration.charSum w g := by
        rw [Finset.sum_add_distrib, TiltGain.marked_sum, Finset.sum_const, Finset.card_univ,
          Fintype.card_fin, nsmul_eq_mul]
    _ = ((n:ℝ) + g) * Concentration.charSum w g := (add_mul _ _ _).symm

theorem power_step {d : ℕ} {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (g j : ℕ) :
    (∑ v : Concentration.Letters d (g+1), Extraction.basisWeight x v ^ j) ≤
      (1 + ((d:ℝ)+1)/((g:ℝ)+1)) *
        (∑ v : Concentration.Letters d g, Extraction.basisWeight x v ^ j) := by
  rw [TiltGain.basis_power, TiltGain.basis_power]
  set w : Fin (d+2) → ℝ := fun i => x i ^ j
  have h0 : ∀ i, 0 ≤ w i := fun i => pow_nonneg (hx i).1 j
  have h1 : ∀ i, w i ≤ 1 := fun i => pow_le_one₀ (hx i).1 (hx i).2
  have key := TiltGain.charSum_step_le h0 h1 g
  have hg : (0:ℝ) < (g:ℝ) + 1 := by positivity
  have hq : ((d:ℝ)+1) = ((d:ℝ)+1)/((g:ℝ)+1) * ((g:ℝ)+1) :=
    (div_eq_iff hg.ne').mp rfl
  have key2 : ((g:ℝ)+1) * Concentration.charSum w (g+1)
      ≤ ((g:ℝ)+1) * ((1 + ((d:ℝ)+1)/((g:ℝ)+1)) * Concentration.charSum w g) := by
    refine key.trans_eq ?_
    push_cast
    linear_combination Concentration.charSum w g * hq
  exact le_of_mul_le_mul_left key2 hg

end FixedRank.TiltGain



/-! Compare the two complete homogeneous characters at the same
nonnegative radii. The one-letter partition function controls how much
is gained with every increase of the larger degree. -/
namespace FixedRank.TiltGain
open Extraction Concentration Finset
noncomputable section
variable {d a b g : ℕ} {x : Fin (d+2) → ℝ}

def weightSum (a : ℕ) (x : Fin (d+2) → ℝ) : ℝ :=
  ∑ v : Letters d a, basisWeight x v

theorem weight_nonneg (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (g : ℕ) (v : Letters d g) :
    0 ≤ basisWeight x v := mon_nonneg x _ (fun i => (hx i).1)

theorem H_nonneg (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (a g : ℕ) : 0 ≤ H a g x :=
  char_nonneg (weight_nonneg hx g) a

theorem inner (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (ha : a ≤ g) :
    H a (g+1) x ≤ Real.exp ((d:ℝ)+1) * H a g x := by
  have hc : 1 ≤ 1 + ((d:ℝ)+1)/((g:ℝ)+1) := le_add_of_nonneg_right (by positivity)
  apply (compare_power (weight_nonneg hx (g+1)) (weight_nonneg hx g) hc
    (fun j _ => power_step hx g j) a).trans
  apply mul_le_mul_of_nonneg_right _ (H_nonneg hx a g)
  let z := ((d:ℝ)+1)/((g:ℝ)+1)
  have hz : 1+z ≤ Real.exp z := by rw [add_comm]; exact Real.add_one_le_exp _
  apply (pow_le_pow_left₀ (zero_le_one.trans hc) hz a).trans
  rw [← Real.exp_nat_mul, Real.exp_le_exp]
  unfold z
  rw [← mul_div_assoc, div_le_iff₀ (by positivity), mul_comm (a:ℝ)]
  exact mul_le_mul_of_nonneg_left ((Nat.cast_le.mpr ha).trans (le_add_of_nonneg_right zero_le_one))
    (by positivity)

theorem outer (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (a g : ℕ) :
    weightSum a x * H g a x ≤ ((g:ℝ)+1) * H (g+1) a x :=
  char_lower (weight_nonneg hx a) g

theorem gain (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (hab : a ≤ b) {K : ℝ} (hK : 0 ≤ K)
    (hw : K * Real.exp ((d:ℝ)+1) * b ≤ weightSum a x) :
    K^(b-a) * H a b x ≤ H b a x := by
  induction b, hab using Nat.le_induction with
  | base => rw [Nat.sub_self, pow_zero, one_mul]
  | succ b hab ih =>
    have hK' := mul_nonneg hK (Real.exp_pos ((d:ℝ)+1)).le
    have hi := ih ((mul_le_mul_of_nonneg_left
      (Nat.cast_le.mpr (Nat.le_succ b)) hK').trans hw)
    have hw' : ((b:ℝ)+1) * (K * Real.exp ((d:ℝ)+1)) ≤ weightSum a x := by
      rw [mul_comm]
      simpa only [Nat.cast_succ] using hw
    have hs := inner hx hab
    rw [Nat.succ_sub hab, pow_succ]
    apply le_of_mul_le_mul_left _ (by positivity : (0:ℝ) < b+1)
    calc
      _ ≤ ((b:ℝ)+1) * (K^(b-a)*K * (Real.exp ((d:ℝ)+1) * H a b x)) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hs (by positivity)) (by positivity)
      _ = (((b:ℝ)+1) * (K * Real.exp ((d:ℝ)+1))) * (K^(b-a) * H a b x) := by ring
      _ ≤ weightSum a x * H b a x :=
        mul_le_mul hw' hi (mul_nonneg (pow_nonneg hK _) (H_nonneg hx _ _))
          ((mul_nonneg (by positivity) hK').trans hw')
      _ ≤ _ := outer hx a b

end
end FixedRank.TiltGain

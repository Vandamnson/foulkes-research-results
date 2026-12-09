import Blocks.Classes
import Walls.Estimate
import Separated.Weyl
import Proxy.Factor
import Weighted.Angular
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

/-! The signed correction for all permutations preserving the radii.
Its two sources of angular decay act independently in each radius class. -/
namespace FixedRank.Blocks
open Finset Conditioned Extraction Coupling Walls
noncomputable section
variable {n : ℕ}

def internal (x φ : Fin n → ℝ) : ℂ :=
  ∏ b ∈ univ.image x, weylFactor (fun _ => b) (φ ∘ index x b)

def angular (x φ : Fin n → ℝ) : ℝ :=
  ∏ b ∈ univ.image x, angularProduct (φ ∘ index x b)

def gapProduct (x : Fin n → ℝ) (l : Fin n → ℕ) : ℝ :=
  ∏ b ∈ univ.image x, gaps (wallIndex l ∘ index x b)

theorem shift_factor (x : Fin n → ℝ) (l : Fin n → ℕ) (φ : Fin n → ℝ) :
    (∑ π ∈ subgroup x, ((Equiv.Perm.sign π : ℤ) : ℂ) * shiftMode (shift l π) φ) *
        phase φ (wallIndex l) =
      ∏ b ∈ univ.image x, Walls.alternant (wallIndex l ∘ index x b)
        (fun j => wave (φ (index x b j))) := by
  have h := (masked_sum x (fun i j => wave (φ j) ^ wallIndex l i)).symm.trans
    (masked_det x (fun i j => wave (φ j) ^ wallIndex l i))
  rw [sum_mul]
  refine Eq.trans ?_ h
  refine sum_congr rfl fun π _ => ?_
  rw [mul_assoc,shiftMode_mul_phase]
  rfl

theorem correction_bound (x : Fin n → ℝ) (l : Fin n → ℕ) (hl : Antitone l)
    (φ : Fin n → ℝ) :
    ‖correction (subgroup x) l φ‖ ≤ ((subgroup x).card : ℝ)⁻¹ *
      (gapProduct x l * angular x φ) := by
  rw [correction, norm_mul, norm_inv, Complex.norm_natCast]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  have h := congrArg (fun z : ℂ => ‖z‖) (shift_factor x l φ)
  rw [norm_mul,phase_norm,mul_one,norm_prod] at h
  rw [h,gapProduct,angular,← prod_mul_distrib]
  refine prod_le_prod₀ (fun _ _ => norm_nonneg _) fun b _ => ?_
  refine (alternant_le _ _ ((wallIndex_strictMono l hl).comp (index_strict x b))
    (fun _ => wave_norm _)).trans ?_
  exact mul_le_mul_of_nonneg_left (chords_angular (φ ∘ index x b))
    (prod_nonneg fun _ _ => prod_nonneg fun _ _ => Nat.cast_nonneg _)

theorem internal_bound (x : Fin n → ℝ) (hx : ∀ i, 0 < x i) (φ : Fin n → ℝ) :
    ‖internal x φ‖ ≤ angular x φ := by
  rw [internal,norm_prod,angular]
  refine prod_le_prod₀ (fun _ _ => norm_nonneg _) fun b hb => ?_
  obtain ⟨i,_,rfl⟩ := mem_image.mp hb
  rw [weyl_chords _ _ (hx i)]
  exact chords_angular _

theorem double_bound (x : Fin n → ℝ) (hx : ∀ i, 0 < x i)
    (l : Fin n → ℕ) (hl : Antitone l) (φ : Fin n → ℝ) :
    ‖internal x φ * correction (subgroup x) l φ‖ ≤
      ((subgroup x).card : ℝ)⁻¹ * gapProduct x l * angular x φ ^ 2 := by
  have hi := internal_bound x hx φ
  rw [norm_mul]
  refine (mul_le_mul hi (correction_bound x l hl φ) (norm_nonneg _)
    ((norm_nonneg _).trans hi)).trans (le_of_eq ?_)
  ring

end
end FixedRank.Blocks

/-! The internal Weyl denominator as a signed phase sum. Each fibre of
an antitone radius vector is an interval, so its common index offset
cancels from the phase ratios. -/
namespace FixedRank.Blocks
open Finset Conditioned Extraction Coupling
noncomputable section
variable {n : ℕ}

private theorem ratio_det (φ : Fin n → ℝ) (b : ℝ) (hb : 0 < b) :
    (Matrix.of fun i j : Fin n => wave (φ j) ^ j.val / wave (φ j) ^ i.val).det =
      weylFactor (fun _ => b) φ := by
  let z (i : Fin n) := wave (φ i)
  have hz (i : Fin n) : z i ≠ 0 := Complex.exp_ne_zero _
  rw [Matrix.det_apply']
  refine Eq.trans ?_ ((weyl_denominator z hz).trans ?_)
  · refine sum_congr rfl fun σ _ => ?_
    simp only [Matrix.of_apply, prod_div_distrib, mul_div_assoc, z]
  · unfold weylFactor
    refine prod_congr rfl fun j _ => prod_congr rfl fun i _ => ?_
    change 1 - z j / z i = 1 - (b : ℂ) * z j / ((b : ℂ) * z i)
    rw [mul_div_mul_left _ _ (Complex.ofReal_ne_zero.mpr hb.ne')]

theorem internal_sum (x φ : Fin n → ℝ) (hx : ∀ i, 0 < x i) (ho : Antitone x) :
    internal x φ = ∑ σ ∈ subgroup x, ((Equiv.Perm.sign σ : ℤ) : ℂ) *
      (phase φ (fun i => i.val) / phase φ (fun i => (σ i).val)) := by
  let F (i j : Fin n) := wave (φ j) ^ j.val / wave (φ j) ^ i.val
  have h : (masked x F).det = internal x φ := by
    rw [masked_det, internal]
    refine prod_congr rfl fun b hb => ?_
    have hb' : 0 < b := by
      obtain ⟨j, _, rfl⟩ := mem_image.mp hb
      exact hx j
    obtain ⟨c, hc⟩ := index_offset ho b
    rw [← ratio_det (φ ∘ index x b) b hb']
    apply congrArg Matrix.det
    apply Matrix.ext
    intro i j
    let z := wave (φ (index x b j))
    have hz : z ≠ 0 := Complex.exp_ne_zero _
    change z ^ (index x b j).val / z ^ (index x b i).val = z ^ j.val / z ^ i.val
    rw [hc j, hc i, pow_add, pow_add, mul_div_mul_left _ _ (pow_ne_zero c hz)]
  rw [← h, masked_sum]
  refine sum_congr rfl fun σ _ => ?_
  simp only [F, prod_div_distrib, phase, wave]

end
end FixedRank.Blocks

/-! Split the Weyl product along the radius classes. Only factors
between distinct classes are normalized by their values at zero. -/
namespace FixedRank.Blocks
open Finset Coupling Extraction
noncomputable section
variable {n : ℕ}

def cross (x φ : Fin n → ℝ) : ℂ :=
  ∏ j, ∏ i ∈ univ.filter (fun i => i < j ∧ x i ≠ x j),
    (1 - torusPoint x φ j / torusPoint x φ i)

def crossBase (x : Fin n → ℝ) : ℝ :=
  ∏ j, ∏ i ∈ univ.filter (fun i => i < j ∧ x i ≠ x j), (1 - x j / x i)

def crossRoots (x : Fin n → ℝ) : Finset (Σ _ : Fin n, Fin n) :=
  univ.sigma fun j => univ.filter (fun i => i < j ∧ x i ≠ x j)

def crossPerturb (x φ : Fin n → ℝ) : ℂ :=
  ∏ p ∈ crossRoots x, Separated.multiplier x φ p

theorem mem_crossRoots {x : Fin n → ℝ} {i j : Fin n} :
    (⟨j,i⟩ : Σ _ : Fin n, Fin n) ∈ crossRoots x ↔ i < j ∧ x i ≠ x j := by
  simp only [crossRoots, mem_sigma, mem_filter, mem_univ, true_and]

theorem card_crossRoots_le (x : Fin n → ℝ) :
    (crossRoots x).card ≤ Weighted.pairs n := by
  rw [← Separated.card_roots]
  apply card_le_card
  rintro ⟨j,i⟩ hp
  exact mem_sigma.mpr ⟨mem_univ _,mem_filter.mpr ⟨mem_univ _,(mem_crossRoots.mp hp).1⟩⟩

theorem internal_eq (x φ : Fin n → ℝ) :
    internal x φ = ∏ j, ∏ i ∈ univ.filter (fun i => i < j ∧ x i = x j),
      (1 - torusPoint x φ j / torusPoint x φ i) := by
  refine Eq.trans ?_ (prod_pairs x (fun i j => 1 - torusPoint x φ j / torusPoint x φ i))
  simp only [internal, weylFactor, torusPoint, Function.comp_apply, index_value]

theorem weylFactor_eq (x φ : Fin n → ℝ) :
    weylFactor x φ = internal x φ * cross x φ := by
  rw [weylFactor, internal_eq, cross, ← prod_mul_distrib]
  refine prod_congr rfl fun j _ => ?_
  simpa only [filter_filter] using
    (prod_filter_mul_prod_filter_not (univ.filter (· < j)) (fun i => x i = x j)
      (fun i => 1 - torusPoint x φ j / torusPoint x φ i)).symm

theorem crossBase_pos {x : Fin n → ℝ} (hx : ∀ i, 0 < x i) (ho : Antitone x) :
    0 < crossBase x := by
  refine prod_pos fun j _ => prod_pos fun i hi => ?_
  obtain ⟨hij,hne⟩ := (mem_filter.mp hi).2
  exact sub_pos.mpr ((div_lt_one (hx i)).mpr (lt_of_le_of_ne (ho hij.le) hne.symm))

theorem crossBase_ne_zero (x : Fin n → ℝ) : crossBase x ≠ 0 := by
  refine prod_ne_zero_iff.mpr fun j _ => prod_ne_zero_iff.mpr fun i hi => ?_
  have hne : x i ≠ x j := (mem_filter.mp hi).2.2
  by_cases hz : x i = 0
  · simp [hz]
  exact sub_ne_zero.mpr fun he => hne ((div_eq_one_iff_eq hz).mp he.symm).symm

theorem cross_eq (x φ : Fin n → ℝ) :
    cross x φ = (crossBase x : ℂ) * crossPerturb x φ := by
  have hm : (crossBase x : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (crossBase_ne_zero x)
  rw [crossPerturb, crossRoots, prod_sigma]
  simp only [Separated.multiplier, prod_div_distrib, ← Complex.ofReal_prod]
  change cross x φ = (crossBase x : ℂ) * (cross x φ / (crossBase x : ℂ))
  rw [mul_div_cancel₀ _ hm]

theorem weylFactor_split (x φ : Fin n → ℝ) :
    weylFactor x φ = internal x φ * ((crossBase x : ℂ) * crossPerturb x φ) := by
  rw [weylFactor_eq, cross_eq]

end
end FixedRank.Blocks

/-! The internal Weyl factors and the correction for permutations
preserving the radii give a finite sum of Fourier modes. -/
namespace FixedRank.Blocks
open Finset Extraction Coupling Conditioned
noncomputable section
variable {n : ℕ}

def wall (x : Fin n → ℝ) (l : Fin n → ℕ) (φ : Fin n → ℝ) : ℂ :=
  internal x φ * (phase φ l)⁻¹ * correction (subgroup x) l φ

theorem internal_shift_sum (x : Fin n → ℝ) (hx : ∀ i, 0 < x i) (ho : Antitone x)
    (l : Fin n → ℕ) (φ : Fin n → ℝ) :
    internal x φ * (phase φ l)⁻¹ = ∑ σ ∈ subgroup x,
      ((Equiv.Perm.sign σ : ℤ) : ℂ) * shiftMode (shiftedIndex l σ) φ := by
  rw [internal_sum x φ hx ho, sum_mul]
  refine sum_congr rfl fun σ _ => ?_
  rw [shiftMode_factor, mul_assoc]

theorem wall_expansion (x : Fin n → ℝ) (hx : ∀ i, 0 < x i) (ho : Antitone x)
    (l : Fin n → ℕ) (φ : Fin n → ℝ) :
    wall x l φ = ((subgroup x).card : ℂ)⁻¹ *
      ∑ π ∈ subgroup x, ∑ σ ∈ subgroup x,
        (((Equiv.Perm.sign π : ℤ) : ℂ) * ((Equiv.Perm.sign σ : ℤ) : ℂ)) *
          shiftMode (Proxy.atom l π σ) φ := by
  rw [wall, internal_shift_sum x hx ho l φ, correction, mul_left_comm]
  apply congrArg (((subgroup x).card : ℂ)⁻¹ * ·)
  rw [mul_sum]
  refine sum_congr rfl fun π _ => ?_
  rw [sum_mul]
  refine sum_congr rfl fun σ _ => ?_
  rw [← Proxy.atom_shift]
  ring

theorem wall_continuous (x : Fin n → ℝ) (hx : ∀ i, 0 < x i) (ho : Antitone x)
    (l : Fin n → ℕ) : Continuous (wall x l) := by
  rw [funext (wall_expansion x hx ho l)]
  apply continuous_const.mul
  refine continuous_finsetSum _ fun π _ => ?_
  refine continuous_finsetSum _ fun σ _ => ?_
  exact continuous_const.mul (shiftMode_continuous (Proxy.atom l π σ))

end
end FixedRank.Blocks

/-! Count only the pairs within a common radius class. Each contributes
one shifted row gap and one angular difference to the wall estimate. -/
namespace FixedRank.Blocks
open Finset Walls
noncomputable section
variable {n : ℕ}

def insideRoots (x : Fin n → ℝ) : Finset (Σ _ : Fin n, Fin n) :=
  univ.sigma fun j => univ.filter (fun i => i < j ∧ x i = x j)

theorem mem_insideRoots {x : Fin n → ℝ} {i j : Fin n} :
    (⟨j,i⟩ : Σ _ : Fin n, Fin n) ∈ insideRoots x ↔ i < j ∧ x i = x j := by
  simp only [insideRoots, mem_sigma, mem_filter, mem_univ, true_and]

def count (x : Fin n → ℝ) : ℕ := (insideRoots x).card

theorem count_le (x : Fin n → ℝ) : count x ≤ Weighted.pairs n := by
  rw [count, insideRoots, card_sigma, Weighted.pairs]
  refine sum_le_sum fun j _ => ?_
  have hs : univ.filter (fun i => i < j ∧ x i = x j) ⊆ univ.filter (· < j) :=
    fun _ hi => mem_filter.mpr ⟨mem_univ _, (mem_filter.mp hi).2.1⟩
  simpa only [filter_gt_eq_Iio, Fin.card_Iio] using card_le_card hs

theorem angular_eq (x φ : Fin n → ℝ) :
    angular x φ = ∏ p ∈ insideRoots x, |φ p.1 - φ p.2| := by
  rw [insideRoots, prod_sigma]
  exact prod_pairs x (fun i j => |φ j - φ i|)

theorem gapProduct_eq (x : Fin n → ℝ) (l : Fin n → ℕ) :
    gapProduct x l = ∏ p ∈ insideRoots x, ((wallIndex l p.1 - wallIndex l p.2 : ℕ) : ℝ) := by
  rw [insideRoots, prod_sigma]
  exact prod_pairs x (fun i j => ((wallIndex l j - wallIndex l i : ℕ) : ℝ))

theorem gapProduct_ge_one (x : Fin n → ℝ) (l : Fin n → ℕ) (hl : Antitone l) :
    1 ≤ gapProduct x l := by
  rw [gapProduct_eq]
  apply one_le_prod₀
  rintro ⟨j,i⟩ hp
  have hi : 1 ≤ wallIndex l j - wallIndex l i :=
    Nat.sub_pos_of_lt (wallIndex_strictMono l hl (mem_insideRoots.mp hp).1)
  exact_mod_cast hi

theorem angular_nonneg (x φ : Fin n → ℝ) : 0 ≤ angular x φ := by
  rw [angular_eq]
  exact prod_nonneg fun _ _ => abs_nonneg _

theorem angular_bound (x φ : Fin n → ℝ) {δ : ℝ} (hφ : ∀ i, |φ i| ≤ δ) :
    angular x φ ≤ (2 * δ) ^ count x := by
  rw [angular_eq, count, ← prod_const]
  refine prod_le_prod₀ (fun _ _ => abs_nonneg _) fun p _ => ?_
  rw [two_mul]
  exact (abs_sub _ _).trans (add_le_add (hφ p.1) (hφ p.2))

theorem angular_radius {d : ℕ} (x : Fin (d+2) → ℝ) (θ : Fin (d+1) → ℝ) :
    angular x (Fin.cons 0 θ) ≤ (2 * Decay.radius θ) ^ count x := by
  apply angular_bound
  intro i
  refine Fin.cases ?_ (fun k => ?_) i
  · simpa only [Fin.cons_zero, abs_zero] using Decay.radius_nonneg θ
  · simpa only [Fin.cons_succ] using Decay.radius_le θ k

end
end FixedRank.Blocks

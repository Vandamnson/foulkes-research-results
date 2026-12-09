import Blocks.Classes
import Contrast.Modes
import Proxy.Frequency
import Extraction.GaussianModel

/-! A frequency is balanced if its sum vanishes on every radius
class. The two Weyl permutations preserve these sums independently. -/
namespace FixedRank.Blocks
open Finset
noncomputable section
variable {n : ℕ}

def centered (l : Fin n → ℕ) (m : Fin n → ℝ) (π σ : Equiv.Perm (Fin n)) (i : Fin n) : ℝ :=
  m i - (Proxy.atom l π σ i : ℝ)

theorem sum_index {M : Type*} [AddCommMonoid M] (x : Fin n → ℝ) (b : ℝ) (f : Fin n → M) :
    (∑ i, f (index x b i)) = ∑ i ∈ univ.filter (fun i => x i = b), f i := by
  refine sum_bij (fun i _ => index x b i) (fun i _ => mem_filter.mpr
    ⟨mem_univ _, index_value x b i⟩) (fun _ _ _ _ h => (index_strict x b).injective h) ?_
    (fun _ _ => rfl)
  intro i hi
  obtain ⟨j,hj⟩ := index_surj x b i (mem_filter.mp hi).2
  exact ⟨j,mem_univ _,hj⟩

theorem sum_classes {M : Type*} [AddCommMonoid M] (x : Fin n → ℝ) (f : Fin n → M) :
    (∑ b ∈ univ.image x, ∑ i, f (index x b i)) = ∑ i, f i := by
  simp_rw [sum_index]
  exact sum_fiberwise_of_maps_to (fun i hi => mem_image_of_mem x hi) f

theorem balanced_of_classes {x k : Fin n → ℝ}
    (h : ∀ b ∈ univ.image x, (∑ i, k (index x b i)) = 0) : Contrast.Balanced x k := by
  intro f hf
  rw [← sum_classes x (fun i => k i * f i)]
  refine sum_eq_zero fun b hb => ?_
  obtain ⟨j,_,hj⟩ := mem_image.mp hb
  calc
    _ = ∑ i, k (index x b i) * f j := by
      refine sum_congr rfl fun i _ => ?_
      rw [hf _ j ((index_value x b i).trans hj.symm)]
    _ = 0 := by rw [← sum_mul, h b hb, zero_mul]

theorem balanced_of_fibers {x k : Fin n → ℝ}
    (h : ∀ b ∈ univ.image x, (∑ i ∈ univ.filter (fun i => x i = b), k i) = 0) :
    Contrast.Balanced x k :=
  balanced_of_classes fun b hb => (sum_index x b k).trans (h b hb)

private theorem test_permute {x f : Fin n → ℝ} {π : Equiv.Perm (Fin n)}
    (hπ : π ∈ subgroup x) (hf : ∀ i j, x i = x j → f i = f j) (g : Fin n → ℝ) :
    (∑ i, g (π i) * f i) = ∑ i, g i * f i := by
  apply Fintype.sum_equiv π
  intro i
  rw [hf (π i) i (mem_subgroup.mp hπ i)]

theorem balanced_centered {x m : Fin n → ℝ} {l : Fin n → ℕ} {π σ : Equiv.Perm (Fin n)}
    (hπ : π ∈ subgroup x) (hσ : σ ∈ subgroup x)
    (h : Contrast.Balanced x (fun i => m i - (l i : ℝ))) :
    Contrast.Balanced x (centered l m π σ) := by
  intro f hf
  have ha : (∑ i, (Proxy.atom l π σ i : ℝ) * f i) = ∑ i, (l i : ℝ) * f i := by
    simp only [Proxy.atom, Int.cast_add, Int.cast_sub, Int.cast_natCast, add_mul, sub_mul,
      sum_add_distrib, sum_sub_distrib]
    rw [test_permute hπ hf (fun i => (l i : ℝ)), test_permute hπ hf (fun i => (i.val : ℝ)),
      test_permute hσ hf (fun i => (i.val : ℝ)), sub_add_cancel]
  have he := h f hf
  simp only [centered, sub_mul, sum_sub_distrib] at he ⊢
  rw [ha]
  exact he

end
end FixedRank.Blocks

/-! Factor the signed Gaussian sum over permutations preserving each
radius. The offset of a class cancels in every difference of positions. -/
namespace FixedRank.Blocks
open Finset Extraction
noncomputable section
variable {n : ℕ}

def entry (l m t : Fin n → ℝ) (i j : Fin n) : ℝ :=
  Real.exp (-((l j - (j.val:ℝ) + (i.val:ℝ) - m j)^2) / (2 * t j))

def penalty (l t : Fin n → ℝ) (i j : Fin n) : ℝ :=
  1 - Real.exp (-(gaussianGap l i j / t i))

def mainTerm (x l m t : Fin n → ℝ) : ℝ :=
  (∏ i, entry l m t i i) *
    ∏ j, ∏ i ∈ univ.filter (fun i => i < j ∧ x i = x j), penalty l t i j

theorem prod_entry (l : Fin n → ℝ) (μ τ : ℝ) (σ : Equiv.Perm (Fin n)) :
    ∏ i, entry l (fun _ => μ) (fun _ => τ) (σ i) i = gaussShift l μ τ σ := by
  unfold entry gaussShift
  rw [← Real.exp_sum, ← sum_div, sum_neg_distrib]

theorem single_det (l : Fin n → ℝ) (μ τ : ℝ) :
    (Matrix.of (entry l (fun _ => μ) (fun _ => τ))).det =
      (∏ i, entry l (fun _ => μ) (fun _ => τ) i i) *
        ∏ j, ∏ i ∈ univ.filter (· < j), penalty l (fun _ => τ) i j := by
  rw [Matrix.det_apply']
  simp only [Matrix.of_apply, prod_entry]
  rw [gaussian_model, ← prod_entry l μ τ 1]
  simp only [gaussianProduct, penalty, filter_gt_eq_Iio, Equiv.Perm.one_apply]

theorem class_det {x l m t : Fin n → ℝ} (hx : Antitone x)
    (hm : ∀ i j, x i = x j → m i = m j) (ht : ∀ i j, x i = x j → t i = t j)
    (b : ℝ) (hb : b ∈ univ.image x) :
    (Matrix.of fun i j : Fin (size x b) => entry l m t (index x b i) (index x b j)).det =
      (∏ i, entry l m t (index x b i) (index x b i)) *
        ∏ j, ∏ i ∈ univ.filter (· < j), penalty l t (index x b i) (index x b j) := by
  obtain ⟨p,_,hp⟩ := mem_image.mp hb
  obtain ⟨c,hc⟩ := index_offset hx b
  have he (i : Fin (size x b)) : x (index x b i) = x p := (index_value x b i).trans hp.symm
  have hf (i j : Fin (size x b)) :
      entry l m t (index x b i) (index x b j) =
        entry (l ∘ index x b) (fun _ => m p) (fun _ => t p) i j := by
    unfold entry
    rw [hm _ p (he j), ht _ p (he j), hc i, hc j]
    simp only [Function.comp_apply, Nat.cast_add]
    congr 1
    ring
  have hg (i j : Fin (size x b)) :
      penalty l t (index x b i) (index x b j) =
        penalty (l ∘ index x b) (fun _ => t p) i j := by
    unfold penalty gaussianGap
    rw [ht _ p (he i), hc i, hc j]
    simp only [Function.comp_apply, Nat.cast_add, add_sub_add_left_eq_sub]
  simp_rw [hf,hg]
  exact single_det _ _ _

theorem gaussian_det {x l m t : Fin n → ℝ} (hx : Antitone x)
    (hm : ∀ i j, x i = x j → m i = m j) (ht : ∀ i j, x i = x j → t i = t j) :
    (∑ σ ∈ subgroup x, ((Equiv.Perm.sign σ : ℤ) : ℝ) * ∏ i, entry l m t (σ i) i) =
      mainTerm x l m t := by
  rw [← masked_sum x (entry l m t), masked_det, mainTerm,
    ← prod_classes x (fun i => entry l m t i i), ← prod_pairs x (penalty l t),
    ← prod_mul_distrib]
  exact prod_congr rfl fun b hb => class_det hx hm ht b hb

end
end FixedRank.Blocks

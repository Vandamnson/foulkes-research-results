import Mathlib.Order.WellFoundedSet
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.BigOperators.Pi
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Group.Pi.Basic
import Mathlib.Data.Int.Basic

/-!
# Integer contraction in a fixed lattice fiber

The rounding argument in Section 9 of `fixed-comparable.tex`.
The constants depend only on the additive equations, uniformly in
the fiber, the two endpoints and the positive contraction denominator.
-/

namespace FixedRank

variable {ι G : Type*} [Fintype ι] [AddCommGroup G]

/-- Dickson's lemma gives finitely many nonzero kernel vectors below
all the nonzero vectors of a nonnegative integral kernel. -/
theorem finite_kernel_minima (A : (ι → ℕ) →+ G) :
    ∃ S : Finset (ι → ℕ), (∀ g ∈ S, A g = 0 ∧ g ≠ 0) ∧
      ∀ x : ι → ℕ, A x = 0 → x ≠ 0 → ∃ g ∈ S, g ≤ x := by
  classical
  let K : Set (ι → ℕ) := {x | A x = 0 ∧ x ≠ 0}
  let B : Set (ι → ℕ) := {x | Minimal (· ∈ K) x}
  have ha : IsAntichain (· ≤ ·) B := by
    intro x hx y hy hne hxy
    exact hne (le_antisymm hxy (hy.2 hx.1 hxy))
  have hf := WellQuasiOrderedLE.finite_of_isAntichain ha
  refine ⟨hf.toFinset, ?_, ?_⟩
  · intro g hg
    exact (hf.mem_toFinset.mp hg).1
  · intro x hx hne
    obtain ⟨g, hle, hg⟩ := (Set.isPWO_of_wellQuasiOrderedLE K).exists_le_minimal
      (show x ∈ K from ⟨hx, hne⟩)
    exact ⟨g, hf.mem_toFinset.mpr hg, hle⟩

/-- The same finite set generates the whole monoid of nonnegative
solutions. No finite generation hypothesis is imposed on the equations. -/
theorem finite_kernel_generators (A : (ι → ℕ) →+ G) :
    ∃ S : Finset (ι → ℕ), (∀ g ∈ S, A g = 0) ∧
      ∀ x : ι → ℕ, A x = 0 →
        ∃ k : (ι → ℕ) → ℕ, x = ∑ g ∈ S, k g • g := by
  classical
  obtain ⟨S, hS, hmin⟩ := finite_kernel_minima A
  refine ⟨S, fun g hg => (hS g hg).1, ?_⟩
  intro x
  induction x using WellFoundedLT.induction with
  | ind x ih =>
    intro hx
    by_cases h0 : x = 0
    · exact ⟨fun _ => 0, by simp [h0]⟩
    obtain ⟨g, hg, hle⟩ := hmin x hx h0
    have heq : x - g + g = x := by
      funext i
      exact Nat.sub_add_cancel (hle i)
    have hlt : x - g < x := by
      refine lt_of_le_of_ne (fun i => Nat.sub_le (x i) (g i)) ?_
      intro he
      rw [he] at heq
      apply (hS g hg).2
      funext i
      have hi := congrFun heq i
      simp only [Pi.add_apply, Pi.zero_apply] at hi ⊢
      omega
    have hz : A (x - g) = 0 := by
      have ha := congrArg A heq
      simpa only [map_add, (hS g hg).1, add_zero, hx] using ha
    obtain ⟨k, hk⟩ := ih _ hlt hz
    refine ⟨fun h => k h + if h = g then 1 else 0, ?_⟩
    simp only [add_nsmul, Finset.sum_add_distrib, ← hk, ite_smul, one_nsmul,
      zero_nsmul, Finset.sum_ite_eq', hg, ite_true]
    exact heq.symm

/-- Round a nonnegative kernel vector toward zero, coordinatewise,
with an error bound independent of the vector and denominator. -/
theorem contract_nonnegative_kernel (A : (ι → ℕ) →+ G) :
    ∃ C : ι → ℕ, ∀ (x : ι → ℕ), A x = 0 → ∀ q : ℕ, 0 < q →
      ∃ y : ι → ℕ, A y = 0 ∧
        ∀ i, q * y i ≤ x i ∧ x i ≤ q * (y i + C i) := by
  obtain ⟨S, hS, hgen⟩ := finite_kernel_generators A
  refine ⟨∑ g ∈ S, g, ?_⟩
  intro x hx q hq
  obtain ⟨k, hk⟩ := hgen x hx
  refine ⟨∑ g ∈ S, (k g / q) • g, ?_, ?_⟩
  · rw [map_sum]
    apply Finset.sum_eq_zero
    intro g hg
    rw [map_nsmul, hS g hg, nsmul_zero]
  · intro i
    rw [hk]
    simp only [Finset.sum_apply, Pi.smul_apply, Nat.nsmul_eq_mul,
      ← Finset.sum_add_distrib, Finset.mul_sum]
    constructor
    · apply Finset.sum_le_sum
      intro g _
      rw [← Nat.mul_assoc]
      exact Nat.mul_le_mul_right _ (Nat.mul_div_le _ _)
    · apply Finset.sum_le_sum
      intro g _
      have h : k g ≤ q * (k g / q + 1) := by
        rw [Nat.mul_add, Nat.mul_one]
        have := Nat.div_add_mod (k g) q
        have := Nat.mod_lt (k g) hq
        omega
      simpa only [Nat.add_mul, Nat.one_mul, Nat.mul_assoc] using
        Nat.mul_le_mul_right (g i) h

/-- Encode a closed orthant by a choice of sign in every coordinate. -/
def orthantMap (σ : ι → Bool) : (ι → ℕ) →+ (ι → ℤ) where
  toFun x i := if σ i then (x i : ℤ) else -(x i : ℤ)
  map_zero' := by funext i; simp
  map_add' x y := by
    funext i
    simp only [Pi.add_apply, Nat.cast_add]
    split <;> omega

/-- A uniform coordinate error in all orthants. The result uses
denominator-cleared bounds so every part of the statement is integral. -/
theorem integer_fiber_contraction (A : (ι → ℤ) →+ G) :
    ∃ C : ℕ, ∀ w₀ w : ι → ℤ, A w = A w₀ → ∀ q : ℕ, 0 < q →
      ∃ w' : ι → ℤ, A w' = A w₀ ∧ ∀ i,
        min (w₀ i) (w i) ≤ w' i ∧ w' i ≤ max (w₀ i) (w i) ∧
        -((q : ℤ) * C) ≤ (w i - w₀ i) - (q : ℤ) * (w' i - w₀ i) ∧
        (w i - w₀ i) - (q : ℤ) * (w' i - w₀ i) ≤ (q : ℤ) * C := by
  classical
  have hgen := fun σ : ι → Bool => contract_nonnegative_kernel (A.comp (orthantMap σ))
  let K : (ι → Bool) → ι → ℕ := fun σ => (hgen σ).choose
  obtain ⟨C, hC⟩ := (Set.finite_range (fun p : (ι → Bool) × ι => K p.1 p.2)).bddAbove
  refine ⟨C, ?_⟩
  intro w₀ w hw q hq
  let σ : ι → Bool := fun i => decide (w₀ i ≤ w i)
  let x : ι → ℕ := fun i => (w i - w₀ i).natAbs
  have hx : orthantMap σ x = w - w₀ := by
    funext i
    change (if decide (w₀ i ≤ w i) then ((w i - w₀ i).natAbs : ℤ) else
      -((w i - w₀ i).natAbs : ℤ)) = w i - w₀ i
    simp only [decide_eq_true_eq]
    split <;> omega
  have hx0 : (A.comp (orthantMap σ)) x = 0 := by
    rw [AddMonoidHom.comp_apply, hx, map_sub, hw, sub_self]
  obtain ⟨y, hy, hbound⟩ := (hgen σ).choose_spec x hx0 q hq
  refine ⟨w₀ + orthantMap σ y, ?_, ?_⟩
  · change A (orthantMap σ y) = 0 at hy
    rw [map_add, hy, add_zero]
  · intro i
    have hi : q * y i ≤ x i ∧ x i ≤ q * (y i + K σ i) := hbound i
    have hK : K σ i ≤ C := hC ⟨(σ, i), rfl⟩
    have hu : x i ≤ q * y i + q * C := by
      rw [← Nat.mul_add]
      exact hi.2.trans (Nat.mul_le_mul_left q (Nat.add_le_add_left hK _))
    have hle : y i ≤ x i := (Nat.le_mul_of_pos_left _ hq).trans hi.1
    have hz : (w i - w₀ i) = orthantMap σ x i := (congrFun hx i).symm
    have hσ (v : ι → ℕ) : orthantMap σ v i =
        (if σ i then (v i : ℤ) else -(v i : ℤ)) := rfl
    simp only [Pi.add_apply, add_sub_cancel_left, hσ] at hz ⊢
    cases hh : σ i <;> simp only [hh, Bool.false_eq_true, ite_false, ite_true, Int.mul_neg, ← Int.natCast_mul] at hz ⊢ <;> omega

/-- The preimages of any one rounded point lie in a box. This gives
the polynomial multiplicity bound in Section 9, for any choice of the
rounding map. Here the denominator-cleared error radius is `q * C`. -/
theorem contraction_preimage_bound (S : Finset (ι → ℤ)) (w₀ w' : ι → ℤ) (q C : ℕ)
    (h : ∀ w ∈ S, ∀ i,
      -((q : ℤ) * C) ≤ (w i - w₀ i) - (q : ℤ) * (w' i - w₀ i) ∧
      (w i - w₀ i) - (q : ℤ) * (w' i - w₀ i) ≤ (q : ℤ) * C) :
    S.card ≤ (2 * (q * C) + 1) ^ Fintype.card ι := by
  classical
  let r := q * C
  let center := fun i => w₀ i + (q : ℤ) * (w' i - w₀ i)
  have box (w : ↥S) (i : ι) :
      0 ≤ w.val i - center i + (r : ℤ) ∧ w.val i - center i + (r : ℤ) ≤ 2 * (r : ℤ) := by
    have hi := h w.val w.property i
    simp only [center, r, Int.natCast_mul]
    omega
  let encode (w : ↥S) (i : ι) : Fin (2 * r + 1) :=
    ⟨(w.val i - center i + (r : ℤ)).toNat, by
      have := box w i
      omega⟩
  have hinj : Function.Injective encode := by
    intro u v huv
    apply Subtype.ext
    funext i
    have he : (u.val i - center i + (r : ℤ)).toNat =
        (v.val i - center i + (r : ℤ)).toNat := congrArg Fin.val (congrFun huv i)
    have hu := box u i
    have hv := box v i
    omega
  simpa only [Fintype.card_coe, Fintype.card_fun, Fintype.card_fin, r] using
    Fintype.card_le_of_injective encode hinj

end FixedRank

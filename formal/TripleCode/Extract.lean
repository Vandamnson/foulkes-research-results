import TripleCode.Odd
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Extract one coefficient from a polynomial function. Independent
sign changes in the labels turn the evaluation into a product of the
differences whose first coefficients were computed in the odd test. -/
namespace FixedRank.TripleCode
open Polynomial Finset
open scoped Classical
noncomputable section
variable {ι : Type} [Fintype ι] {m : ℕ} {f g : ℂ → ℂ} {c d : ℂ}

def Detects (m : ℕ) (f : ℂ → ℂ) (c : ℂ) : Prop :=
  ∃ P : Polynomial ℂ, (∀ t, P.eval t = f t) ∧ P.coeff m = c

theorem Detects.unique (h : Detects m f c) (k : Detects m f d) : c = d := by
  obtain ⟨P,hP,hc⟩ := h
  obtain ⟨Q,hQ,hd⟩ := k
  have : Infinite ℂ := Infinite.of_injective (fun n : ℕ => (n:ℂ)) Nat.cast_injective
  have he := Polynomial.funext (fun t => (hP t).trans (hQ t).symm)
  rw [← hc,← hd,he]

theorem Detects.mul_left (h : Detects m f c) (a : ℂ) :
    Detects m (fun t => a * f t) (a*c) := by
  obtain ⟨P,hP,hc⟩ := h
  refine ⟨C a * P,fun t => ?_,?_⟩
  · rw [eval_mul,eval_C,hP]
  · rw [coeff_C_mul,hc]

theorem detects_sum {α : Type} (s : Finset α) (F : α → ℂ → ℂ) (C : α → ℂ)
    (h : ∀ i ∈ s, Detects m (F i) (C i)) :
    Detects m (fun t => ∑ i ∈ s, F i t) (∑ i ∈ s, C i) := by
  unfold Detects at h
  choose! P hP hC using h
  refine ⟨∑ i ∈ s, P i,fun t => ?_,?_⟩
  · rw [eval_finsetSum]
    exact sum_congr rfl (fun i hi => hP i hi t)
  · rw [finsetSum_coeff]
    exact sum_congr rfl hC

theorem detects_const (hm : 0 < m) (a : ℂ) : Detects m (fun _ => a) 0 :=
  ⟨C a,fun _ => eval_C,coeff_C_of_ne_zero hm.ne'⟩

def sgn (v : Bool) : ℂ := if v then 1 else -1

def oddSum (F : (ι → ℂ) → ℂ → ℂ) (y : ι → ℂ) (t : ℂ) : ℂ :=
  ∑ s : ι → Bool, (∏ z, sgn (s z)) * F (fun z => sgn (s z)*y z) t

def signature (p q : ι → ℕ) (x y : ι → ℂ) : ℂ :=
  ∏ z, x z^p z * (-2*(q z:ℂ) * y z^(q z-1))

theorem detects_signature (p q : ι → ℕ) (x y : ι → ℂ)
    (he : ∀ z, Even (q z)) (hp : ∀ z, 0 < q z) :
    Detects (Fintype.card ι) (oddSum (fun Y t => ∏ z, x z ^ p z * (Y z-t)^q z) y)
      (signature p q x y) := by
  refine ⟨C (∏ z, x z ^ p z) * ∏ z, odd (y z) (q z),fun t => ?_,?_⟩
  · let G := fun (z : ι) (b : Bool) =>
      sgn b * (x z ^ p z * (sgn b * y z - t)^q z)
    rw [eval_mul,eval_C,eval_prod,← prod_mul_distrib]
    calc
      _ = ∏ z, ∑ b, G z b := by
        refine prod_congr rfl fun z _ => ?_
        rw [odd_eval,Fintype.sum_bool]
        simp [G,sgn]
        ring
      _ = _ := by
        rw [Fintype.prod_sum (κ:=fun _ => Bool) G,oddSum]
        exact sum_congr rfl fun s _ => prod_mul_distrib
  · rw [coeff_C_mul,odd_product y q he hp,signature]
    exact prod_mul_distrib.symm

end
end FixedRank.TripleCode

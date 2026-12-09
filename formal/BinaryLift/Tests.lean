import BinaryLift.Basic

namespace FixedRank.BinaryLift
open Finset Radial.Words DegreePad AnchorClasses
noncomputable section
variable {n a : ℕ}

theorem squareProduct {ι : Type*} (u : Position n ≃ Fin a)
    (s : Finset ι) (N : ι → ℕ) (M : ι → Position n → ℕ)
    (F : ι → (Position n → ℂ) → ℂ)
    (h : ∀ i ∈ s, Lift u (N i • colShape 1 2) (M i) (F i)) :
    Lift u ((∑ i ∈ s, N i) • colShape 1 2) (fun r => ∑ i ∈ s, M i r)
      (fun x => ∏ i ∈ s, F i x) := by
  have hm : (fun r => ∑ i ∈ s, M i r) = ∑ i ∈ s, M i := by
    funext r
    rw [Finset.sum_apply]
  rw [hm,sum_smul]
  exact product s _ M F h

theorem selector (u : Position n ≃ Fin a) :
    Lift u (maskSize n • colShape 1 2) maskDeg delta := by
  let k := fun i j : Position n => if color i = color j then (0:ℕ) else 1
  let f := fun i j : Position n => fun x : Position n → ℂ =>
    if color i = color j then 1 else x i - x j
  refine squareProduct u univ (fun i => ∑ j, k i j) (fun i r => ∑ j, mask i j r)
    (fun i x => ∏ j, f i j x) ?_
  intro i _
  refine squareProduct u univ (k i) (mask i) (f i) ?_
  intro j _
  by_cases h : color i = color j
  · have he : mask i j = 0 := by funext r; simp [mask,h]
    rw [he]
    simpa only [k,f,ite_eq_left h,zero_smul] using unit u
  · have he : mask i j = hit i + hit j := by funext r; simp [mask,h]
    rw [he]
    simpa only [k,f,ite_eq_right h,one_smul] using difference u i j

def numerator (i : Fin n) (x : Position n → ℂ) : ℂ :=
  let y := x ∘ rep n
  (y i.val - y (i.val+2)) * (y (i.val+1) - y (i.val+3))

def denominator (i : Fin n) (x : Position n → ℂ) : ℂ :=
  let y := x ∘ rep n
  (y i.val - y (i.val+3)) * (y (i.val+1) - y (i.val+2))

theorem window_eq (i : Fin n) : window i =
    hit (rep n i.val) + hit (rep n (i.val+1)) +
    hit (rep n (i.val+2)) + hit (rep n (i.val+3)) := by
  funext r
  simp only [window,Fin.sum_univ_four,Pi.add_apply]
  rfl

theorem num_lift (u : Position n ≃ Fin a) (i : Fin n) :
    Lift u (2 • colShape 1 2) (window i) (numerator i) := by
  have he : window i = (hit (rep n i.val) + hit (rep n (i.val+2))) +
      (hit (rep n (i.val+1)) + hit (rep n (i.val+3))) := by rw [window_eq]; ac_rfl
  rw [he,two_smul]
  exact (difference u _ _).mul (difference u _ _)

theorem den_lift (u : Position n ≃ Fin a) (i : Fin n) :
    Lift u (2 • colShape 1 2) (window i) (denominator i) := by
  have he : window i = (hit (rep n i.val) + hit (rep n (i.val+3))) +
      (hit (rep n (i.val+1)) + hit (rep n (i.val+2))) := by rw [window_eq]; ac_rfl
  rw [he,two_smul]
  exact (difference u _ _).mul (difference u _ _)

theorem probe_lift (u : Position n ≃ Fin a) (e : Tests n) :
    Lift u (probeSize n • colShape 1 2) probeDeg (fun x => probe x (fun i => e i)) := by
  let m := fun i : Fin n => n-1-i.val
  refine squareProduct u univ (fun i => 2*m i) (fun i r => m i * window i r)
    (fun i x => numerator i x ^ (e i).val * denominator i x ^ (m i - (e i).val)) ?_
  intro i _
  have he : (e i).val ≤ m i := Nat.le_of_lt_succ (e i).isLt
  have h := ((num_lift u i).pow (e i).val).mul ((den_lift u i).pow (m i - (e i).val))
  rw [← add_smul,← add_smul,Nat.add_sub_of_le he,← mul_smul,Nat.mul_comm (m i) 2] at h
  exact h

end
end FixedRank.BinaryLift

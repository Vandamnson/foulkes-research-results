import FixedRank.DropLast

/-! Keep two unrestricted binary exponents and a variable number of
auxiliary exponents. The zero-coordinate reduction works even when the
auxiliary vector has length zero. -/
namespace FixedRank.Hooks
noncomputable section
variable {k : ℕ}

def wt (a b : ℕ) (x y : ℤ) (p : Fin k → ℤ) : ℤ :=
  weightCount a b (Fin.cons x (Fin.cons y p) : Exponent (k+1))

theorem wt_swap (a b : ℕ) (x y : ℤ) (p : Fin k → ℤ) :
    wt a b x y p = wt a b y x p := by
  let v : Exponent (k+1) := Fin.cons x (Fin.cons y p)
  have he : v ∘ Equiv.swap 0 1 = (Fin.cons y (Fin.cons x p) : Exponent (k+1)) := by
    funext i
    cases i using Fin.cases with
    | zero => rw [Function.comp_apply,Equiv.swap_apply_left]; rfl
    | succ i =>
      cases i using Fin.cases with
      | zero => rw [Function.comp_apply,Fin.succ_zero_eq_one,Equiv.swap_apply_right]; rfl
      | succ i =>
        have hn : i.succ.succ ≠ (1 : Fin (k+2)) := (Fin.succ_injective _).ne (Fin.succ_ne_zero i)
        rw [Function.comp_apply,Equiv.swap_apply_of_ne_of_ne (Fin.succ_ne_zero _) hn]
        simp [v]
  exact congrArg (fun n : ℕ => (n : ℤ)) ((weightCount_perm a b v (Equiv.swap 0 1)).symm.trans
    (congrArg (weightCount a b) he))

theorem wt_zero (a b : ℕ) (x y : ℤ) (p : Fin k → ℤ) :
    wt a b x y (Fin.cons 0 p : Fin (k+1) → ℤ) = wt a b x y p := by
  let v : Exponent (k+2) := Fin.cons x (Fin.cons y (Fin.cons 0 p))
  have he : v ∘ Equiv.swap 0 2 =
      (Fin.cons (0:ℤ) (Fin.cons y (Fin.cons x p)) : Exponent (k+2)) := by
    funext i
    cases i using Fin.cases with
    | zero =>
      rw [Function.comp_apply,Equiv.swap_apply_left]
      rfl
    | succ i =>
      cases i using Fin.cases with
      | zero =>
        rw [Function.comp_apply,Equiv.swap_apply_of_ne_of_ne (Fin.succ_ne_zero _)
          (show (0 : Fin (k+2)).succ ≠ (2 : Fin (k+3)) from
            (Fin.succ_injective _).ne (Ne.symm (Fin.succ_ne_zero (0 : Fin (k+1)))))]
        rfl
      | succ i =>
        cases i using Fin.cases with
        | zero =>
          change v (Equiv.swap 0 2 2) = x
          rw [Equiv.swap_apply_right]
          rfl
        | succ i =>
          have hn : i.succ.succ.succ ≠ (2 : Fin (k+3)) :=
            (Fin.succ_injective _).ne ((Fin.succ_injective _).ne (Fin.succ_ne_zero i))
          rw [Function.comp_apply,Equiv.swap_apply_of_ne_of_ne (Fin.succ_ne_zero _) hn]
          simp [v]
  rw [wt_swap a b x y p]
  have hh := weightCount_perm a b v (Equiv.swap 0 2)
  rw [he,weightCount_cons_zero] at hh
  exact congrArg (fun n : ℕ => (n : ℤ)) hh.symm

theorem wt_neg (a b : ℕ) (x y : ℤ) (p : Fin k → ℤ)
    (i : Fin k) (hi : p i < 0) : wt a b x y p = 0 := by
  unfold wt
  suffices hh : weightCount a b (Fin.cons x (Fin.cons y p) : Exponent (k+1)) = 0 by
    rw [hh,Nat.cast_zero]
  by_contra hn
  obtain ⟨s,_,_,hs⟩ := (weight_positive_iff a b _).mp (Nat.pos_of_ne_zero hn)
  have := hs i.succ.succ
  simp only [Fin.cons_succ] at this
  omega

end
end FixedRank.Hooks

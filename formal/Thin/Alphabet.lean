import Thin.Kernel
import Mathlib.Order.Fin.Basic

/-! Branching and its signed inverse on a finite family of shapes.
The alphabet is encoded by the successive horizontal strips of
a semistandard tableau, starting at its largest letter. -/
namespace FixedRank.Thin
open Finset
noncomputable section
variable {d : ℕ} {R : Type*} [CommRing R]

def Downward (S : Finset (Shape d)) : Prop :=
  (∀ l ∈ S, Antitone l) ∧ ∀ l ∈ S, ∀ t : Shape d, Antitone t → (∀ i, t i ≤ l i) → t ∈ S

def addLetter (S : Finset (Shape d)) (z : R) (f : Shape d → R) (l : Shape d) : R :=
  ∑ m ∈ S, if Interlaces l m then z^(mass l - mass m) * f m else 0

def removeLetter (S : Finset (Shape d)) (z : R) (f : Shape d → R) (l : Shape d) : R :=
  ∑ t ∈ S, if Vertical l t then (-z)^(mass l - mass t) * f t else 0

theorem remove_add {S : Finset (Shape d)} (hS : Downward S) (z : R)
    (f : Shape d → R) (l : Shape d) (hl : l ∈ S) :
    removeLetter S z (addLetter S z f) l = f l := by
  have hc (m t : Shape d) (hv : Vertical l t) (hi : Interlaces t m) : t ∈ S := by
    refine hS.2 l hl t (Fin.antitone_iff_succ_le.mpr ?_) (fun i => (hv i).1)
    exact fun i => (hi.2 i).trans (hi.1 i.castSucc)
  unfold removeLetter addLetter
  calc
    _ = ∑ t ∈ S, ∑ m ∈ S, (if Vertical l t ∧ Interlaces t m then
          (-z)^(mass l - mass t) * z^(mass t - mass m) else 0) * f m := by
      refine sum_congr rfl fun t _ => ?_
      by_cases hv : Vertical l t
      · rw [ite_eq_left hv,mul_sum]
        refine sum_congr rfl fun m _ => ?_
        by_cases hi : Interlaces t m <;> simp [hv,hi,mul_assoc]
      · simp [hv]
    _ = _ := by
      rw [sum_comm]
      simp_rw [← sum_mul]
      have h (m : Shape d) := strip_kernel S l m (hS.1 l hl) hl (hc m) z
      simp_rw [h]
      simp [hl]

def tableau (S : Finset (Shape d)) : List R → Shape d → R
  | [] => fun l => if mass l = 0 then 1 else 0
  | z :: zs => addLetter S z (tableau S zs)

theorem remove_two {S : Finset (Shape d)} (hS : Downward S) (z w : R)
    (xs : List R) (l : Shape d) (hl : l ∈ S) :
    removeLetter S z (removeLetter S w (tableau S (w :: z :: xs))) l = tableau S xs l := by
  have h (t : Shape d) (ht : t ∈ S) :
      removeLetter S w (tableau S (w :: z :: xs)) t = tableau S (z :: xs) t :=
    remove_add hS w _ t ht
  calc
    _ = removeLetter S z (tableau S (z :: xs)) l := by
      unfold removeLetter
      refine sum_congr rfl fun t ht => ?_
      exact congrArg (fun y => if Vertical l t then (-z)^(mass l - mass t) * y else 0) (h t ht)
    _ = _ := remove_add hS z _ l hl

end
end FixedRank.Thin

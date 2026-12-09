import BinaryBridge.Path

/-! Delete a marked unit from a bounded word. A component of size x
in the resulting word has x+1 possible insertion marks. -/
namespace FixedRank.OrderedCount
open BinaryBridge

def insertMarked : List ℕ → ℕ → ℕ × List ℕ
  | [], _ => (0, [])
  | x :: xs, j =>
    if j ≤ x then (j, (x+1) :: xs)
    else
      let z := insertMarked xs (j-(x+1))
      (x+z.1, x :: z.2)

theorem remove_marked {d : ℕ} (w : List ℕ) (hw : ∀ x ∈ w, x ≤ d)
    (i : ℕ) (hi : i < w.sum) :
    ∃ (v : List ℕ) (j : ℕ), v.length = w.length ∧ (∀ x ∈ v, x ≤ d) ∧
      v.sum+1 = w.sum ∧ j < v.sum+v.length ∧ insertMarked v j = (i,w) := by
  induction w generalizing i with
  | nil => simp at hi
  | cons x xs ih =>
    obtain ⟨hx,hxs⟩ := List.forall_mem_cons.mp hw
    rw [List.sum_cons] at hi
    by_cases h : i < x
    · refine ⟨(x-1)::xs, i, rfl, List.forall_mem_cons.mpr ⟨by omega,hxs⟩, ?_, ?_, ?_⟩
      · rw [List.sum_cons,List.sum_cons]; omega
      · rw [List.sum_cons,List.length_cons]; omega
      · rw [insertMarked,ite_eq_left (by omega : i ≤ x-1),Nat.sub_add_cancel (by omega : 1 ≤ x)]
    · obtain ⟨v,j,hl,hv,hs,hj,he⟩ := ih hxs (i-x) (by omega)
      refine ⟨x::v, x+1+j, ?_, List.forall_mem_cons.mpr ⟨hx,hv⟩, ?_, ?_, ?_⟩
      · rw [List.length_cons,List.length_cons,hl]
      · rw [List.sum_cons,List.sum_cons]; omega
      · rw [List.sum_cons,List.length_cons]; omega
      · rw [insertMarked,ite_eq_right (by omega : ¬x+1+j ≤ x),Nat.add_sub_cancel_left,he]
        change (x+(i-x),x::xs) = (i,x::xs)
        rw [Nat.add_sub_of_le (by omega : x ≤ i)]

theorem decrement {h d k : ℕ} (hk : 0 < k) :
    k * Nat.card (Word d h k) ≤ (k-1+h) * Nat.card (Word d h (k-1)) := by
  have aux (p : Fin k × Word d h k) :
      ∃ q : Fin (k-1+h) × Word d h (k-1),
        insertMarked q.2.val q.1.val = (p.1.val,p.2.val) := by
    obtain ⟨v,j,hl,hv,hs,hj,he⟩ := remove_marked p.2.val p.2.property.2.1 p.1.val
      (by rw [p.2.property.2.2]; exact p.1.isLt)
    rw [p.2.property.1] at hl
    rw [p.2.property.2.2] at hs
    exact ⟨(⟨j,by omega⟩,⟨v,hl,hv,by omega⟩),he⟩
  choose f hf using aux
  have hinj : Function.Injective f := by
    intro p q he
    have hp : (p.1.val,p.2.val) = (q.1.val,q.2.val) := by rw [← hf p,← hf q,he]
    exact Prod.ext (Fin.ext (congrArg Prod.fst hp)) (Subtype.ext (congrArg Prod.snd hp))
  simpa only [Nat.card_prod,Nat.card_fin] using Nat.card_le_card_of_injective f hinj

theorem decrement_steps {h d j : ℕ} (hh : 1 ≤ h) (m : ℕ) :
    (j+1)^m * Nat.card (Word d h (j+m)) ≤
      (j+h)^m * Nat.card (Word d h j) := by
  induction m with
  | zero => simp
  | succ m ih =>
    have step := decrement (h:=h) (d:=d) (k:=j+m+1) (by omega)
    rw [Nat.add_sub_cancel] at step
    have ratio : (j+1)*(j+m+h) ≤ (j+m+1)*(j+h) := by
      have hm := Nat.mul_le_mul_left m hh
      nlinarith
    have one : (j+1) * Nat.card (Word d h (j+m+1)) ≤
        (j+h) * Nat.card (Word d h (j+m)) := by
      apply Nat.le_of_mul_le_mul_left _ (by omega : 0 < j+m+1)
      calc
        _ = (j+1) * ((j+m+1) * Nat.card (Word d h (j+m+1))) := by ring
        _ ≤ (j+1) * ((j+m+h) * Nat.card (Word d h (j+m))) := Nat.mul_le_mul_left _ step
        _ ≤ _ := by
          rw [← Nat.mul_assoc,← Nat.mul_assoc]
          exact Nat.mul_le_mul_right _ ratio
    rw [pow_succ,pow_succ,← Nat.add_assoc j m 1]
    calc
      _ = (j+1)^m * ((j+1) * Nat.card (Word d h (j+m+1))) := Nat.mul_assoc _ _ _
      _ ≤ (j+1)^m * ((j+h) * Nat.card (Word d h (j+m))) := Nat.mul_le_mul_left _ one
      _ = (j+h) * ((j+1)^m * Nat.card (Word d h (j+m))) := by ring
      _ ≤ (j+h) * ((j+h)^m * Nat.card (Word d h j)) := Nat.mul_le_mul_left _ ih
      _ = _ := by ring

end FixedRank.OrderedCount

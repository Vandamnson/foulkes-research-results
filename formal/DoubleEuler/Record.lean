import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import BinarySource.Source
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Positivity

/-! Record both tail entries of each letter, then allow all pair
multiplicities independently in the generating product. -/
namespace FixedRank.DoubleEuler
open Finset BinarySource
noncomputable section
variable {a b : ℕ} {l : Shape 2}
abbrev Box (b : ℕ) := Fin (b+1) × Fin (b+1)

def pair (b : ℕ) (v : Shape 2) : Box b :=
  (⟨min (v 1) b,by omega⟩,⟨min (v 2) b,by omega⟩)

def undo (b : ℕ) (z : Box b) : Shape 2 :=
  ![b-z.1.val-z.2.val,z.1.val,z.2.val]

theorem recover {v : Shape 2} (hv : mass v = b) : undo b (pair b v) = v := by
  rw [mass,Fin.sum_univ_three] at hv
  funext i
  fin_cases i <;> simp [undo,pair] <;> omega

def record (s : Config3 a b l) : Box b → Fin (a+1) := fun z =>
  ⟨(s.val.map (pair b)).count z,Nat.lt_succ_of_le ((Multiset.count_le_card _ _).trans_eq
    ((Multiset.card_map _ _).trans s.property.1))⟩

theorem record_injective : Function.Injective (record (a:=a) (b:=b) (l:=l)) := by
  have back (s : Config3 a b l) : (s.val.map (pair b)).map (undo b) = s.val := by
    rw [Multiset.map_map]
    exact (Multiset.map_congr rfl fun v hv => recover (s.property.2.1 v hv)).trans
      (Multiset.map_id _)
  intro s t h
  apply Subtype.ext
  rw [← back s,← back t]
  exact congrArg (Multiset.map (undo b)) (Multiset.ext.mpr
    fun z => congrArg Fin.val (congrFun h z))

def value (q v : ℝ) (z : Box b) : ℝ := q ^ z.1.val * v ^ z.2.val

theorem recorded (s : Config3 a b l) (q v : ℝ) :
    ∏ z : Box b, value q v z ^ (record s z).val = q^(l 1) * v^(l 2) := by
  let u := s.val.map (pair b)
  have he : (u.map (value q v)).prod = ∏ z : Box b, value q v z ^ u.count z := by
    rw [prod_multiset_map_count]
    exact prod_subset (subset_univ _) fun z _ hz => by
      rw [Multiset.count_eq_zero_of_notMem (mt Multiset.mem_toFinset.mpr hz),pow_zero]
  apply he.symm.trans
  have hm : u.map (value q v) = s.val.map (fun w => q^(w 1) * v^(w 2)) := by
    unfold u
    rw [Multiset.map_map]
    refine Multiset.map_congr rfl fun w hw => ?_
    have h := s.property.2.1 w hw
    simp only [Function.comp_apply,value,pair,min_eq_left ((slot_le_mass w _).trans_eq h)]
  rw [hm]
  have hp (f : Multiset (Shape 2)) : (f.map (fun w => q^(w 1) * v^(w 2))).prod =
      q^(f.sum 1) * v^(f.sum 2) := by
    induction f using Multiset.induction_on with
    | empty => simp
    | cons w f ih => simp only [Multiset.map_cons,Multiset.prod_cons,ih,Multiset.sum_cons,
        Pi.add_apply,pow_add]; exact mul_mul_mul_comm _ _ _ _
  rw [hp,Nat.cast_injective (s.property.2.2 1),Nat.cast_injective (s.property.2.2 2)]

theorem generating (a b : ℕ) (l : Shape 2) {q v : ℝ} (hq : 0 < q) (hv : 0 < v) :
    (weightCount a b (d:=2) (fun i => l i) : ℝ) * (q^(l 1) * v^(l 2)) ≤
      ∏ z : Box b, ∑ j : Fin (a+1), value q v z ^ j.val := by
  classical
  let : Finite (Config3 a b l) := weight_finite a b (d:=2) (fun i => l i)
  let _ := Fintype.ofFinite (Config3 a b l)
  change (Nat.card (Config3 a b l) : ℝ) * _ ≤ _
  rw [Nat.card_eq_fintype_card,← card_univ,← nsmul_eq_mul,← sum_const,
    Fintype.prod_sum (κ:=fun _ => Fin (a+1)) (fun z j => value q v z ^ j.val)]
  refine sum_le_sum_of_injOn record record_injective.injOn (subset_univ _) ?_ ?_
  · intro s _
    exact (recorded s q v).symm.le
  · intro w _ _
    exact prod_nonneg fun z _ => pow_nonneg (by unfold value; positivity) _

end
end FixedRank.DoubleEuler

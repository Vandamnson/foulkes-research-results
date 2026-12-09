import DoubleEuler.Record

/-! Record a monomial by all its tail coordinates. The degree determines
the omitted first coordinate, even when the tail is empty. The finite
generating product allows the recorded multiplicities to vary independently. -/
namespace FixedRank.ManyEuler
open Finset
noncomputable section
variable {d a b : ℕ} {l : Shape d}

abbrev Box (d b : ℕ) := Fin d → Fin (b+1)

abbrev Entries (a b : ℕ) (l : Shape d) := {s : Multiset (Shape d) //
  s.card = a ∧ (∀ v ∈ s, mass v = b) ∧ ∀ i, (s.sum i : ℤ) = l i}

def encode (b : ℕ) (v : Shape d) : Box d b :=
  fun i => ⟨min (v i.succ) b,Nat.lt_succ_of_le (min_le_right _ _)⟩

def undo (b : ℕ) (z : Box d b) : Shape d := completeSlot b (fun i => (z i).val)

theorem encode_val {v : Shape d} (hv : mass v = b) (i : Fin d) :
    (encode b v i).val = tail v i :=
  min_eq_left ((slot_le_mass v i.succ).trans_eq hv)

theorem recover {v : Shape d} (hv : mass v = b) : undo b (encode b v) = v := by
  unfold undo
  rw [show (fun i => (encode b v i).val) = tail v from funext (encode_val hv)]
  exact completeSlot_tail hv

def record (s : Entries a b l) : Box d b → Fin (a+1) := fun z =>
  ⟨(s.val.map (encode b)).count z,Nat.lt_succ_of_le ((Multiset.count_le_card _ _).trans_eq
    ((Multiset.card_map _ _).trans s.property.1))⟩

theorem record_injective : Function.Injective (record (a:=a) (b:=b) (l:=l)) := by
  have back (s : Entries a b l) : (s.val.map (encode b)).map (undo b) = s.val := by
    rw [Multiset.map_map]
    exact (Multiset.map_congr rfl fun v hv => recover (s.property.2.1 v hv)).trans
      (Multiset.map_id _)
  intro s t h
  apply Subtype.ext
  rw [← back s,← back t]
  exact congrArg (Multiset.map (undo b)) (Multiset.ext.mpr
    fun z => congrArg Fin.val (congrFun h z))

def value (q : Fin d → ℝ) (z : Box d b) : ℝ := ∏ i, q i ^ (z i).val

theorem recorded (s : Entries a b l) (q : Fin d → ℝ) :
    ∏ z : Box d b, value q z ^ (record s z).val = ∏ i, q i ^ tail l i := by
  let u := s.val.map (encode b)
  have he : (u.map (value q)).prod = ∏ z : Box d b, value q z ^ u.count z := by
    rw [prod_multiset_map_count]
    exact prod_subset (subset_univ _) fun z _ hz => by
      rw [Multiset.count_eq_zero_of_notMem (mt Multiset.mem_toFinset.mpr hz),pow_zero]
  apply he.symm.trans
  have hm : u.map (value q) = s.val.map (fun w => ∏ i, q i ^ tail w i) := by
    unfold u
    rw [Multiset.map_map]
    refine Multiset.map_congr rfl fun w hw => ?_
    change (∏ i, q i ^ (encode b w i).val) = ∏ i, q i ^ tail w i
    refine prod_congr rfl fun i _ => ?_
    rw [encode_val (s.property.2.1 w hw)]
  have hp (f : Multiset (Shape d)) :
      (f.map (fun w => ∏ i, q i ^ tail w i)).prod = ∏ i, q i ^ tail f.sum i := by
    induction f using Multiset.induction_on with
    | empty => simp [tail]
    | cons w f ih =>
      rw [Multiset.map_cons,Multiset.prod_cons,ih,Multiset.sum_cons]
      simp only [tail,Pi.add_apply,pow_add,prod_mul_distrib]
  have hs : s.val.sum = l := funext fun i => Nat.cast_injective (s.property.2.2 i)
  rw [hm,hp,hs]

theorem generating (a b : ℕ) (l : Shape d) {q : Fin d → ℝ} (hq : ∀ i, 0 < q i) :
    (weightCount a b (d:=d) (fun i => l i) : ℝ) * (∏ i, q i ^ tail l i) ≤
      ∏ z : Box d b, ∑ j : Fin (a+1), value q z ^ j.val := by
  classical
  let : Finite (Entries a b l) := weight_finite a b (d:=d) (fun i => l i)
  let _ := Fintype.ofFinite (Entries a b l)
  change (Nat.card (Entries a b l) : ℝ) * _ ≤ _
  rw [Nat.card_eq_fintype_card,← card_univ,← nsmul_eq_mul,← sum_const,
    Fintype.prod_sum (κ:=fun _ => Fin (a+1)) (fun z j => value q z ^ j.val)]
  refine sum_le_sum_of_injOn record record_injective.injOn (subset_univ _) ?_ ?_
  · intro s _
    exact (recorded s q).symm.le
  · intro w _ _
    refine prod_nonneg fun z _ => pow_nonneg ?_ _
    unfold value
    exact prod_nonneg fun i _ => pow_nonneg (hq i).le _

end
end FixedRank.ManyEuler

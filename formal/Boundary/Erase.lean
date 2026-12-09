import FixedRank.Alternant

/-! Deleting coordinate one, and restoring it by zero, commute with
multiset sums. On nonnegative slots a zero total forces every slot to
have a zero in that position. -/
namespace FixedRank.Boundary
open Multiset
variable {d : ℕ}

def cut (v : Slot (d+2)) : Shape d := Fin.cons (v 0) (fun i : Fin d => v i.succ.succ)

def put (v : Shape d) : Slot (d+2) := Fin.cons (v 0) (Fin.cons 0 (tail v) : Shape d)

@[simp] theorem cut_zero (v : Slot (d+2)) : cut v 0 = v 0 := by simp [cut]

@[simp] theorem cut_succ (v : Slot (d+2)) (i : Fin d) :
    cut v i.succ = v i.succ.succ := by simp [cut]

@[simp] theorem put_zero (v : Shape d) : put v 0 = v 0 := by simp [put]

@[simp] theorem put_one (v : Shape d) : put v 1 = 0 := by
  rw [← Fin.succ_zero_eq_one]
  simp only [put,Fin.cons_succ,Fin.cons_zero]

@[simp] theorem put_later (v : Shape d) (i : Fin d) :
    put v i.succ.succ = v i.succ := by simp [put,tail]

@[simp] theorem cut_put (v : Shape d) : cut (put v) = v := by
  funext i
  cases i using Fin.cases with
  | zero => rw [cut_zero,put_zero]
  | succ i => rw [cut_succ,put_later]

theorem put_cut {v : Slot (d+2)} (h : v 1 = 0) : put (cut v) = v := by
  funext i
  cases i using Fin.cases with
  | zero => rw [put_zero,cut_zero]
  | succ i =>
    cases i using Fin.cases with
    | zero => rw [Fin.succ_zero_eq_one,put_one,h]
    | succ i => rw [put_later,cut_succ]

theorem put_cut_iff (v : Slot (d+2)) : put (cut v) = v ↔ v 1 = 0 := by
  refine ⟨fun he => ?_,put_cut⟩
  exact (congrFun he 1).symm.trans (put_one _)

theorem mass_cut_add (v : Slot (d+2)) : mass (cut v) + v 1 = mass v := by
  have ht : tail (cut v) = tail (tail v) := by
    funext i
    exact cut_succ v i
  have hv : tail v 0 = v 1 := by rw [tail,Fin.succ_zero_eq_one]
  rw [mass_tail (cut v),mass_tail v,mass_tail (tail v),cut_zero,ht,hv]
  omega

theorem mass_cut {v : Slot (d+2)} (h : v 1 = 0) : mass (cut v) = mass v := by
  simpa only [h,add_zero] using mass_cut_add v

@[simp] theorem mass_put (v : Shape d) : mass (put v) = mass v := by
  have h := mass_cut (put_one v)
  rw [cut_put] at h
  exact h.symm

theorem cut_sum (s : Multiset (Slot (d+2))) : (s.map cut).sum = cut s.sum := by
  induction s using Multiset.induction_on with
  | empty =>
    funext i
    cases i using Fin.cases <;> simp
  | cons v s ih =>
    rw [map_cons,sum_cons,ih,sum_cons]
    funext i
    cases i using Fin.cases with
    | zero => rw [Pi.add_apply,cut_zero,cut_zero,cut_zero,Pi.add_apply]
    | succ i => rw [Pi.add_apply,cut_succ,cut_succ,cut_succ,Pi.add_apply]

theorem put_sum (s : Multiset (Shape d)) : (s.map put).sum = put s.sum := by
  induction s using Multiset.induction_on with
  | empty =>
    funext i
    cases i using Fin.cases with
    | zero => simp
    | succ i =>
      cases i using Fin.cases with
      | zero => rw [Fin.succ_zero_eq_one]; simp
      | succ j => simp
  | cons v s ih =>
    rw [map_cons,sum_cons,ih,sum_cons]
    funext i
    cases i using Fin.cases with
    | zero => rw [Pi.add_apply,put_zero,put_zero,put_zero,Pi.add_apply]
    | succ i =>
      cases i using Fin.cases with
      | zero => rw [Fin.succ_zero_eq_one,Pi.add_apply,put_one,put_one,put_one,add_zero]
      | succ i => rw [Pi.add_apply,put_later,put_later,put_later,Pi.add_apply]

theorem one_zero_of_mem {s : Multiset (Slot (d+2))} (h : s.sum 1 = 0)
    {v : Slot (d+2)} (hv : v ∈ s) : v 1 = 0 := by
  obtain ⟨t,rfl⟩ := exists_cons_of_mem hv
  rw [sum_cons,Pi.add_apply] at h
  omega

@[simp] theorem map_cut_put (s : Multiset (Shape d)) : (s.map put).map cut = s := by
  rw [map_map]
  exact (Multiset.map_congr rfl (fun v _ => cut_put v)).trans (map_id' _)

theorem map_put_cut {s : Multiset (Slot (d+2))} (h : s.sum 1 = 0) : (s.map cut).map put = s := by
  rw [map_map]
  exact (Multiset.map_congr rfl (fun _ hv => put_cut (one_zero_of_mem h hv))).trans (map_id' _)

theorem mass_cut_mem {s : Multiset (Slot (d+2))} {b : ℕ} (h : s.sum 1 = 0)
    (hm : ∀ v ∈ s, mass v = b) : ∀ v ∈ s.map cut, mass v = b := by
  intro v hv
  obtain ⟨w,hw,rfl⟩ := mem_map.mp hv
  exact (mass_cut (one_zero_of_mem h hw)).trans (hm w hw)

theorem mass_put_mem {s : Multiset (Shape d)} {b : ℕ}
    (hm : ∀ v ∈ s, mass v = b) : ∀ v ∈ s.map put, mass v = b := by
  intro v hv
  obtain ⟨w,hw,rfl⟩ := mem_map.mp hv
  exact (mass_put w).trans (hm w hw)

end FixedRank.Boundary

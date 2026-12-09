import BinaryLift.Basic

namespace FixedRank.BinaryLift
open Finset Radial.Words DegreePad AnchorClasses
noncomputable section
variable {n a : ℕ}

def counts (l : List (Position n)) (r : Position n) : ℕ := l.count r

def ends (E : List (Position n × Position n)) : Position n → ℕ :=
  counts (E.map Prod.fst) + counts (E.map Prod.snd)

theorem counts_cons (i : Position n) (l : List (Position n)) :
    counts (i::l) = hit i + counts l := by
  funext r
  simp [counts,List.count_cons,hit,add_comm]

theorem counts_sum (l : List (Position n)) : ∑ r, counts l r = l.length := by
  induction l with
  | nil => simp [counts]
  | cons i l ih =>
    rw [counts_cons]
    simp only [Pi.add_apply,sum_add_distrib,hit_sum,ih,List.length_cons,add_comm]

theorem ends_cons (i j : Position n) (E : List (Position n × Position n)) :
    ends ((i,j)::E) = hit i + hit j + ends E := by
  simp only [ends,List.map_cons,counts_cons]
  ac_rfl

theorem ends_sum (E : List (Position n × Position n)) : ∑ r, ends E r = 2*E.length := by
  simp only [ends,Pi.add_apply,sum_add_distrib,counts_sum,List.length_map,two_mul]

theorem singles (u : Position n ≃ Fin a) (U : List (Position n)) :
    Lift u (U.length • colShape 1 1) (counts U) (fun _ => 1) := by
  induction U with
  | nil =>
    have he : counts ([] : List (Position n)) = 0 := by funext r; simp [counts]
    rw [he,List.length_nil,zero_smul]
    exact unit u
  | cons i U ih =>
    rw [counts_cons,List.length_cons,succ_nsmul,add_comm (U.length • colShape 1 1)]
    simpa only [one_mul] using (single u i).mul ih

theorem pairs (u : Position n ≃ Fin a) (E : List (Position n × Position n)) :
    Lift u (E.length • colShape 1 2) (ends E) (DegreePad.pad E) := by
  induction E with
  | nil =>
    have he : ends ([] : List (Position n × Position n)) = 0 := by funext r; simp [ends,counts]
    rw [he,List.length_nil,zero_smul]
    exact unit u
  | cons e E ih =>
    obtain ⟨i,j⟩ := e
    rw [ends_cons,List.length_cons,succ_nsmul,add_comm (E.length • colShape 1 2)]
    exact (difference u i j).mul ih

end
end FixedRank.BinaryLift

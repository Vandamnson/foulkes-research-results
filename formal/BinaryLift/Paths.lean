import BinaryLift.Lists

namespace FixedRank.BinaryLift
open Finset DegreePad AnchorClasses BinaryBridge
noncomputable section
variable {n a d r : ℕ}

def label (n k : ℕ) : Position n := rep n (k+3)

theorem label_of_lt {k : ℕ} (hk : k < n) : label n k = free ⟨k,hk⟩ := by
  simp [label,rep,hk,show k+3 ≠ 1 by omega,show k+3 ≠ 2 by omega]

theorem label_count (l : List ℕ) (hl : ∀ k ∈ l, k < n) (i : Position n) :
    counts (l.map (label n)) i = if color i < 3 then 0 else l.count (color i - 3) := by
  induction l with
  | nil => simp [counts]
  | cons k l ih =>
    have hk := hl k List.mem_cons_self
    rw [List.map_cons,counts_cons,Pi.add_apply,ih (fun j hj => hl j (List.mem_cons_of_mem k hj)),
      label_of_lt hk]
    rcases i with i | i | i | i
    · simp [color,hit,free]
    · simp [color,hit,free]
    · simp [color,hit,free]
    · simp [color,hit,free,List.count_cons,show ¬i.val+3 < 3 by omega,Fin.ext_iff,add_comm]

def liftEdges (n : ℕ) (E : List (ℕ × ℕ)) : List (Position n × Position n) :=
  E.map fun e => (label n e.2, label n e.1)

def pathDeg (n : ℕ) (E : List (ℕ × ℕ)) (U : List ℕ) : Position n → ℕ :=
  ends (liftEdges n E) + counts (U.map (label n))

theorem path_degrees {p : Path d n r} {E : List (ℕ × ℕ)} {U : List ℕ}
    (h : Edges d 0 p.val.val [] E U) (i : Position n) :
    pathDeg n E U i = if color i < 3 then 0 else d := by
  have hv : ∀ e ∈ E, e.1 < e.2 ∧ e.2 < n := by
    simpa only [zero_add,p.val.property.1] using h.valid
  have hu : ∀ k ∈ U, k < n := by simpa only [zero_add,p.val.property.1] using h.free
  have hl : ∀ k ∈ E.map Prod.fst, k < n := by
    intro k hk
    obtain ⟨e,he,rfl⟩ := List.mem_map.mp hk
    exact (hv e he).1.trans (hv e he).2
  have hr : ∀ k ∈ E.map Prod.snd, k < n := by
    intro k hk
    obtain ⟨e,he,rfl⟩ := List.mem_map.mp hk
    exact (hv e he).2
  have h1 : (liftEdges n E).map Prod.fst = (E.map Prod.snd).map (label n) := by
    simp only [liftEdges,List.map_map]; rfl
  have h2 : (liftEdges n E).map Prod.snd = (E.map Prod.fst).map (label n) := by
    simp only [liftEdges,List.map_map]; rfl
  simp only [pathDeg,ends,Pi.add_apply,h1,h2,label_count _ hu,label_count _ hl,label_count _ hr]
  by_cases hc : color i < 3
  · simp [hc]
  · have hc' : color i - 3 < n := by
      rcases i with i|i|i|i <;> simp [color] at hc ⊢
    have ht := h.total (color i - 3)
    simp only [List.count_nil,zero_add,p.val.property.1,Nat.zero_le,true_and,ite_eq_left hc'] at ht
    simp only [ite_eq_right hc]
    omega

theorem path_size {p : Path d n r} {E : List (ℕ × ℕ)} {U : List ℕ}
    (h : Edges d 0 p.val.val [] E U) : 2*r + U.length = n*d := by
  have he : E.length = r := h.size.trans p.val.property.2.2
  have hs : ∑ i, pathDeg n E U i = n*d := by
    simp_rw [path_degrees (p:=p) h]
    simp [Fintype.sum_sum_type,color,show ∀ j : Fin n, ¬ j.val+3 < 3 by intro j; omega]
  simpa only [pathDeg,Pi.add_apply,sum_add_distrib,ends_sum,counts_sum,liftEdges,
    List.length_map,he] using hs

theorem path_lift (u : Position n ≃ Fin a) (E : List (ℕ × ℕ)) (U : List ℕ) :
    Lift u (E.length • Radial.Words.colShape 1 2 + U.length • Radial.Words.colShape 1 1)
      (pathDeg n E U) (fun x => pathValue x E) := by
  have he : (DegreePad.pad (liftEdges n E) : (Position n → ℂ) → ℂ) =
      fun x => pathValue x E := by
    funext x
    simp only [DegreePad.pad,liftEdges,List.map_map,pathValue,bracketEval,label]
    rfl
  have h := (pairs u (liftEdges n E)).mul (singles u (U.map (label n)))
  rw [he,show (liftEdges n E).length = E.length by simp [liftEdges],List.length_map] at h
  simpa only [mul_one,pathDeg] using h

end
end FixedRank.BinaryLift

import FixedRank.PackDelete
import FixedRank.GridInvariant

/-! Multiplying by a pure first-variable monomial. The normalization is
the number of choices of the distinguished pure row. -/
namespace FixedRank.Radial.Words
open Finset
noncomputable section
variable {a b d : ℕ}

def push : GridFun a b d →ₗ[ℂ] GridFun (a+1) b d where
  toFun f := ∑ q : Fin (a+1), lift q f
  map_add' f g := by
    rw [← sum_add_distrib]
    apply sum_congr rfl
    intro q _
    funext w
    by_cases h : pureAt q w <;> simp [lift,h]
  map_smul' c f := by
    change _ = c • ∑ q : Fin (a+1), lift q f
    rw [Finset.smul_sum]
    apply sum_congr rfl
    intro q _
    funext w
    by_cases h : pureAt q w <;> simp [lift,h]

theorem push_apply (f : GridFun a b d) (w : Grid (a+1) b d) :
    push f w = ∑ q, if pureAt q w then f (delete q w) else 0 := by
  change (∑ q, lift q f) w = _
  rw [Finset.sum_apply]
  rfl

theorem push_formula (f : GridFun a b d) (hf : f ∈ invariant a b d)
    (w : Grid (a+1) b d) (u : Grid a b d) (he : pack w = pureRow b d ::ₘ pack u) :
    push f w = ((pack w).count (pureRow b d) : ℂ) * f u := by
  have hc : ((pack w).count (pureRow b d) : ℂ) =
      ∑ q, if pureRow b d = row w q then (1:ℂ) else 0 := by
    simp only [pack,Multiset.count_map,sum_boole,Finset.card,Finset.filter_val]
  rw [push_apply,hc,sum_mul]
  refine sum_congr rfl fun q _ => ?_
  by_cases h : pureAt q w
  · have hq := (pureAt_iff q w).mp h
    have hm := pack_delete q w
    rw [he,hq] at hm
    have heq : pack (delete q w) = pack u := (Multiset.cons_inj_right _).mp hm.symm
    rw [ite_eq_left h, ite_eq_left hq.symm,one_mul,invariant_iff.mp hf _ _ heq]
  · have hq : pureRow b d ≠ row w q := fun e => h ((pureAt_iff q w).mpr e.symm)
    rw [ite_eq_right h,ite_eq_right hq,zero_mul]

theorem push_invariant (f : GridFun a b d) (hf : f ∈ invariant a b d) :
    push f ∈ invariant (a+1) b d := by
  intro w v hw
  by_cases h : pureRow b d ∈ pack w
  · obtain ⟨q,_,hq⟩ := Multiset.mem_map.mp h
    have he := pack_delete q w
    rw [hq] at he
    rw [push_formula f hf w (delete q w) he,
      push_formula f hf v (delete q w) (hw.symm.trans he), hw]
  · have hz (u : Grid (a+1) b d) (hu : pack u = pack w) : push f u = 0 := by
      rw [push_apply]
      refine sum_eq_zero fun q _ => ite_eq_right (fun hp => h ?_)
      rw [← hu,pack_delete q u,(pureAt_iff q u).mp hp]
      exact Multiset.mem_cons_self _ _
    exact (hz w rfl).trans (hz v hw.symm).symm

def gridPush : invariant a b d →ₗ[ℂ] invariant (a+1) b d :=
  push.restrict push_invariant

theorem gridPush_injective : Function.Injective (gridPush (a:=a) (b:=b) (d:=d)) := by
  intro f g h
  apply Subtype.ext
  funext u
  obtain ⟨w,he⟩ := pack_onto (a:=a+1) (b:=b) (pureRow b d ::ₘ pack u)
    (by rw [Multiset.card_cons,(pack_spec u).1]) (by
      intro v hv
      rcases Multiset.mem_cons.mp hv with rfl|hv
      · exact mass_hist _
      · exact (pack_spec u).2 v hv)
  have hh : push f.val w = push g.val w :=
    congrArg (fun z : invariant (a+1) b d => z.val w) h
  rw [push_formula _ f.property w u he,push_formula _ g.property w u he] at hh
  have hp : 0 < (pack w).count (pureRow b d) :=
    Multiset.count_pos.mpr (he.symm ▸ Multiset.mem_cons_self _ _)
  exact mul_left_cancel₀ (Nat.cast_ne_zero.mpr hp.ne') hh

theorem push_raise (i j : Ix d) (h : i < j) (f : GridFun a b d) :
    E i j (push f) = push (E i j f) := by
  change E i j (∑ q, lift q f) = ∑ q, lift q (E i j f)
  rw [map_sum]
  exact sum_congr rfl fun q _ => E_lift q i (ne_of_gt (lt_of_le_of_lt (Fin.zero_le _) h)) f

end
end FixedRank.Radial.Words

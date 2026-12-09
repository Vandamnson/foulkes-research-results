import Concentration.Monomials
import FixedRank.Alternant

/-! Restore the omitted exponent of each degree-g letter. This gives an
equivalence between its bounded-coordinate realization and the full Weyl
weight fiber, including both repeated letters and the pure first variable. -/
namespace FixedRank.Extraction
open Concentration (Letters)
noncomputable section
variable {d g a : ℕ}

def expandLetter (v : Letters d g) : Shape (d+1) :=
  completeSlot g (fun i => (v.val i).val)

@[simp] theorem expandLetter_mass (v : Letters d g) : mass (expandLetter v) = g :=
  mass_completeSlot v.property

@[simp] theorem expandLetter_succ (v : Letters d g) (i : Fin (d+1)) :
    expandLetter v i.succ = (v.val i).val :=
  congrFun (tail_completeSlot g (fun j => (v.val j).val)) i

def fullSum (s : Sym (Letters d g) a) : Shape (d+1) :=
  (s.val.map expandLetter).sum

def hit (l : Shape (d+1)) (σ : Equiv.Perm (Fin (d+2))) (s : Sym (Letters d g) a) : Prop :=
  ∀ i, fullSum s i + i.val = l i + (σ i).val

instance hitDecidable (l : Shape (d+1)) (σ : Equiv.Perm (Fin (d+2)))
    (s : Sym (Letters d g) a) : Decidable (hit l σ s) := by
  unfold hit
  infer_instance

private def compress (g : ℕ) (v : Shape (d+1)) : Letters d g :=
  if h : mass v = g then
    ⟨fun i => ⟨v i.succ, Nat.lt_succ_of_le ((slot_le_mass v i.succ).trans_eq h)⟩,
      by change mass (tail v) ≤ g; have := mass_tail v; omega⟩
  else ⟨fun _ => 0, by simp⟩

private theorem compress_coord {v : Shape (d+1)} (h : mass v = g) (i : Fin (d+1)) :
    ((compress g v).val i).val = v i.succ := by
  simp only [compress, dite_eq_left h]

private theorem compress_expand (v : Letters d g) : compress g (expandLetter v) = v := by
  apply Subtype.ext
  funext i
  exact Fin.ext ((compress_coord (expandLetter_mass v) i).trans (expandLetter_succ v i))

private theorem expand_compress {v : Shape (d+1)} (h : mass v = g) :
    expandLetter (compress g v) = v := by
  have he : (fun i => ((compress g v).val i).val) = tail v :=
    funext (compress_coord h)
  exact (congrArg (completeSlot g) he).trans (completeSlot_tail h)

private theorem map_compress (s : Multiset (Letters d g)) :
    (s.map expandLetter).map (compress g) = s := by
  have h : compress g ∘ (@expandLetter d g) = id := funext compress_expand
  rw [Multiset.map_map, h, Multiset.map_id]

private theorem map_expand (s : Multiset (Shape (d+1))) (h : ∀ v ∈ s, mass v = g) :
    (s.map (compress g)).map expandLetter = s := by
  rw [Multiset.map_map]
  exact (Multiset.map_congr rfl (fun v hv => expand_compress (h v hv))).trans (Multiset.map_id' s)

private def fromFull {l : Shape (d+1)} {σ : Equiv.Perm (Fin (d+2))} (y : Full a g l σ) :
    {s : Sym (Letters d g) a // hit l σ s} := by
    let s : Sym (Letters d g) a :=
      ⟨y.val.map (compress g), (Multiset.card_map _ _).trans y.property.1⟩
    refine ⟨s, ?_⟩
    have he : fullSum s = y.val.sum :=
      congrArg Multiset.sum (map_expand y.val y.property.2.1)
    intro i
    rw [he]
    exact y.property.2.2 i

def hitEquivFull (a g : ℕ) (l : Shape (d+1)) (σ : Equiv.Perm (Fin (d+2))) :
    {s : Sym (Letters d g) a // hit l σ s} ≃ Full a g l σ where
  toFun x := ⟨x.val.val.map expandLetter, by
    refine ⟨(Multiset.card_map _ _).trans x.val.property, ?_, x.property⟩
    intro v hv
    obtain ⟨z, _, rfl⟩ := Multiset.mem_map.mp hv
    exact expandLetter_mass z⟩
  invFun := fromFull
  left_inv x := Subtype.ext (Sym.ext (map_compress x.val.val))
  right_inv y := Subtype.ext (map_expand y.val y.property.2.1)

theorem card_hit (a g : ℕ) (l : Shape (d+1)) (σ : Equiv.Perm (Fin (d+2))) :
    Nat.card {s : Sym (Letters d g) a // hit l σ s} = Nat.card (Full a g l σ) :=
  Nat.card_congr (hitEquivFull a g l σ)

end
end FixedRank.Extraction

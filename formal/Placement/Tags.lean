import Placement.Decompose
import Errors.Repeated
import Errors.Universe
import Layers.Tagged
import Layers.PairTags

/-! At fixed head and transverse degree, the transverse row ranges
over all monomials of that degree. The multiset of these tags controls
all row-size tests and the entire scalar partition. -/
namespace FixedRank.Placement
open Layers Errors Multiset

variable {d T : ℕ} {s t : Multiset (Shape (d+1))}

def tag (w : Shape (d+1)) : ℕ × ℕ := (w 0, mass (tail w))

def tags (s : Multiset (Shape (d+1))) : Multiset (ℕ × ℕ) := s.map tag

theorem tag_inj {v w : Shape (d+1)} (ht : tag v = tag w) (hw : tail v = tail w) :
    v = w := by
  funext i
  cases i using Fin.cases with
  | zero => exact congrArg Prod.fst ht
  | succ i => exact congrFun hw i

theorem tag_surj (t : ℕ × ℕ) (y : Shape d) (h : mass y = t.2) :
    ∃ v : Shape (d+1), tag v = t ∧ tail v = y := by
  let v : Shape (d+1) := Fin.cons t.1 y
  have h0 : v 0 = t.1 := by simp [v]
  have hy : tail v = y := by funext i; simp [tail, v]
  exact ⟨v, Prod.ext h0 ((congrArg mass hy).trans h), hy⟩

theorem tag_tail_injective (d : ℕ) :
    Function.Injective (fun v : Shape (d+1) => (tag v, tail v)) :=
  fun _ _ h => tag_inj (congrArg Prod.fst h) (congrArg Prod.snd h)

theorem tags_head_sum (s : Multiset (Shape (d+1))) : ((tags s).map Prod.fst).sum = s.sum 0 := by
  unfold tags
  induction s using Multiset.induction_on with
  | empty => rfl
  | cons v s ih =>
    rw [map_cons, map_cons, sum_cons, ih, sum_cons, Pi.add_apply, tag]

theorem tags_heads (h : tags s = tags t) : s.sum 0 = t.sum 0 := by
  rw [← tags_head_sum s, h, tags_head_sum]

theorem tags_card (h : tags s = tags t) : s.card = t.card := by
  simpa only [tags, card_map] using congrArg Multiset.card h

theorem tags_masses (h : tags s = tags t) : s.map mass = t.map mass := by
  have hm (u : Multiset (Shape (d+1))) :
      (tags u).map (fun z => z.1 + z.2) = u.map mass := by
    rw [tags, map_map]
    exact Multiset.map_congr rfl fun v _ => (mass_tail v).symm
  rw [← hm s, h, hm]

theorem tags_mass (h : tags s = tags t) : mass s.sum = mass t.sum := by
  have he (u : Multiset (Shape (d+1))) : (u.map mass).sum = mass u.sum := by
    induction u using Multiset.induction_on with
    | empty => simp [mass]
    | cons v u ih => rw [map_cons, sum_cons, ih, mass_cons]
  rw [← he s, tags_masses h, he]

theorem tags_tail_mass (h : tags s = tags t) : mass (tail s.sum) = mass (tail t.sum) := by
  have hm := tags_mass h
  rw [mass_tail s.sum, mass_tail t.sum, tags_heads h] at hm
  exact Nat.add_left_cancel hm

theorem tags_occ (h : tags s = tags t) (g : ℕ) : occ g s = occ g t := by
  have he := congrArg (fun u : Multiset ℕ => (u.filter fun i => g < i).card) (tags_masses h)
  simp only [filter_map, card_map] at he
  exact he

theorem tags_scalars (h : tags s = tags t) : scalars s = scalars t := by
  have he := congrArg (fun u : Multiset (ℕ × ℕ) =>
    (u.filter fun z => z.2 = 0).map Prod.fst) h
  simp only [tags, filter_map, map_map] at he
  exact he

theorem tags_positives (h : tags s = tags t) : tags (positives s) = tags (positives t) := by
  have he := congrArg (fun u : Multiset (ℕ × ℕ) => u.filter fun z => z.2 ≠ 0) h
  simp only [tags, filter_map] at he
  exact he

theorem tags_all (h : tags s = tags t) (P : ℕ → Prop) :
    (∀ w ∈ s, P (mass w)) ↔ ∀ w ∈ t, P (mass w) := by
  have he : (∀ i ∈ s.map mass, P i) ↔ ∀ i ∈ t.map mass, P i := by rw [tags_masses h]
  simpa only [Multiset.forall_mem_map_iff] using he

theorem tags_lower (h : tags s = tags t) :
    (∀ w ∈ s, 2 ≤ mass w) ↔ ∀ w ∈ t, 2 ≤ mass w :=
  tags_all h (fun i => 2 ≤ i)

theorem tags_upper (h : tags s = tags t) (g : ℕ) :
    (∀ w ∈ s, mass w ≤ g) ↔ ∀ w ∈ t, mass w ≤ g :=
  tags_all h (fun i => i ≤ g)

theorem tags_fits (h : tags s = tags t) (g T : ℕ) :
    FitsCore g T s ↔ FitsCore g T t :=
  and_congr (by rw [tags_mass h]) (tags_upper h g)

theorem tags_core (h : tags s = tags t) (g T : ℕ) :
    (mass s.sum ≤ T ∧ ∀ w ∈ s, 2 ≤ mass w ∧ mass w ≤ g) ↔
      (mass t.sum ≤ T ∧ ∀ w ∈ t, 2 ≤ mass w ∧ mass w ≤ g) :=
  and_congr (by rw [tags_mass h]) (tags_all h fun i => 2 ≤ i ∧ i ≤ g)

theorem core_of_tags (A : Core T T (d+2)) (h : tags s = tags A.val) :
    mass s.sum ≤ T ∧ ∀ v ∈ s, 2 ≤ mass v ∧ mass v ≤ T :=
  (tags_core h T T).mpr A.property

end FixedRank.Placement

import Allocation.Move

/-! Transporting a packet preserves the required transverse degree.
The low charges cost at most a square. The shift is paid only for
rows which survive the removal of scalar tags. -/
namespace FixedRank.Allocation
open Placement Multiset
variable {d : ℕ}

def charge (u : Multiset (ℕ × ℕ)) : ℕ := (u.map Prod.fst).sum

def degree (u : Multiset (ℕ × ℕ)) : ℕ := (u.map Prod.snd).sum

theorem charge_add (u v : Multiset (ℕ × ℕ)) : charge (u + v) = charge u + charge v := by
  unfold charge
  rw [map_add, Multiset.sum_add]

theorem degree_add (u v : Multiset (ℕ × ℕ)) : degree (u + v) = degree u + degree v := by
  unfold degree
  rw [map_add, Multiset.sum_add]

theorem charge_cons (e : ℕ × ℕ) (u : Multiset (ℕ × ℕ)) :
    charge (e ::ₘ u) = e.1 + charge u := by
  unfold charge
  rw [map_cons, sum_cons]

theorem degree_cons (e : ℕ × ℕ) (u : Multiset (ℕ × ℕ)) :
    degree (e ::ₘ u) = e.2 + degree u := by
  unfold degree
  rw [map_cons, sum_cons]

theorem charge_tags (s : Multiset (Shape (d+1))) :
    charge ((tags s).filter fun e => e.2 ≠ 0) = (positives s).sum 0 := by
  rw [tags, filter_map]
  exact tags_head_sum (positives s)

theorem degree_tags (s : Multiset (Shape (d+1))) :
    degree (tags s) = mass (tail s.sum) := by
  have he (u : Multiset (Shape d)) : (u.map mass).sum = mass u.sum := by
    induction u using Multiset.induction_on with
    | empty => simp [mass]
    | cons v u ih => rw [map_cons, sum_cons, ih, mass_cons]
  rw [← tail_sum, ← he (s.map tail)]
  exact congrArg Multiset.sum ((Multiset.map_map Prod.snd tag s).trans
    (Multiset.map_map mass tail s).symm)

theorem charge_filter_le (u : Multiset (ℕ × ℕ)) :
    charge (u.filter fun e => e.2 ≠ 0) ≤ charge u := by
  have h := congrArg charge (filter_add_not (fun e : ℕ × ℕ => e.2 ≠ 0) u)
  rw [charge_add] at h
  exact (Nat.le_add_right _ _).trans_eq h

theorem degree_filter (u : Multiset (ℕ × ℕ)) :
    degree (u.filter fun e => e.2 ≠ 0) = degree u := by
  induction u using Multiset.induction_on with
  | empty => rfl
  | cons e u ih =>
    by_cases hz : e.2 ≠ 0
    · rw [filter_cons_of_pos (p := fun w : ℕ × ℕ => w.2 ≠ 0) _ hz,
        degree_cons, degree_cons, ih]
    · rw [filter_cons_of_neg (p := fun w : ℕ × ℕ => w.2 ≠ 0) _ hz, degree_cons, ih,
        not_not.mp hz, zero_add]

theorem card_filter_le_degree (u : Multiset (ℕ × ℕ)) :
    (u.filter fun e => e.2 ≠ 0).card ≤ degree u := by
  induction u using Multiset.induction_on with
  | empty => exact le_rfl
  | cons e u ih =>
    rw [degree_cons]
    by_cases hz : e.2 ≠ 0
    · rw [filter_cons_of_pos (p := fun w : ℕ × ℕ => w.2 ≠ 0) _ hz, card_cons]
      omega
    · rw [filter_cons_of_neg (p := fun w : ℕ × ℕ => w.2 ≠ 0) _ hz]
      omega

theorem charge_shifted (k : ℕ) (u : Multiset (ℕ × ℕ)) :
    charge (shiftedTags k u) = charge u + k * u.card := by
  unfold shiftedTags
  induction u using Multiset.induction_on with
  | empty => simp [charge]
  | cons e u ih =>
    rw [map_cons, charge_cons, charge_cons, ih, card_cons, Nat.mul_succ]
    change e.1 + k + (charge u + k * u.card) = _
    omega

theorem degree_shifted (k : ℕ) (u : Multiset (ℕ × ℕ)) :
    degree (shiftedTags k u) = degree u := by
  exact congrArg Multiset.sum
    (Multiset.map_map Prod.snd (fun e : ℕ × ℕ => (e.1 + k, e.2)) u)

theorem charge_shifted_filter (k : ℕ) (u : Multiset (ℕ × ℕ)) :
    charge ((shiftedTags k u).filter fun e => e.2 ≠ 0) ≤
      charge (u.filter fun e => e.2 ≠ 0) + k * degree u := by
  rw [shiftedTags, filter_map]
  change charge (shiftedTags k (u.filter fun e => e.2 ≠ 0)) ≤ _
  rw [charge_shifted]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left k (card_filter_le_degree u)) _

theorem move_properties (k : ℕ) (L : List ℕ) (u v : Multiset (ℕ × ℕ))
    (hk : L.length + v.card < k) :
    charge (move k L u v) ≤ charge (u.filter fun e => e.2 ≠ 0) + k * degree u + k * k ∧
    degree (move k L u v) = L.sum + degree u + degree v ∧
    ∀ e ∈ move k L u v, 1 ≤ e.1 ∧ 1 ≤ e.2 := by
  have hlen : (extrasList L v).length < k := by simpa [extrasList] using hk
  refine ⟨?_, ?_, ?_⟩
  · have hlo : charge ((lowTags (extrasList L v)).filter fun e => e.2 ≠ 0) ≤ k * k :=
      (charge_filter_le _).trans ((low_cost _).trans (Nat.mul_le_mul hlen.le hlen))
    have hhi := charge_shifted_filter k u
    rw [move, filter_add, charge_add]
    exact (Nat.add_le_add hlo hhi).trans_eq (Nat.add_comm _ _)
  · rw [move, degree_filter, degree_add, degree_shifted]
    have he : degree (lowTags (extrasList L v)) = L.sum + degree v := by
      rw [degree, low_degree, extrasList, List.sum_append, Multiset.sum_toList, degree]
    rw [he]
    omega
  · intro e he
    obtain ⟨hm, hn⟩ := mem_filter.mp he
    refine ⟨?_, Nat.pos_of_ne_zero hn⟩
    rcases mem_add.mp hm with hl | hs
    · exact (low_mem hl).1
    · obtain ⟨w, _, rfl⟩ := mem_map.mp hs
      change 1 ≤ w.1 + k
      omega

end FixedRank.Allocation

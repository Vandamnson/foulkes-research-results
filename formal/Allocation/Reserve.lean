import Allocation.Detach
import Allocation.LinearPair

/-! Reserve a complete factor of degree at least two. A large tag can
be detached directly. A repeated linear tag gives a complete factor of
its entire multiplicity. Only distinct linear tags need the pair bound. -/
namespace FixedRank.Allocation
open Finset
noncomputable section
variable {d : ℕ} {u : Multiset (ℕ × ℕ)} {e : ℕ × ℕ}

theorem tagRects_replicate (e : ℕ × ℕ) {m : ℕ} (hm : 0 < m) :
    tagRects (Multiset.replicate m e) = {(m, e.2)} := by
  have he : (Multiset.replicate m e).toFinset = {e} := by
    ext x
    rw [Multiset.mem_toFinset, Multiset.mem_replicate, mem_singleton]
    exact and_iff_right hm.ne'
  rw [tagRects_sum, he, sum_singleton, Multiset.count_replicate_self]

theorem reserve_repeated (hc : 2 ≤ u.count e) (he : e.2 = 1) (t : Shape d) :
    ∃ v, u = v + Multiset.replicate (u.count e) e ∧
      value (tagRects u) t = value ((1, u.count e) ::ₘ tagRects v) t := by
  let v := u.filter (fun x => x ≠ e)
  have hu : u = v + Multiset.replicate (u.count e) e := by
    rw [add_comm, ← Multiset.filter_eq']
    exact (Multiset.filter_add_not (fun x => x = e) u).symm
  have hd : Disjoint v.toFinset (Multiset.replicate (u.count e) e).toFinset := by
    refine disjoint_left.mpr fun x hx hy => ?_
    exact (Multiset.mem_filter.mp (Multiset.mem_toFinset.mp hx)).2
      (Multiset.eq_of_mem_replicate (Multiset.mem_toFinset.mp hy))
  have hr := (congrArg tagRects hu).trans (tagRects_add_disjoint hd)
  rw [tagRects_replicate e (m := u.count e) (by omega), he, add_comm, Multiset.singleton_add] at hr
  exact ⟨v, hu, by rw [hr, value_linear]⟩

theorem tagRects_distinct_linear (hn : u.Nodup) (hl : ∀ e ∈ u, e.2 = 1) :
    tagRects u = Multiset.replicate u.card (1,1) := by
  induction u using Multiset.induction_on with
  | empty => simp
  | cons e u ih =>
    obtain ⟨hne, hnu⟩ := Multiset.nodup_cons.mp hn
    have he := hl e (Multiset.mem_cons_self _ _)
    have hr := ih hnu (fun f hf => hl f (Multiset.mem_cons_of_mem hf))
    rw [tagRects_cons_new hne, he, hr, Multiset.card_cons, Multiset.replicate_succ]

private theorem two_entries (hc : 2 ≤ u.card) :
    ∃ e f v, u = e ::ₘ f ::ₘ v := by
  obtain ⟨e, he⟩ := Multiset.card_pos_iff_exists_mem.mp (show 0 < u.card by omega)
  obtain ⟨s, rfl⟩ := Multiset.exists_cons_of_mem he
  rw [Multiset.card_cons] at hc
  obtain ⟨f, hf⟩ := Multiset.card_pos_iff_exists_mem.mp (show 0 < s.card by omega)
  obtain ⟨v, rfl⟩ := Multiset.exists_cons_of_mem hf
  exact ⟨e, f, v, rfl⟩

theorem reserve (u : Multiset (ℕ × ℕ)) (hu : ∀ e ∈ u, 1 ≤ e.2)
    (hs : 2 ≤ u.card ∨ ∃ e ∈ u, 2 ≤ e.2) {t : Shape d}
    (ht : Antitone t) (h2 : 2 ≤ t 0) :
    ∃ (v w : Multiset (ℕ × ℕ)) (j : ℕ), u = v + w ∧ 2 ≤ j ∧
      (w.card ≤ 2 ∨ ∃ e, w = Multiset.replicate j e ∧ e.2 = 1) ∧
      (w.map Prod.snd).sum = j ∧
      value (tagRects u) t ≤ ((u.card + 1 : ℕ) : ℤ)^2 * value ((1,j) ::ₘ tagRects v) t := by
  have scale (r : Multiset (ℕ × ℕ)) :
      value r t ≤ ((u.card + 1 : ℕ) : ℤ)^2 * value r t :=
    le_mul_of_one_le_left (value_nonneg r ht) (one_le_pow₀ (by omega))
  by_cases hbig : ∃ e ∈ u, 2 ≤ e.2
  · obtain ⟨e, he, hj⟩ := hbig
    obtain ⟨v, hv⟩ := Multiset.exists_cons_of_mem he
    refine ⟨v, {e}, e.2, ?_, hj, Or.inl (by simp), by simp, ?_⟩
    · rw [hv, add_comm, Multiset.singleton_add]
    · refine le_trans ?_ (scale _)
      rw [hv]
      simpa only [zero_add] using value_detach 0 e v ht
  have hl : ∀ e ∈ u, e.2 = 1 := by
    intro e he
    have hlo := hu e he
    have hhi : ¬2 ≤ e.2 := fun h => hbig ⟨e, he, h⟩
    omega
  by_cases hrep : ∃ e, 2 ≤ u.count e
  · obtain ⟨e, hc⟩ := hrep
    have he := hl e (Multiset.count_pos.mp (by omega))
    obtain ⟨v, hv, hr⟩ := reserve_repeated hc he t
    refine ⟨v, Multiset.replicate (u.count e) e, u.count e, hv, hc,
      Or.inr ⟨e, rfl, he⟩, ?_, hr.le.trans (scale _)⟩
    rw [Multiset.map_replicate, he, Multiset.sum_replicate]
    simp only [nsmul_eq_mul, Nat.cast_id, mul_one]
  have hn : u.Nodup := Multiset.nodup_iff_count_le_one.mpr fun e =>
    Nat.le_of_not_gt fun h => hrep ⟨e, h⟩
  obtain ⟨e, f, v, rfl⟩ := two_entries (hs.resolve_right hbig)
  have he := hl e (Multiset.mem_cons_self _ _)
  have hf := hl f (Multiset.mem_cons_of_mem (Multiset.mem_cons_self _ _))
  have hv := (Multiset.nodup_cons.mp (Multiset.nodup_cons.mp hn).2).2
  have hlv : ∀ x ∈ v, x.2 = 1 :=
    fun x hx => hl x (Multiset.mem_cons_of_mem (Multiset.mem_cons_of_mem hx))
  refine ⟨v, e ::ₘ f ::ₘ 0, 2, by rw [Multiset.add_cons,Multiset.add_cons,add_zero], le_rfl, Or.inl (by simp), ?_, ?_⟩
  · simp [he, hf]
  · rw [tagRects_distinct_linear hn hl, tagRects_distinct_linear hv hlv,
      Multiset.card_cons, Multiset.card_cons]
    exact (value_linear_pair v.card ht h2).trans
      (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (Nat.cast_nonneg _) (by omega) 2)
        (value_nonneg _ ht))

end
end FixedRank.Allocation

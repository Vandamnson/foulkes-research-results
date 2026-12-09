import Allocation.Detach
import Allocation.Extras

/-! Assign a different positive head to each extra factor. This keeps
equal transverse degrees separate, at a cost controlled by the length
of the list and independent of the degrees themselves. -/
namespace FixedRank.Allocation

def lowTags : List ℕ → Multiset (ℕ × ℕ)
  | [] => 0
  | j :: L => (L.length+1,j) ::ₘ lowTags L

@[simp] theorem lowTags_nil : lowTags [] = 0 := rfl

theorem lowTags_cons (j : ℕ) (L : List ℕ) :
    lowTags (j :: L) = (L.length+1,j) ::ₘ lowTags L := rfl

theorem low_mem {L : List ℕ} {e : ℕ × ℕ} (he : e ∈ lowTags L) :
    1 ≤ e.1 ∧ e.1 ≤ L.length ∧ e.2 ∈ L := by
  induction L with
  | nil => simp at he
  | cons j L ih =>
    rw [lowTags_cons,Multiset.mem_cons] at he
    rw [List.length_cons,List.mem_cons]
    rcases he with rfl | he
    · exact ⟨Nat.succ_pos _,le_rfl,Or.inl rfl⟩
    · obtain ⟨h₁,h₂,h₃⟩ := ih he
      exact ⟨h₁,h₂.trans (Nat.le_succ _),Or.inr h₃⟩

theorem tagRects_low (L : List ℕ) : tagRects (lowTags L) = singlesList L := by
  induction L with
  | nil => rw [lowTags_nil,tagRects_zero,singlesList_nil]
  | cons j L ih =>
    have hn : (L.length+1,j) ∉ lowTags L := by
      intro he
      exact (Nat.not_succ_le_self _) (low_mem he).2.1
    rw [lowTags_cons,tagRects_cons_new hn,ih,singlesList_cons]

theorem low_cost (L : List ℕ) :
    ((lowTags L).map Prod.fst).sum ≤ L.length * (L.length+1) := by
  induction L with
  | nil => simp
  | cons j L ih =>
    rw [lowTags_cons,Multiset.map_cons,Multiset.sum_cons,List.length_cons]
    change L.length+1 + ((lowTags L).map Prod.fst).sum ≤ (L.length+1)*(L.length+1+1)
    rw [Nat.succ_mul L.length (L.length+1+1),Nat.mul_succ L.length (L.length+1)]
    omega

theorem low_degree (L : List ℕ) : ((lowTags L).map Prod.snd).sum = L.sum := by
  induction L with
  | nil => simp
  | cons j L ih =>
    rw [lowTags_cons,Multiset.map_cons,Multiset.sum_cons,ih,List.sum_cons]

theorem low_disjoint (L : List ℕ) (u : Multiset (ℕ × ℕ)) {k : ℕ} (hk : L.length < k) :
    Disjoint (lowTags L).toFinset (u.map (fun e => (e.1+k,e.2))).toFinset := by
  refine Finset.disjoint_left.mpr fun e he hu => ?_
  obtain ⟨z,_,rfl⟩ := Multiset.mem_map.mp (Multiset.mem_toFinset.mp hu)
  have hle : z.1 + k ≤ L.length := (low_mem (Multiset.mem_toFinset.mp he)).2.1
  omega

end FixedRank.Allocation

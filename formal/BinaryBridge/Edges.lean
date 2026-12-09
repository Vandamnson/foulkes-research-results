import BinaryBridge.Path

/-! Pair every consumed unit of a path with a unit available from an earlier
position. The right endpoints encode the path in base d+1. -/
namespace FixedRank.BinaryBridge

def digits (B : ℕ) : List ℕ → ℕ
  | [] => 0
  | x::w => x + B * digits B w

theorem digits_inj {B : ℕ} {v w : List ℕ} (hv : ∀ x ∈ v, x < B) (hw : ∀ x ∈ w, x < B)
    (hl : v.length = w.length) (he : digits B v = digits B w) : v=w := by
  induction v generalizing w with
  | nil => simpa using hl.symm
  | cons x v ih =>
    cases w with
    | nil => simp at hl
    | cons y w =>
      have hx := hv x List.mem_cons_self
      have hy := hw y List.mem_cons_self
      rw [digits,digits] at he
      have he' := congrArg (fun k : ℕ => k%B) he
      simp only [Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt hx,Nat.mod_eq_of_lt hy] at he'
      subst y
      have ht := Nat.eq_of_mul_eq_mul_left (by omega : 0 < B) (Nat.add_left_cancel he)
      exact congrArg (x :: ·) (ih (fun z h => hv z (List.mem_cons_of_mem _ h))
        (fun z h => hw z (List.mem_cons_of_mem _ h)) (by simpa using hl) ht)

def cost (B : ℕ) (E : List (ℕ × ℕ)) : ℕ := (E.map (fun e => B^e.2)).sum

def links (p : List ℕ) (i : ℕ) := p.map (fun j => (j,i))

theorem links_count (p : List ℕ) (i j : ℕ) :
    ((links p i).map Prod.fst).count j = p.count j ∧
    ((links p i).map Prod.snd).count j = if j=i then p.length else 0 := by
  induction p with
  | nil => simp [links]
  | cons a p ih =>
    rw [show links (a::p) i = (a,i)::links p i from rfl]
    by_cases h : j=i
    · subst j; simp [List.count_cons,ih.1,ih.2]
    · simp [List.count_cons,ih.1,ih.2,h,Ne.symm h]

theorem cost_links (B i : ℕ) (p : List ℕ) : cost B (links p i) = p.length*B^i := by
  induction p with
  | nil => simp [cost,links]
  | cons x p ih =>
    rw [show links (x::p) i = (x,i)::links p i from rfl]
    change B^i + cost B (links p i) = (p.length+1)*B^i
    rw [ih,Nat.add_mul,one_mul,add_comm]

structure Edges (d i : ℕ) (w p : List ℕ) (E : List (ℕ × ℕ)) (U : List ℕ) : Prop where
  valid : ∀ e ∈ E, e.1 < e.2 ∧ e.2 < i+w.length
  free : ∀ x ∈ U, x < i+w.length
  size : E.length = w.sum
  total : ∀ j : ℕ, U.count j + (E.map Prod.fst).count j + (E.map Prod.snd).count j =
    p.count j + if i ≤ j ∧ j < i+w.length then d else 0
  encode : ∀ B : ℕ, cost B E = B^i * digits B w

theorem pair_path {d i : ℕ} {w p : List ℕ} (hp : ∀ x ∈ p, x < i)
    (hr : runs d p.length w) : ∃ E U, Edges d i w p E U := by
  induction w generalizing i p with
  | nil =>
    refine ⟨[],p,?_,?_,?_,?_,?_⟩
    · simp
    · simpa using hp
    · simp
    · intro j
      simp only [List.count_nil,List.map_nil,List.length_nil,add_zero]
      split <;> omega
    · simp [cost,digits]
  | cons x w ih =>
    rw [runs] at hr
    have hx : x ≤ p.length := by exact_mod_cast hr.2.1
    let q := p.drop x ++ List.replicate (d-x) i
    have hq : ∀ y ∈ q, y < i+1 := by
      intro y hy
      rcases List.mem_append.mp hy with h | h
      · exact Nat.lt_succ_of_lt (hp y (List.mem_of_mem_drop h))
      · have he := (List.mem_replicate.mp h).2
        omega
    have ht : runs d q.length w := by
      have he : (q.length:ℤ) = p.length+(d:ℤ)-2*x := by
        unfold q
        rw [List.length_append,List.length_drop,List.length_replicate]
        omega
      rw [he]
      exact hr.2.2
    obtain ⟨E,U,H⟩ := ih hq ht
    have hn : i+1+w.length = i+(x::w).length := by simp; omega
    have hl : (p.take x).length = x := by simp [hx]
    refine ⟨links (p.take x) i ++ E,U,?_,?_,?_,?_,?_⟩
    · intro e he
      rw [← hn]
      rcases List.mem_append.mp he with h | h
      · obtain ⟨j,hj,rfl⟩ := List.mem_map.mp h
        exact ⟨hp j (List.mem_of_mem_take hj),by simp; omega⟩
      · exact H.valid e h
    · rw [← hn]
      exact H.free
    · rw [List.length_append,links,List.length_map,hl,H.size,List.sum_cons]
    · intro j
      have he := H.total j
      have hcount : (p.take x).count j + (p.drop x).count j = p.count j := by
        rw [← List.count_append,List.take_append_drop]
      unfold q at he
      rw [List.count_append,List.count_replicate] at he
      obtain ⟨h1,h2⟩ := links_count (p.take x) i j
      rw [List.map_append,List.map_append,List.count_append,List.count_append,h1,h2,hl,← hn]
      by_cases hij : i=j
      · subst j
        simp only [beq_self_eq_true,ite_true] at he ⊢
        split_ifs at he ⊢ <;> omega
      · simp only [beq_eq_false_iff_ne.mpr hij, Bool.false_eq_true,ite_false] at he
        split_ifs at he ⊢ <;> omega
    · intro B
      have hsum : cost B (links (p.take x) i ++ E) = cost B (links (p.take x) i) + cost B E :=
        by rw [cost,List.map_append,List.sum_append]; rfl
      rw [hsum,cost_links,hl,H.encode,digits,pow_succ]
      ring

end FixedRank.BinaryBridge

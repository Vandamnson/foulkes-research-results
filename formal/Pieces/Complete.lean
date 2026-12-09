import Pieces.Divide
import Pieces.Combine
import Abundance.Target
import Quadratic.Proof
import Reduction.Boundary

/-! In fixed rank, a uniform positive lower bound on every relative
row length suffices for all degree ratios. In the intermediate range
we split the target into pieces, each with multiplicity above the
same upper bound for the entire source. -/
namespace FixedRank.Pieces

private theorem relative_row {a b L k : ℕ} (hk : 0 < k) (h : a*b ≤ k*L) :
    1 / (k : ℝ) * a * b ≤ (L : ℝ) := by
  rw [one_div, mul_assoc, inv_mul_le_iff₀ (Nat.cast_pos.mpr hk : 0 < (k : ℝ))]
  exact_mod_cast h

theorem interior_all_ratios (d : ℕ) (hd : 1 ≤ d) (K : ℕ) (hK : 0 < K) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → ∀ l : Shape (d+1),
      IsShape a b l → (∀ i, a*b ≤ K*l i) → coeff a b l ≤ coeff b a l := by
  let P := 3*(d+2)
  let T := (2*P+4) + 2*(d+2)^2
  have hT : T = (2*P+4) + 2*(d+2)^2 := rfl
  have hk : 0 < 4*K := Nat.mul_pos (by decide) hK
  have hδ : 0 < 1 / ((4*K : ℕ) : ℝ) := one_div_pos.mpr (Nat.cast_pos.mpr hk)
  obtain ⟨N,hN⟩ := Grouping.interior d T hd hδ
  obtain ⟨M,hM⟩ := Abundance.many d (3*T) P hd hδ
  refine ⟨N + M + 4*(d+2)*K + 2, ?_⟩
  intro a b ha hab l hl hint
  have ha1 : 1 ≤ a := by omega
  rcases hab.eq_or_lt with h | h
  · subst b
    exact le_rfl
  by_cases hquad : a*(a-1) ≤ b
  · exact Radial.Words.quadratic_compare hl ha1 (ha1.trans h.le) hquad
  rcases le_total b (T*a) with hb | hb
  · refine (hN a b (by omega) h hb l hl ?_).le
    intro i
    exact relative_row hk ((hint i).trans
      (Nat.mul_le_mul_right _ (Nat.le_mul_of_pos_left K (by decide : 0 < 4))))
  have hb2 : b ≤ a^2 := by
    rw [pow_two]
    exact (lt_of_not_ge hquad).le.trans (Nat.mul_le_mul_left a (Nat.sub_le _ _))
  have hsrc : (coeff a b l : ℝ) ≤ (a : ℝ)^(P*a) :=
    Abundance.source_cap hl (by omega) hb2
  have hbig : 4*(d+2)*K ≤ a := by omega
  obtain ⟨q,hq,c,v,hc,hv,hs⟩ := Pieces.split (d := d+1) (P := P) ha1 hbig hT hb hl hint
  have hparts (k : Fin q) :
      IsShape (c k) a (v k) ∧ (a : ℝ)^(P*a) < (coeff (c k) a (v k) : ℝ) := by
    obtain ⟨hshape,hlo,hhi,hrow⟩ := hs k
    have hshape' : IsShape a (c k) (v k) :=
      ⟨hshape.1, hshape.2.trans (Nat.mul_comm _ _)⟩
    exact ⟨hshape, hM a (c k) (by omega) hlo hhi (v k) hshape'
      (fun i => relative_row hk (hrow i))⟩
  have htarget := Pieces.combine hq c v (pow_nonneg (Nat.cast_nonneg a : (0 : ℝ) ≤ a) (P*a))
    hparts
  rw [hc, hv] at htarget
  exact_mod_cast hsrc.trans htarget.le

end FixedRank.Pieces

/-! Work at the exact length of a partition. After deleting all
trailing zeros, failure would force a positive last row of vanishing
relative size along a sequence below the quadratic threshold. -/
namespace FixedRank.Pieces

theorem schur_interior_all_ratios (d : ℕ) (hd : 1 ≤ d) (K : ℕ) (hK : 0 < K) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
      ∀ (S T : Finset (Shape (d+1))) (c e : Shape (d+1) → ℤ),
        SchurExpansion a b S c → SchurExpansion b a T e →
        ∀ l : Shape (d+1), IsShape a b l → (∀ i, a*b ≤ K*l i) → c l ≤ e l := by
  obtain ⟨N,hN⟩ := interior_all_ratios d hd K hK
  refine ⟨N,?_⟩
  intro a b ha hab S T c e hc he l hl hi
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hc hl, ← schur_extraction he hl']
  exact hN a b ha hab l hl hi

def edge (d : ℕ) : Prop :=
  ∀ n : ℕ, ∃ (a b : ℕ) (l : Shape (d+2)), n ≤ a ∧ a < b ∧ b < a*(a-1) ∧
    IsShape a b l ∧ 0 < l (Fin.last (d+2)) ∧ n*l (Fin.last (d+2)) < a*b ∧ ¬Compare a b l

theorem exact_of_no_edge {d : ℕ} (h : ¬edge d) : ExactLength (d+2) := by
  unfold edge at h
  obtain ⟨k,hk⟩ := not_forall.mp h
  obtain ⟨N,hN⟩ := interior_all_ratios (d+1) (by omega) (k+1) (by omega)
  refine ⟨N+k+1,?_⟩
  intro a b ha hab l hl hp
  rcases hab.eq_or_lt with he|hlt
  · subst b
    exact le_rfl
  by_cases hb : a*(a-1) ≤ b
  · exact Radial.Words.quadratic_compare hl (by omega) (by omega) hb
  by_cases hs : k*l (Fin.last (d+2)) < a*b
  · exact Classical.byContradiction fun hf => hk ⟨a,b,l,by omega,hlt,lt_of_not_ge hb,hl,hp,hs,hf⟩
  refine hN a b (by omega) hlt.le l hl fun i => ?_
  exact (le_of_not_gt hs).trans (Nat.mul_le_mul (Nat.le_succ k) (hl.1 (Fin.le_last i)))

theorem schur_iff_no_edge :
    (∀ rank : ℕ, 0 < rank → SchurAsymptotic rank) ↔ ∀ d : ℕ, ¬edge d := by
  constructor
  · intro h d he
    obtain ⟨N,hN⟩ := (schur_iff_compressed (d+3)).mp (h (d+3) (by omega))
    obtain ⟨a,b,l,ha,hab,_,hl,_,_,hf⟩ := he N
    exact hf (hN a b ha hab.le l hl)
  · intro h
    have hall : FixedRankFoulkes := by
      apply lengths_suffice
      intro r
      match r with
      | 0 =>
        obtain ⟨N,hN⟩ := rank_one
        exact ⟨N,fun a b ha hab l hl _ => hN a b ha hab l hl⟩
      | 1 =>
        obtain ⟨N,hN⟩ := rank_two
        exact ⟨N,fun a b ha hab l hl _ => hN a b ha hab l hl⟩
      | d+2 => exact exact_of_no_edge (h d)
    exact fun r hr => (schur_iff_compressed r).mpr (hall r hr)

end FixedRank.Pieces

/-! At the least failing rank all the previous finite exclusions and
the vanishing last-row condition can be imposed simultaneously. The
reduction of the larger degree is performed before invoking the
interior estimate, so the proportion uses the new total size. -/
namespace FixedRank.Pieces
open Sample

def frontier_edge (d : ℕ) : Prop :=
  ∀ n : ℕ, ∃ x : Sample d, n ≤ x.a ∧ Failing Unresolved x ∧
    0 < x.l (Fin.last (d+2)) ∧ n*x.l (Fin.last (d+2)) < x.a*x.b

theorem frontier_step {d : ℕ} (hprev : Asymptotic (d+2)) (h : ¬frontier_edge d) :
    Asymptotic (d+3) := by
  unfold frontier_edge at h
  obtain ⟨k,hk⟩ := not_forall.mp h
  obtain ⟨L,hL⟩ := hprev
  obtain ⟨N,hN⟩ := interior_all_ratios (d+1) (by omega) (k+1) (by omega)
  rw [rank_iff_no_escape, ← bounded_iff_no_escape]
  refine ⟨L+N+k+d+3,?_⟩
  intro x hx bad
  have hx' : d+3 ≤ x.a := by omega
  obtain ⟨y,he,hy⟩ := x.lower_degree ⟨⟨bad.1,x.bad_width bad hx'⟩,bad.2⟩ hx'
  have had := hy.1.1
  have hl := had.2.2.1
  have hab := had.2.1
  have hn : ¬ Compare y.a y.b y.l :=
    fun hc => hy.2 ((compare_iff_increment hab.le y.l).mp hc)
  have hp : 0 < y.l (Fin.last (d+2)) := by
    by_contra! hz
    have hz' := Nat.eq_zero_of_le_zero hz
    have hs : IsShape y.b y.a y.l := ⟨hl.1, hl.2.trans (Nat.mul_comm _ _)⟩
    apply hn
    unfold Compare
    rw [drop_last_coeff hl hz',drop_last_coeff hs hz']
    exact hL y.a y.b (by omega) hab.le (fun i => y.l i.castSucc)
      ⟨fun i j hij => hl.1 (Fin.castSucc_le_castSucc_iff.mpr hij),by
        have hm := hl.2
        rw [Fin.sum_univ_castSucc,hz',Nat.add_zero] at hm
        exact hm⟩
  have hq : y.b < y.a*(y.a-1) := by
    by_contra! hq
    exact hn (Radial.Words.quadratic_compare hl (by omega) (by omega) hq)
  have hu : Failing Unresolved y := by
    have h₁ : Failing (@Remaining d) = Failing (@Outstanding d) :=
      failing_restriction (P:=@Remaining d) (fun _ h0 => h0.1.1)
    have h₂ : Failing (@Outstanding d) = Failing (@Unresolved d) :=
      failing_beyond (P:=@Outstanding d) (fun _ h0 => ⟨h0.1.1,h0.2⟩)
    rw [← h₂, ← h₁]
    exact ⟨⟨hy.1,hq,by omega⟩,hy.2⟩
  apply hk
  refine ⟨y,by omega,hu,hp,?_⟩
  by_contra! hlarge
  refine hn (hN y.a y.b (by omega) hab.le y.l hl fun i => ?_)
  exact hlarge.trans (Nat.mul_le_mul (Nat.le_succ k) (hl.1 (Fin.le_last i)))

theorem schur_iff_no_frontier_edge :
    (∀ rank : ℕ, 0 < rank → SchurAsymptotic rank) ↔ ∀ d : ℕ, ¬frontier_edge d := by
  constructor
  · intro hall d he
    obtain ⟨N,hN⟩ := (schur_iff_compressed (d+3)).mp (hall (d+3) (by omega))
    obtain ⟨x,ha,hx,_⟩ := he N
    have had : x.Admissible := hx.1.1.1.1.1
    exact hx.2 ((compare_iff_increment had.2.1.le x.l).mp
      (hN x.a x.b ha had.2.1.le x.l had.2.2.1))
  · intro h
    have aux : ∀ d : ℕ, Asymptotic (d+2) := by
      intro d
      induction d with
      | zero => exact rank_two
      | succ d ih => exact frontier_step ih (h d)
    intro r hr
    apply (schur_iff_compressed r).mpr
    match r with
    | 0 => omega
    | 1 => exact rank_one
    | d+2 => exact aux d

end FixedRank.Pieces

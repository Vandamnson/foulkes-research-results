import TripleChart.Coordinates

/-! Moving the third anchor leaves only one factor depending on t.
Its degree falls below the tested coefficient. -/
namespace FixedRank.TripleChart
open TripleCode Finset
noncomputable section
variable {ι : Type} [Fintype ι] {L : ℕ}

theorem detects_pow {j m : ℕ} (h : j < m) (a b : ℂ) :
    Detects m (fun t => a * (t - b)^j) 0 := by
  have hd : Detects m (fun t => (t - b)^j) 0 := by
    refine ⟨(Polynomial.X - Polynomial.C b)^j,fun t => by simp,?_⟩
    apply Polynomial.coeff_eq_zero_of_natDegree_lt
    simpa using h
  simpa only [mul_zero] using hd.mul_left a

omit [Fintype ι] in
theorem coord_const {i : Pos ι} (ho : Outer i) (hne : i ≠ C) (y : ι → ℂ) (t : ℂ) :
    coord y t i = coord y 0 i := by
  rcases split_outer ho with h|⟨z,rfl⟩
  · exact (hne h).elim
  · rfl

theorem moved {σ : Equiv.Perm (Pos ι)} (hp : Pair σ) (hc : σ C ≠ C)
    (p q : ι → ℕ) (hq : ∀ z, q z < Fintype.card ι) (x y : ι → ℂ) :
    Detects (Fintype.card ι) (differences σ p q x y) 0 := by
  classical
  obtain ⟨i,hi⟩ := σ.surjective C
  have ho : Outer i := by
    constructor
    · intro he
      rw [he] at hi
      rcases hp with ⟨ha,_⟩|⟨ha,_⟩ <;> rw [ha] at hi <;> cases hi
    · intro he
      rw [he] at hi
      rcases hp with ⟨_,hb⟩|⟨_,hb⟩ <;> rw [hb] at hi <;> cases hi
  obtain he|⟨z,rfl⟩ := split_outer ho
  · exact (hc (he ▸ hi)).elim
  have ht (t : ℂ) := coord_const (hp.outer (i:=C) ⟨by simp [C,A],by simp [C,B]⟩) hc y t
  let X (w : ι) := (coord x 0 (σ (W w)) - coord x 0 (σ C)) ^ p w
  let G (t : ℂ) (w : ι) := X w * (coord y t (σ (W w)) - coord y t (σ C)) ^ q w
  let R := ∏ w ∈ univ.erase z, G 0 w
  have hR (t : ℂ) : ∏ w ∈ univ.erase z, G t w = R := by
    apply prod_congr rfl
    intro w hw
    have hne : σ (W w) ≠ C := fun h => (mem_erase.mp hw).1
      (Sum.inr.inj (σ.injective (h.trans hi.symm)))
    have he := coord_const (hp.outer (i:=W w) ⟨by simp [W,A],by simp [W,B]⟩) hne y t
    simp only [G,he,ht t]
  have he : differences σ p q x y = fun t => (X z * R) * (t - coord y 0 (σ C)) ^ q z := by
    funext t
    change ∏ w, G t w = _
    rw [← mul_prod_erase _ _ (mem_univ z),hR]
    unfold G
    rw [hi,ht t,show coord y t C = t by rfl]
    ring
  rw [he]
  exact detects_pow (hq z) _ _

theorem discarded (h : 10 ≤ L) (e : Code L) {σ : Equiv.Perm (Pos (Cells L))}
    (hs : ¬Good σ) (x y : Cells L → ℂ) :
    Detects (Fintype.card (Cells L)) (fun t => form e (chart x y t ∘ σ)) 0 := by
  by_cases hp : Pair σ
  · obtain ⟨p,q,hpq,_,he⟩ := pair_form e hp
    simp only [he]
    apply moved hp (fun hc => hs ⟨hp,hc⟩)
    intro z
    rcases hpq with ⟨_,rfl⟩|⟨_,rfl⟩
    · exact (right_le e z).trans_lt (labels_small h)
    · exact (left_le z).trans_lt (labels_small h)
  · simp only [lost h e hp]
    exact detects_const (lt_of_le_of_lt (Nat.zero_le _) (labels_small h)) 0

end
end FixedRank.TripleChart

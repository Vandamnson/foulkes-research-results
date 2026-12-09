import TripleChart.Frame
import TripleCode.Detector

/-! On the chosen chart the first two distinguished positions have
zero first coordinate. All other positions carry a positive padding. -/
namespace FixedRank.TripleChart
open TripleCode Finset
noncomputable section
variable {ι : Type} {L : ℕ}

def Pair (σ : Equiv.Perm (Pos ι)) : Prop :=
  (σ A = A ∧ σ B = B) ∨ (σ A = B ∧ σ B = A)

def Good (σ : Equiv.Perm (Pos ι)) : Prop := Pair σ ∧ σ C = C

def Outer (i : Pos ι) : Prop := i ≠ A ∧ i ≠ B

theorem split_outer {i : Pos ι} (h : Outer i) : i = C ∨ ∃ z, i = W z := by
  rcases i with i|z
  · fin_cases i
    · exact (h.1 rfl).elim
    · exact (h.2 rfl).elim
    · exact .inl rfl
  · exact .inr ⟨z,rfl⟩

theorem Pair.outer {σ : Equiv.Perm (Pos ι)} (h : Pair σ) {i : Pos ι} (hi : Outer i) :
    Outer (σ i) := by
  have hA : σ i ≠ σ A := σ.injective.ne hi.1
  have hB : σ i ≠ σ B := σ.injective.ne hi.2
  rcases h with ⟨a,b⟩|⟨a,b⟩
  · exact ⟨a ▸ hA,b ▸ hB⟩
  · exact ⟨b ▸ hB,a ▸ hA⟩

theorem no_pair {σ : Equiv.Perm (Pos ι)} (h : ¬Pair σ) :
    ∃ i, Outer i ∧ (σ i = A ∨ σ i = B) := by
  have help (v : Pos ι) (hv : v = A ∨ v = B)
      (hn : ¬∃ i, Outer i ∧ (σ i = A ∨ σ i = B)) : σ A = v ∨ σ B = v := by
    obtain ⟨i,rfl⟩ := σ.surjective v
    by_cases ha : i = A
    · exact .inl (congrArg σ ha.symm)
    by_cases hb : i = B
    · exact .inr (congrArg σ hb.symm)
    exact (hn ⟨i,⟨ha,hb⟩,hv⟩).elim
  by_contra hn
  apply h
  rcases help A (.inl rfl) hn with ha|ha <;> rcases help B (.inr rfl) hn with hb|hb
  · exact (show (A : Pos ι) ≠ B by simp [A,B]) (ha.symm.trans hb) |>.elim
  · exact .inl ⟨ha,hb⟩
  · exact .inr ⟨hb,ha⟩
  · exact (show (A : Pos ι) ≠ B by simp [A,B]) (ha.symm.trans hb) |>.elim

theorem lost (h : 10 ≤ L) (e : Code L) {σ : Equiv.Perm (Pos (Cells L))}
    (hs : ¬ Pair σ) (x y : Cells L → ℂ) (t : ℂ) :
    form e (chart x y t ∘ σ) = 0 := by
  obtain ⟨i,hi,hi'⟩ := no_pair hs
  have hz : (chart x y t ∘ σ) i 0 = 0 := by
    rcases hi' with he|he <;> rw [Function.comp_apply,he] <;> rfl
  rcases split_outer hi with rfl|⟨z,rfl⟩
  · have hp : 0 < mass L := by unfold mass; positivity
    rw [form,hz,zero_pow hp.ne',zero_mul]
  · apply mul_eq_zero_of_right
    apply prod_eq_zero (mem_univ z)
    rw [piece,hz,zero_pow (pad_pos h e z).ne',zero_mul,zero_mul,zero_mul]

theorem Good.free [Fintype ι] {σ : Equiv.Perm (Pos ι)} (hs : Good σ) :
    ∃ π : Equiv.Perm ι, ∀ z, σ (W z) = W (π z) := by
  have hf (z : ι) : ∃ w, σ (W z) = W w := by
    rcases split_outer (hs.1.outer (i:=W z) ⟨by simp [W,A],by simp [W,B]⟩) with hc|h
    · have he := σ.injective (hc.trans hs.2.symm)
      cases he
    · exact h
  choose f hf using hf
  have hinj : Function.Injective f := by
    intro z w he
    exact Sum.inr.inj (σ.injective (by rw [hf,hf,he] : σ (W z) = σ (W w)))
  exact ⟨Equiv.ofBijective f (Finite.injective_iff_bijective.mp hinj),hf⟩

end
end FixedRank.TripleChart

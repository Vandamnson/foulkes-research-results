import FixedRank.EvenRound
import FixedRank.Coefficients

/-! A central integer point for fixed-comparable.tex §8. The interlacing
conditions and complementary slackness are inputs from the real minimum.
The skew shape is filled with the row index in each row. The weakly
decreasing even row sizes ensure the lattice reading condition. -/

namespace FixedRank
open Finset
noncomputable section
variable {n : ℕ}
abbrev ExponentReal (n : ℕ) := Fin (n+1) → ℝ

def stripBound (τ : Shape n) (i : Fin (n+1)) : ℕ :=
  τ i - (Fin.snoc τ 0 : Shape (n+1)) i.succ

def stripAfter (τ : Shape n) (g : ExponentReal n) : Shape n :=
  fun i => τ i - ⌊g i⌋₊

theorem strip_le (τ : Shape n) (i : Fin (n+1)) : stripBound τ i ≤ τ i :=
  Nat.sub_le _ _

theorem strip_after_antitone (τ : Shape n) (g : ExponentReal n)
    (hb : ∀ i, g i ≤ (stripBound τ i : ℝ)) (ht : Antitone τ) :
    Antitone (stripAfter τ g) := by
  intro i j hij
  rcases hij.eq_or_lt with rfl|h
  · exact le_rfl
  have hh : i.val < j.val := h
  let k : Fin (n+1) := ⟨i.val+1,by omega⟩
  have he : i.succ = k.castSucc := Fin.ext rfl
  have hle : τ j ≤ τ k := ht (Fin.le_def.mpr (by unfold k; simp; omega))
  have hc : ⌊g i⌋₊ ≤ stripBound τ i := Nat.floor_le_of_le (hb i)
  unfold stripBound at hc
  rw [he,Fin.snoc_castSucc] at hc
  have hki : τ k ≤ τ i := ht (Fin.le_def.mpr (by unfold k; simp))
  unfold stripAfter
  omega

theorem strip_after_near (τ : Shape n) (g : ExponentReal n)
    (hg : ∀ i, 0 ≤ g i) (hb : ∀ i, g i ≤ (stripBound τ i : ℝ)) (i : Fin (n+1)) :
    (τ i : ℝ) - g i ≤ stripAfter τ g i ∧
    (stripAfter τ g i : ℝ) ≤ (τ i : ℝ) - g i + 1 := by
  have hc := (Nat.floor_le_of_le (hb i)).trans (strip_le τ i)
  unfold stripAfter
  rw [Nat.cast_sub hc]
  constructor <;> linarith only [Nat.floor_le (hg i),Nat.lt_floor_add_one (g i)]

/-- Price loss in the two separated alphabets. -/
def priceLoss (τ : Shape n) (h : ℝ) (v : ExponentReal n) (g' t' : Shape n) :=
  ∑ i, ((stripBound τ i : ℝ) * max (h - v i) 0 - (h - v i) * g' i +
    (v i - h/2) * t' i)

theorem price_zero (τ : Shape n) (h : ℝ) (v g t : ExponentReal n) (t' : Shape n)
    (hlo : ∀ i, h < v i → g i = 0)
    (hhi : ∀ i, v i < h → g i = (stripBound τ i : ℝ))
    (hact : ∀ i, t i ≠ 0 → h = 2 * v i)
    (hsupp : ∀ i, t i = 0 → t' i = 0) :
    priceLoss τ h v (fun i => ⌊g i⌋₊) t' = 0 := by
  apply sum_eq_zero
  intro i _
  have hq : (v i - h/2) * t' i = 0 := by
    by_cases hz : t i = 0
    · simp [hsupp i hz]
    · rw [hact i hz]; ring
  rw [hq,add_zero]
  rcases lt_trichotomy h (v i) with hl|he|hh
  · simp [hlo i hl, max_eq_right (sub_nonpos.mpr hl.le)]
  · simp [he]
  · simp only [max_eq_left (sub_nonneg.mpr hh.le),hhi i hh,Nat.floor_natCast]
    ring

end
end FixedRank

namespace FixedRank
open Finset
variable {n ℓ : ℕ}

/-- Given the real saddle data, select integer strip and quadratic sizes
on the same face of the price constraints. All errors are explicit. -/
theorem central_integer_point (τ : Shape n) (h B μ : ℝ) (v g : ExponentReal n)
    (hτ : Antitone τ) (hg : ∀ i, 0 ≤ g i)
    (hb : ∀ i, g i ≤ (stripBound τ i : ℝ))
    (hlo : ∀ i, h < v i → g i = 0)
    (hhi : ∀ i, v i < h → g i = (stripBound τ i : ℝ))
    (hB : 0 ≤ B) (hη : Antitone (fun i => (τ i : ℝ) - g i))
    (hact : ∀ i, B < (τ i : ℝ) - g i → h = 2 * v i)
    (hμ : μ = ℓ - (∑ i, g i) - (∑ i, max ((τ i : ℝ) - g i - B) 0) / 2)
    (hp : 0 < μ) :
    ∃ (t' β : Shape n) (m j k : ℕ),
      (∀ i, ⌊g i⌋₊ ≤ stripBound τ i) ∧
      Antitone (stripAfter τ g) ∧ Antitone t' ∧ (∀ i, Even (t' i)) ∧
      Antitone β ∧ (∀ i, β i + t' i = stripAfter τ g i) ∧
      m = ∑ i, ⌊g i⌋₊ ∧ 2*j = ∑ i, t' i ∧ m+j+k = ℓ ∧ 0 < k ∧
      priceLoss τ h v (fun i => ⌊g i⌋₊) t' = 0 ∧
      μ ≤ (k : ℝ) ∧ (k : ℝ) - μ ≤ ((n+1 : ℕ) : ℝ) + 3*((n+1 : ℕ) : ℝ)^2 / 2 ∧
      ∀ i, 0 ≤ (β i : ℝ) - min ((τ i : ℝ) - g i) B ∧
        (β i : ℝ) - min ((τ i : ℝ) - g i) B ≤ 1 + 3*((n+1 : ℕ) : ℝ) := by
  let η := fun i => (τ i : ℝ) - g i
  let t := fun i => max (η i - B) 0
  have ha := strip_after_antitone τ g hb hτ
  obtain ⟨t',ht',he,hle,hβ,hd,hz,hclose⟩ := central_quadratic n (stripAfter τ g) η B
    hB ha hη (strip_after_near τ g hg hb)
  obtain ⟨m,j,k,hm,hj,hk,hkpos,hklo,hkhi⟩ := central_counts g t t' hg he hd μ hμ hp
  refine ⟨t',fun i => stripAfter τ g i - t' i,m,j,k,
    fun i => Nat.floor_le_of_le (hb i),ha,ht',he,hβ,fun i => Nat.sub_add_cancel (hle i),
    hm,hj,hk,hkpos,?_,hklo,hkhi,hclose⟩
  apply price_zero τ h v g t t' hlo hhi
  · intro i hi
    apply hact i
    exact lt_of_not_ge (fun hle => hi (max_eq_right (sub_nonpos.mpr hle)))
  · intro i hi
    apply hz i
    exact sub_nonpos.mp ((le_max_left (η i - B) 0).trans_eq hi)

end FixedRank

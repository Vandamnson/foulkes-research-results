import BinaryLoss.Data
import BinaryLoss.Cost

namespace FixedRank.BinaryLoss
open OrderedCount
variable {a b B h d r j T J : ℕ} {ε : ℝ}

theorem slack (he : 0 < ε) (hT : (J:ℝ)+13 ≤ ε*T) {u v : ℕ} (hu : T*u ≤ v) :
    (↑((J+13)*u):ℝ) ≤ ε*((v:ℝ)+1) := by
  have hv : (T:ℝ)*u ≤ v := by exact_mod_cast hu
  push_cast
  calc
    _ ≤ ε*T*u := mul_le_mul_of_nonneg_right hT (by positivity)
    _ = ε*(T*u) := by ring
    _ ≤ ε*((v:ℝ)+1) := mul_le_mul_of_nonneg_left (by linarith) he.le

theorem controlled (he : 0 < ε) (hT : (J:ℝ)+13 ≤ ε*T)
    (ha : 17 ≤ a) (ha' : 3 ≤ ε^3*a) (hb : b ≤ a^2)
    (hB : B ≤ b) (hgap : b ≤ B+J*a) (hr : r ≤ a*b) (hbig : (T+J+50)*a^2 ≤ r)
    {l : Shape 2} (hl : IsShape B a l) (hz : l 2 = 0) (hnear : r ≤ l 1 + J*a^2) :
    (binaryCount a b r : ℝ) ≤ Real.exp (50*ε*a) * (coeff B a l : ℝ) := by
  obtain ⟨h,d,s,j,ha16,hh,hd,h36,hs,hj,hk,hTj,hTd,hbd⟩ :=
    parameters ha hb hB hgap hr hbig hl hnear
  have hc := binary_compare ha16 hh hd h36 hB hl hz hs hj hk
  have hX : b+a+1 ≤ 3*a^2 := by
    have : a ≤ a^2 := by nlinarith
    omega
  have hg : (↑(b+a+1):ℝ) ≤ ↑(d+1) + ε*((d:ℝ)+1) := by
    refine le_trans (Nat.cast_le.mpr hbd) ?_
    rw [Nat.cast_add]
    exact add_le_add_right (slack he hT hTd) _
  have hw : (↑(j+h):ℝ) ≤ ↑(j+1)+(a:ℝ) := by exact_mod_cast (show j+h ≤ j+1+a by omega)
  refine bound (a:=a) (h:=h) (m:=(J+13)*a^2) (X:=↑(b+a+1)) (Y:=↑(d+1)) (Z:=↑(j+1))
    (W:=↑(j+h)) he (by omega) ha' (by positivity) (by exact_mod_cast hX)
    (by positivity) (by positivity) (by positivity) ?_ hw ?_ ?_ ?_
  · simpa only [Nat.cast_add,Nat.cast_one] using hg
  · simpa only [Nat.cast_add,Nat.cast_one] using slack he hT hTj
  · exact_mod_cast Extraction.coeff_nonneg hl
  · exact_mod_cast hc

theorem uniform (J : ℕ) {δ : ℝ} (hδ : 0 < δ) :
    ∃ N C : ℕ, ∀ a b B r : ℕ, N ≤ a → b ≤ a^2 → B ≤ b → b ≤ B+J*a →
    r ≤ a*b → C*a^2 ≤ r → ∀ l : Shape 2, IsShape B a l → l 2 = 0 →
    r ≤ l 1 + J*a^2 →
    (binaryCount a b r : ℝ) ≤ Real.exp (δ*a) * (coeff B a l : ℝ) := by
  let ε := δ/50
  have he : 0 < ε := by unfold ε; positivity
  obtain ⟨T,hT⟩ := exists_nat_gt (((J:ℝ)+13)/ε)
  obtain ⟨N,hN⟩ := exists_nat_gt (3/ε^3)
  refine ⟨max 17 N,T+J+50,?_⟩
  intro a b B r ha hb hB hg hr hbig l hl hz hn
  obtain ⟨ha17,haN⟩ := max_le_iff.mp ha
  have ht := (div_lt_iff₀' he).mp hT
  have ht' : 3 ≤ ε^3*a :=
    ((div_lt_iff₀' (by positivity : 0 < ε^3)).mp (hN.trans_le (Nat.cast_le.mpr haN))).le
  have h := controlled he ht.le ha17 ht' hb hB hg hr hbig hl hz hn
  rwa [show 50*ε = δ by unfold ε; ring] at h

end FixedRank.BinaryLoss

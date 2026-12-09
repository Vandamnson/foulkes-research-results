import EdgeOrdinary.Scalar
import EdgeOrdinary.Phase

namespace FixedRank.EdgeOrdinary
open EdgeNormal EdgeError EdgeTransfer EdgeWall Variation
noncomputable section

def realPart (a : ℕ) (z q t : ℝ) (ψ : Fin 3 → ℝ) :=
  Real.exp (-quad a z q t (ψ 0) (ψ 1) (ψ 2)/2)

theorem local_bound {a b : ℕ} (ha : 1 ≤ a) (hab : b ≤ 2*a)
    {C K η q t E G m : ℝ} (hC : 0 < C) (hK : 0 ≤ K) (hη : 0 < η)
    (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 ≤ t) (htq : t ≤ q)
    (he : 0 ≤ E) (he1 : E ≤ 1) (hg : |G| ≤ E^2)
    (hs : 4*(54*C) ≤ η^2*Real.sqrt a) (hs' : 1 ≤ η*Real.sqrt a)
    (hw : 1 ≤ η*(a*Real.sqrt a)*(1-q)) (ψ : Fin 3 → ℝ) {J M : ℂ}
    (hj : ‖J‖ ≤ E^2) (hm : ‖M‖ ≤ 1)
    (hjg : ‖J-(G:ℂ)‖ ≤ C*((a:ℝ)+1)*(distance a (ψ 0) (ψ 1) (ψ 2))^3)
    (hmm : ‖M-(m:ℂ)‖ ≤ K*size b ψ) :
    ‖J*roots q t (ψ 1) (ψ 2)*M - ((G*base q t*m:ℝ):ℂ)‖ ≤
      (25+6*K)*η*(1-q)*(poly (Real.sqrt a*ψ 0) (a*Real.sqrt a*ψ 1)
        (Real.sqrt a*ψ 2))^3*E := by
  let x := Real.sqrt a*ψ 0
  let y := (a:ℝ)*Real.sqrt a*ψ 1
  let w := Real.sqrt a*ψ 2
  let P := poly x y w
  have ha1 : (1:ℝ) ≤ a := by exact_mod_cast ha
  have ha0 := zero_lt_one.trans_le ha1
  have hq0 := sub_nonneg.mpr hq1
  obtain ⟨hp,_,hr⟩ := basic x y w
  let d := distance a (ψ 0) (ψ 1) (ψ 2)
  have hd : 0 ≤ d := by unfold d distance; positivity
  have hr' : Real.sqrt a*d ≤ 3*P := by
    refine le_trans (le_of_eq ?_) hr
    unfold d distance x y w
    simp only [abs_mul, abs_of_nonneg (Real.sqrt_nonneg _),abs_of_pos ha0]
    ring
  have hd' : d ≤ η*(3*P) := by
    refine (le_mul_of_one_le_left hd hs').trans ?_
    rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left hr' hη.le
  have hy : |ψ 1| ≤ η*(1-q)*(3*P) := by
    have hy' : (a:ℝ)*Real.sqrt a*|ψ 1| ≤ 3*P := by
      have h : |y| ≤ 3*P := by linarith only [hr,abs_nonneg x,abs_nonneg w]
      rwa [show (a:ℝ)*Real.sqrt a*|ψ 1| = |y| by unfold y; rw [abs_mul,abs_of_pos (by positivity : 0 < (a:ℝ)*Real.sqrt a)]] 
    refine (le_mul_of_one_le_left (abs_nonneg _) hw).trans ?_
    exact (le_of_eq (by ring : η*(a*Real.sqrt a)*(1-q)*|ψ 1| =
      η*(1-q)*(a*Real.sqrt a*|ψ 1|))).trans (mul_le_mul_of_nonneg_left hy' (by positivity))
  have hb : |base q t| ≤ 1-q := by
    have h1 := sub_nonneg.mpr (htq.trans hq1)
    have h2 := sub_nonneg.mpr ((div_le_one hq).mpr htq)
    unfold base
    rw [abs_of_nonneg (by positivity)]
    exact (mul_le_of_le_one_right (mul_nonneg hq0 h1) (sub_le_self _ (div_nonneg ht hq.le))).trans
      (mul_le_of_le_one_right hq0 (sub_le_self _ ht))
  refine product hq0 he he1 hp hη hK hb hj hg hm
    (approx ha1 hC hd hp he hη (norm_nonneg _) hr' hjg ?_ hs) ?_ ?_
  · refine (norm_sub_le _ _).trans ?_
    rw [Complex.norm_real,Real.norm_eq_abs,two_mul]
    exact add_le_add hj hg
  · refine (roots_estimate hq hq1 ht htq (ψ 1) (ψ 2)).1.trans ?_
    have hlow : |ψ 1|+|ψ 2| ≤ d := by
      unfold d distance
      linarith only [abs_nonneg (ψ 0),le_mul_of_one_le_left (abs_nonneg (ψ 1)) ha1]
    linarith only [hy,mul_le_mul_of_nonneg_left (hlow.trans hd') hq0]
  · have hsize : size b ψ ≤ 2*d := by
      have hb' : (b:ℝ) ≤ 2*(a:ℝ) := by exact_mod_cast hab
      unfold size d distance
      linarith only [mul_le_mul_of_nonneg_right hb' (abs_nonneg (ψ 1)),abs_nonneg (ψ 0),abs_nonneg (ψ 2)]
    refine hmm.trans ?_
    linarith only [mul_le_mul_of_nonneg_left hsize hK,mul_le_mul_of_nonneg_left hd' hK]

end
end FixedRank.EdgeOrdinary

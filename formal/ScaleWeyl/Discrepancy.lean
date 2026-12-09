import ScaleWeyl.Control
import ScaleWeyl.Centered
import ScaleWeyl.Factors
import ScaleWeyl.Product

namespace FixedRank.ScaleWeyl
open Tilt Extraction EdgeOrdinary
noncomputable section

theorem discrepancy {ε K κ δ : ℝ} (he : 0 < ε) (hκ : 0 < κ) (hδ : 0 < δ) :
    ∃ η : ℝ, 0 < η ∧ η ≤ 1 ∧ ∃ N : ℕ, ∀ a : ℕ, N ≤ a →
    ∀ (z : ℝ) (x : Fin 3 → ℝ), Control a ε K κ z x →
    ∀ h : ℝ, 0 ≤ h → ∀ F M V R S : (Fin 3 → ℝ) → ℂ,
    Continuous F → Continuous (fun ψ => F ψ*M ψ) → Continuous V →
    (∀ ψ, ‖M ψ‖ ≤ η) →
    (∀ ψ, F ψ = centeredProduct a z x ψ * R ψ * factor (x 1) (x 2) (ψ 1) (ψ 2)) →
    (∀ ψ, V ψ = gaussian a z (x 1) (x 2) ψ * S ψ * (base (x 1) (x 2):ℂ)) →
    (∀ ψ, let P := polynomial a (br (x 2) (a+1)) ψ
          ‖R ψ‖ ≤ 2*h*P ∧ ‖S ψ‖ ≤ h*P ∧ ‖R ψ-S ψ‖ ≤ η*h*P) →
    ‖average 3 F - average 3 (fun ψ => F ψ*M ψ) - average 3 V‖ ≤
      δ*(h*base (x 1) (x 2)) / ((a:ℝ)^2*Real.sqrt a*br (x 2) (a+1)) := by
  obtain ⟨C,hC,hint⟩ := bound (by positivity : 0 < ε/14155776000000)
  obtain ⟨η,hη,hη1,hδ'⟩ := base_threshold hC hδ
  obtain ⟨N,hN⟩ := ready (K:=K) hκ hη
  refine ⟨η,hη,hη1,N,?_⟩
  intro a ha z x H h hh F M V R S hF hFM hV hm hf hv hr
  obtain ⟨ha8,h1,h2⟩ := hN a ha
  have ha1 : 1 ≤ a := by omega
  let J := br (x 2) (a+1)
  have hJ : 0 < J := lt_of_lt_of_le (by norm_num : (0:ℝ) < 8) H.hJ
  have hJa := ScaleBox.width_upper ha1 (H.hx 2).1 (H.hx 2).2
  let B := base (x 1) (x 2)
  have hb : 0 < B := base_pos (H.hx 1).1 (H.hx 1).2 hJ hκ H.hsep
  rw [← average_sub hF hFM,← average_sub (F:=fun ψ => F ψ-F ψ*M ψ) (hF.sub hFM) hV]
  refine le_trans (hint a ha1 J hJ hJa (23*η*(h*B)) (by positivity) _ ?_) ?_
  · intro ψ hψ
    obtain ⟨hz,hg,hd⟩ := centered ha8 H.hz H.hz2 H.hx0 H.hx he H.hq H.hJ H.hzJ H.hk hη h1 ψ hψ
    obtain ⟨ht,htb⟩ := transverse (H.hx 1).1 (H.hx 1).2 (H.hx 2).1.le hJ hJa hκ H.hsep
      hη hη1 h2 ψ
    obtain ⟨hr1,hr2,hr3⟩ := hr ψ
    rw [hf,hv]
    exact product_bound (coords (a:=a) hJ.le ψ).1 (Real.exp_pos _).le hη hh hb.le
      hz hg hd hr1 hr2 hr3 ht htb (hm ψ)
  · apply div_le_div_of_nonneg_right _ (by change 0 ≤ (a:ℝ)^2*Real.sqrt a*J; positivity)
    change 23*η*(h*B)*C ≤ δ*(h*B)
    linarith only [mul_le_mul_of_nonneg_right hδ' (mul_nonneg hh hb.le)]

end
end FixedRank.ScaleWeyl

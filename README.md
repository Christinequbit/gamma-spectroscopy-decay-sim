# gamma-spectroscopy-decay-sim
 Python simulations of radioactive decay (Tc-99m, Tb-149) and gamma spectroscopy (NaI vs HPGe detectors).
# Radioactive Decay & Gamma Spectroscopy Simulations

Basic computational physics and radiochemistry scripts developed in Python (`NumPy`, `Matplotlib`) to model medical radioisotopes and detector resolution.
5. **`primer_histograma.C`**: CERN ROOT (`TH1F`) macro modeling a $^{149}\text{Tb}$ photopeak ($165\text{ keV}$) with an automated Gaussian fit (`Fit("gaus")`).

![CERN ROOT Gaussian Fit](root_tb149_fit.png)

## Projects Included
1. **Radioactive Decay Comparison:** Half-life modeling comparing clinical Technetium-99m ($^{99m}\text{Tc}$) with CERN-MEDICIS Terbium isotopes ($^{149}\text{Tb}$, $^{155}\text{Tb}$, $^{161}\text{Tb}$).
2. **Gamma Spectroscopy Detector Resolution:** Simulation of photopeaks and Compton continuum comparing a low-resolution $\text{NaI(Tl)}$ scintillator against a high-resolution $\text{HPGe}$ detector.

![Gamma Spectrum Simulation](espectro_tc99m.png)

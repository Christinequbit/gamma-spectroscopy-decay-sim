import matplotlib.pyplot as plt
import numpy as np

energy_kev = np.linspace(0, 250, 1000)
energy_Tc99m = 140.5

# 1. Ideal theoretical curves (background + photopeaks)
background_ideal = 150 * np.exp(-energy_kev / 80)
peak_NaI_ideal = 800 * np.exp(-0.5 * ((energy_kev - energy_Tc99m) / 6.5) ** 2)
peak_HPGe_ideal = 3500 * np.exp(-0.5 * ((energy_kev - energy_Tc99m) / 0.8) ** 2)

# 2. Apply quantum Poisson counting statistics
np.random.seed(42)
spectrum_NaI = np.random.poisson(background_ideal + peak_NaI_ideal)
spectrum_HPGe = np.random.poisson(background_ideal + peak_HPGe_ideal)

# 3. Plot comparison
plt.figure(figsize=(10, 5))
plt.plot(energy_kev, spectrum_NaI, label='NaI(Tl) Detector - Poisson Statistics', color='darkorange', linewidth=1.5)
plt.plot(energy_kev, spectrum_HPGe, label='HPGe Detector - Poisson Statistics', color='navy', linewidth=1.5)
plt.axvline(energy_Tc99m, color='crimson', linestyle='--', alpha=0.7, label='Tc-99m (140.5 keV)')

plt.title('Realistic Gamma Spectrum with Quantum Poisson Statistics', fontsize=12, fontweight='bold')
plt.xlabel('Gamma Energy (keV)', fontsize=11)
plt.ylabel('Recorded Counts (Integers)', fontsize=11)
plt.xlim(20, 220)
plt.grid(True, alpha=0.3)
plt.legend()
plt.savefig('02_detectors.png', dpi=300)

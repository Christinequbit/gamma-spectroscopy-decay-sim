import numpy as np
import matplotlib.pyplot as plt

np.random.seed(137)
e_gamma = 165.0
alpha = e_gamma / 511.0
events = [np.random.normal(e_gamma, 0.23) if np.random.rand() < 0.3 else e_gamma * (1 - 1 / (1 + alpha * (1 - np.cos(np.random.uniform(0, np.pi))))) for _ in range(50000)]

plt.hist(events, bins=300, color='#1b4f72')
plt.axvline(e_gamma, color='crimson', linestyle='--', label='Tb-149 Photopeak (165 keV)')
plt.title('QED Monte Carlo Simulation (HPGe) - CERN-MEDICIS')
plt.xlabel('Deposited Energy (keV)')
plt.ylabel('Counts')
plt.legend()
plt.savefig('03_monte_carlo.png', dpi=300)

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(2028)
data = np.concatenate([np.random.normal(165.0, 0.23, 22000), np.random.normal(150.0, 0.22, 80), np.random.uniform(120, 180, 15000)])
net_tb = np.sum((data >= 163.5) & (data <= 166.5)) - np.sum((data >= 155.0) & (data <= 158.0))
net_imp = max(np.sum((data >= 148.5) & (data <= 151.5)) - np.sum((data >= 155.0) & (data <= 158.0)), 0)
purity = (net_tb / (net_tb + net_imp)) * 100

plt.hist(data, bins=350, color='#2c3e50')
plt.axvspan(163.5, 166.5, color='limegreen', alpha=0.35, label='ROI Tb-149 (165 keV)')
plt.axvspan(148.5, 151.5, color='crimson', alpha=0.35, label='ROI Impurity (150 keV)')
plt.title(f'Radiopharmaceutical QC | Radionuclidic Purity: {purity:.2f}%')
plt.xlabel('Gamma Energy (keV)')
plt.ylabel('Counts')
plt.legend()
plt.savefig('04_quality_control.png', dpi=300)
print(f'Purity: {purity:.2f}% - {"APPROVED" if purity >= 99.0 else "REJECTED"}')

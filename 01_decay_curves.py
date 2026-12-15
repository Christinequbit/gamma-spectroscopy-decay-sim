import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 24, 100)
tc99m = 100 * np.exp(-np.log(2) / 6.01 * t)
tb149 = 100 * np.exp(-np.log(2) / 4.12 * t)

plt.plot(t, tc99m, label='Tc-99m (6.01 h)')
plt.plot(t, tb149, label='Tb-149 (4.12 h)')
plt.xlabel('Time (hours)')
plt.ylabel('Activity (MBq)')
plt.title('Medical Radioisotope Decay')
plt.legend()
plt.savefig('01_decay.png', dpi=300)

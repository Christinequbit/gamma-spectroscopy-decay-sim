import matplotlib.pyplot as plt
import numpy as np

energia = np.linspace(100, 180, 500)
pico_hpge = 3500 * np.exp(-0.5 * ((energia - 140.5) / 0.8) ** 2)

plt.figure(figsize=(8, 4))
plt.plot(energia, pico_hpge, color='navy', label='Tc-99m (140.5 keV) - HPGe')
plt.title('Espectro Gamma generado desde Ubuntu Linux')
plt.xlabel('Energía (keV)')
plt.ylabel('Cuentas')
plt.grid(True, alpha=0.3)
plt.legend()

# Guardamos la gráfica como imagen PNG en tu carpeta de Linux
plt.savefig('espectro_tc99m.png', dpi=300)
print('¡Gráfica guardada con éxito como espectro_tc99m.png!')


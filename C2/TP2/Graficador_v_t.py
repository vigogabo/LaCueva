import numpy as np
import matplotlib.pyplot as plt

# ====== CARGAR DATOS ======
filename = "C:/Users/ApoloXVIII/Desktop/LaCueva/C2/TP2/Checkpoint 2/Esquematico.txt"

data = np.loadtxt(filename, skiprows=1)

t = data[:, 0]
vout = data[:, 1]

# ====== FIGURA ======
plt.rcParams.update({
    "font.size": 11,
    "axes.edgecolor": "black",
    "axes.linewidth": 1,
})

plt.figure(figsize=(9, 4))

# Señal
plt.plot(t, vout, color="black", linewidth=1.5)

# Etiquetas
plt.xlabel("Tiempo (ms)")
plt.ylabel("V(out)")
plt.title("Respuesta temporal sin compensación del lazo de corriente")

# Grilla tipo anterior
plt.grid(True, which="both", linestyle=":", linewidth=0.7)

# Ajuste automático
plt.tight_layout()

plt.show()
import numpy as np
import matplotlib.pyplot as plt

filename = "C:/Users/ApoloXVIII/Desktop/LaCueva/C2/TP2/Checkpoint 2/Bode_Tension.txt"  # tu archivo

freq = []
mag_db = []
phase_deg = []

with open(filename, "r") as f:
    next(f)  # saltear encabezado
    
    for line in f:
        parts = line.strip().split("\t")
        
        # Frecuencia
        f_val = float(parts[0])
        
        # Parte compleja tipo: (96.01dB,179.9°)
        comp = parts[1].strip("()")
        
        mag_str, phase_str = comp.split(",")
        
        # Limpiar unidades
        mag = float(mag_str.replace("dB", ""))
        phase = float(phase_str.replace("°", ""))
        
        freq.append(f_val)
        mag_db.append(mag)
        phase_deg.append(phase)

# Convertir a numpy
freq = np.array(freq)
mag_db = np.array(mag_db)
phase_deg = np.array(phase_deg)

# ====== CRUCE DE 0 dB ======
idx = np.where(mag_db <= 0)[0]

fc = None
pm = None

if len(idx) > 0:
    i = idx[0]

    f1, f2 = freq[i-1], freq[i]
    m1, m2 = mag_db[i-1], mag_db[i]
    p1, p2 = phase_deg[i-1], phase_deg[i]

    fc = f1 + (0 - m1) * (f2 - f1) / (m2 - m1)
    phase_at_fc = p1 + (fc - f1) * (p2 - p1) / (f2 - f1)

    pm = phase_at_fc


# ====== FIGURA ======
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 6), sharex=True)

# --- MAGNITUD ---
ax1.semilogx(freq, mag_db, color="black", linewidth=1.5)
ax1.axhline(0, color="black", linestyle="--", linewidth=1)

if fc is not None:
    ax1.axvline(fc, color="black", linestyle=":", linewidth=1)

ax1.set_ylabel("Magnitud (dB)")
ax1.grid(True, which="both", linestyle=":", linewidth=0.7)

# --- FASE ---
ax2.semilogx(freq, phase_deg, color="black", linewidth=1.5)

if fc is not None:
    ax2.axvline(fc, color="black", linestyle=":", linewidth=1)

    ax2.annotate(f"PM ≈ {pm:.1f}°",
                 xy=(fc, phase_at_fc),
                 xytext=(10, 10),
                 textcoords="offset points",
                 fontsize=10)

ax2.set_xlabel("Frecuencia (Hz)")
ax2.set_ylabel("Fase (°)")
ax2.grid(True, which="both", linestyle=":", linewidth=0.7)

# 🔥 CLAVE: evitar basura en ejes
ax2.set_xscale("log")

# Ajuste automático prolijo
plt.tight_layout()

plt.show()

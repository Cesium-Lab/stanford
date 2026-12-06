from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

HERE = Path(__file__).parent

# MTS file has repeated header blocks every 20 s; keep only the 6-column numeric rows
# columns: date, time (s), axial force (N), axial displacement (mm), axial command (mm), axial strain (%)
rows = []
for line in open(HERE / 'group14.dat', errors='ignore'):
    parts = line.split()
    if len(parts) == 6:
        try:
            rows.append([float(x) for x in parts])
        except ValueError:
            pass
data = np.array(rows)

t = data[:, 1]
P = -data[:, 2]    # N, flipped so compressive (downward) load is positive
d = -data[:, 3]    # mm, crosshead travel
# strain column is flat (~ -0.35%) -> no extensometer attached, ignored

rate = np.polyfit(t, -data[:, 4], 1)[0] * 60   # mm/min from the command signal

# seating: first point where load exceeds 100 N
i_contact = np.argmax(P > 100)
d0 = d[i_contact]

# peak
i_pk = np.argmax(P)
P_pk, d_pk = P[i_pk], d[i_pk]

# stiffness: linear fit on the loading branch between 20% and 50% of peak
m = (P[:i_pk] > 0.2*P_pk) & (P[:i_pk] < 0.5*P_pk)
k, b = np.polyfit(d[:i_pk][m], P[:i_pk][m], 1)

# stiffness in other bands to check for softening before the peak
bands = [(0.1, 0.3), (0.3, 0.6), (0.6, 0.9)]
k_bands = []
for lo, hi in bands:
    mb = (P[:i_pk] > lo*P_pk) & (P[:i_pk] < hi*P_pk)
    k_bands.append(np.polyfit(d[:i_pk][mb], P[:i_pk][mb], 1)[0])

# load drops: smoothed load falls > 50 N within 0.1 s (10 samples), at a local max
n_avg, lag = 9, 10
Ps = np.convolve(P, np.ones(n_avg)/n_avg, 'valid')
off = n_avg // 2   # Ps[j] lines up with P[j + off]
drops = []
for j in range(5, len(Ps) - lag):
    if Ps[j+lag] - Ps[j] < -50 and Ps[j] == Ps[j-5:j+6].max():
        if not drops or j + off - drops[-1] > 100:
            drops.append(j + off)

# energy (area under load-displacement), N*mm -> J
E_pk = np.trapezoid(P[:i_pk+1], d[:i_pk+1]) / 1e3
E_tot = np.trapezoid(P, d) / 1e3

print(f'samples: {len(t)}, duration {t[-1]:.1f} s, rate {rate:.2f} mm/min')
print(f'contact (P > 100 N) at d = {d0:.2f} mm, t = {t[i_contact]:.1f} s')
print(f'stiffness (20-50% peak): {k:.0f} N/mm')
for (lo, hi), kb in zip(bands, k_bands):
    print(f'  {lo:.0%}-{hi:.0%} of peak: {kb:.0f} N/mm')
print(f'peak load: {P_pk:.0f} N at d = {d_pk:.2f} mm ({d_pk - d0:.2f} mm past contact), t = {t[i_pk]:.1f} s')
for j in drops:
    print(f'load drop at t = {t[j]:.2f} s, d = {d[j]:.2f} mm: {Ps[j-off]:.0f} N -> {Ps[j-off+lag:j-off+60].min():.0f} N')
print(f'end: {P[-1]:.0f} N at d = {d[-1]:.2f} mm ({P[-1]/P_pk:.0%} of peak)')
print(f'energy to peak: {E_pk:.2f} J, total: {E_tot:.2f} J')

plt.figure(figsize=(8, 5))
plt.plot(d, P, label='Measured')
xf = np.linspace(d0, d[drops[0]] + 0.3, 2)   # fit line from contact to just past first drop
plt.plot(xf, k*xf + b, '--', label=f'Linear fit, {k:.0f} N/mm')
plt.xlabel('Crosshead displacement (mm)')
plt.ylabel('Load (N)')
plt.title('I-beam test: load vs. displacement')
plt.ylim(bottom=-100)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig(HERE / 'group14_load_displacement.png', dpi=200)
plt.show()

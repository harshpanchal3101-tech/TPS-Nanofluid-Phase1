import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# RESULTS DATA
# ============================================================

phi = [0.5, 1.0, 2.0, 4.0]

h_base  = 8902.5
Nu_base = 237.4
dP_base = 2084.9

h_Al2O3 = {
    '20nm':  [9217.44, 9378.14, 9642.27, 10012.82],
    '50nm':  [9256.86, 9338.72, 9505.97,  9856.88],
    '100nm': [9246.93, 9318.88, 9466.56,  9778.80],
}
Nu_Al2O3 = {
    '20nm':  [239.61, 237.70, 232.48, 218.90],
    '50nm':  [242.30, 239.96, 235.47, 227.16],
    '100nm': [242.52, 240.40, 236.33, 228.84],
}
dP_Al2O3 = {
    '20nm':  [2104.0, 2108.2, 2137.4, 2207.9],
    '50nm':  [2097.0, 2109.6, 2137.4, 2207.9],
    '100nm': [2097.0, 2109.6, 2137.4, 2207.9],
}
TPF_Al2O3 = {
    '20nm':  [1.006245, 0.997561, 0.971233, 0.904622],
    '50nm':  [1.018673, 1.006823, 0.983682, 0.938757],
    '100nm': [1.019598, 1.008669, 0.987275, 0.945700],
}
h_enh_Al2O3 = {
    '20nm':  [3.538, 5.343, 8.313, 12.472],
    '50nm':  [3.980, 4.900, 6.779, 10.720],
    '100nm': [3.869, 4.677, 6.336,  9.843],
}

h_Boron = {
    '20nm':  [9317.75,  9406.90,  9781.58, 10412.11],
    '50nm':  [9291.00,  9406.90,  9642.18, 10129.66],
    '100nm': [9281.00,  9386.76,  9602.18, 10048.03],
}
Nu_Boron = {
    '20nm':  [242.24, 238.48, 235.94, 227.81],
    '50nm':  [243.21, 241.75, 238.91, 233.59],
    '100nm': [243.43, 242.19, 239.78, 235.27],
}
dP_Boron = {
    '20nm':  [2117.7, 2151.9, 2221.4, 2374.9],
    '50nm':  [2117.7, 2151.9, 2221.4, 2374.9],
    '100nm': [2117.7, 2151.9, 2221.4, 2374.9],
}
TPF_Boron = {
    '20nm':  [1.015092, 0.994014, 0.973062, 0.918837],
    '50nm':  [1.019157, 1.007643, 0.985310, 0.942150],
    '100nm': [1.020079, 1.009477, 0.988899, 0.948926],
}
h_enh_Al2O3 = {
    '20nm':  [3.538, 5.343, 8.313, 12.472],
    '50nm':  [3.980, 4.900, 6.779, 10.720],
    '100nm': [3.869, 4.677, 6.336,  9.843],
}
h_enh_Boron = {
    '20nm':  [4.664, 5.666,  9.875, 16.957],
    '50nm':  [4.364, 5.666,  8.309, 13.784],
    '100nm': [4.252, 5.440,  7.859, 12.868],
}

sizes = [20, 50, 100]

# ============================================================
# PLOT STYLING
# ============================================================

plt.rcParams.update({
    'font.family':      'serif',
    'font.size':        11,
    'axes.labelsize':   12,
    'axes.titlesize':   12,
    'legend.fontsize':  10,
    'xtick.labelsize':  10,
    'ytick.labelsize':  10,
    'lines.linewidth':  1.8,
    'lines.markersize': 6,
    'figure.dpi':       150,
    'savefig.dpi':      300,
    'savefig.bbox':     'tight',
})

colors  = ['#1f77b4', '#ff7f0e', '#2ca02c']
markers = ['o', 's', '^']
labels  = ['20 nm', '50 nm', '100 nm']

# ============================================================
# FIGURE 1 — h vs phi
# ============================================================

fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.5))

for i, size in enumerate(['20nm', '50nm', '100nm']):
    ax1.plot(phi, h_Al2O3[size], color=colors[i],
             marker=markers[i], label=labels[i])
ax1.axhline(y=h_base, color='black', linestyle='--',
            linewidth=1.2, label='Baseline')
ax1.set_xlabel(r'Volume fraction $\phi$ (%)')
ax1.set_ylabel(r'$h$ (W/m$^2$K)')
ax1.set_title(r'Al$_2$O$_3$/kerosene')
ax1.legend()
ax1.grid(True, linestyle=':', alpha=0.5)
ax1.set_xticks(phi)

for i, size in enumerate(['20nm', '50nm', '100nm']):
    ax2.plot(phi, h_Boron[size], color=colors[i],
             marker=markers[i], label=labels[i])
ax2.axhline(y=h_base, color='black', linestyle='--',
            linewidth=1.2, label='Baseline')
ax2.set_xlabel(r'Volume fraction $\phi$ (%)')
ax2.set_ylabel(r'$h$ (W/m$^2$K)')
ax2.set_title(r'Boron/kerosene')
ax2.legend()
ax2.grid(True, linestyle=':', alpha=0.5)
ax2.set_xticks(phi)

fig1.suptitle('Effect of volume fraction on heat transfer coefficient',
              fontsize=13)
plt.tight_layout()
plt.savefig('fig1_h_vs_phi.png')
plt.close()
print("Figure 1 saved.")

# ============================================================
# FIGURE 2 — Nu vs phi
# ============================================================

fig2, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.5))

for i, size in enumerate(['20nm', '50nm', '100nm']):
    ax1.plot(phi, Nu_Al2O3[size], color=colors[i],
             marker=markers[i], label=labels[i])
ax1.axhline(y=Nu_base, color='black', linestyle='--',
            linewidth=1.2, label='Baseline')
ax1.set_xlabel(r'Volume fraction $\phi$ (%)')
ax1.set_ylabel(r'Nusselt number $Nu$')
ax1.set_title(r'Al$_2$O$_3$/kerosene')
ax1.legend()
ax1.grid(True, linestyle=':', alpha=0.5)
ax1.set_xticks(phi)

for i, size in enumerate(['20nm', '50nm', '100nm']):
    ax2.plot(phi, Nu_Boron[size], color=colors[i],
             marker=markers[i], label=labels[i])
ax2.axhline(y=Nu_base, color='black', linestyle='--',
            linewidth=1.2, label='Baseline')
ax2.set_xlabel(r'Volume fraction $\phi$ (%)')
ax2.set_ylabel(r'Nusselt number $Nu$')
ax2.set_title(r'Boron/kerosene')
ax2.legend()
ax2.grid(True, linestyle=':', alpha=0.5)
ax2.set_xticks(phi)

fig2.suptitle('Effect of volume fraction on Nusselt number',
              fontsize=13)
plt.tight_layout()
plt.savefig('fig2_Nu_vs_phi.png')
plt.close()
print("Figure 2 saved.")

# ============================================================
# FIGURE 3 — dP vs phi
# ============================================================

fig3, ax = plt.subplots(figsize=(7, 4.5))

ax.plot(phi, dP_Al2O3['20nm'], color=colors[0],
        marker=markers[0], label=r'Al$_2$O$_3$')
ax.plot(phi, dP_Boron['20nm'], color=colors[1],
        marker=markers[1], label='Boron')
ax.axhline(y=dP_base, color='black', linestyle='--',
           linewidth=1.2, label='Baseline')
ax.set_xlabel(r'Volume fraction $\phi$ (%)')
ax.set_ylabel(r'Pressure drop $\Delta P$ (Pa)')
ax.set_title('Effect of volume fraction on pressure drop')
ax.legend()
ax.grid(True, linestyle=':', alpha=0.5)
ax.set_xticks(phi)

plt.tight_layout()
plt.savefig('fig3_dP_vs_phi.png')
plt.close()
print("Figure 3 saved.")

# ============================================================
# FIGURE 4 — TPF vs phi
# ============================================================

fig4, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.5))

for i, size in enumerate(['20nm', '50nm', '100nm']):
    ax1.plot(phi, TPF_Al2O3[size], color=colors[i],
             marker=markers[i], label=labels[i])
ax1.axhline(y=1.0, color='black', linestyle='--',
            linewidth=1.2, label='TPF = 1')
ax1.set_xlabel(r'Volume fraction $\phi$ (%)')
ax1.set_ylabel('Thermal performance factor (TPF)')
ax1.set_title(r'Al$_2$O$_3$/kerosene')
ax1.legend()
ax1.grid(True, linestyle=':', alpha=0.5)
ax1.set_xticks(phi)

for i, size in enumerate(['20nm', '50nm', '100nm']):
    ax2.plot(phi, TPF_Boron[size], color=colors[i],
             marker=markers[i], label=labels[i])
ax2.axhline(y=1.0, color='black', linestyle='--',
            linewidth=1.2, label='TPF = 1')
ax2.set_xlabel(r'Volume fraction $\phi$ (%)')
ax2.set_ylabel('Thermal performance factor (TPF)')
ax2.set_title(r'Boron/kerosene')
ax2.legend()
ax2.grid(True, linestyle=':', alpha=0.5)
ax2.set_xticks(phi)

fig4.suptitle('Thermal performance factor vs volume fraction',
              fontsize=13)
plt.tight_layout()
plt.savefig('fig4_TPF_vs_phi.png')
plt.close()
print("Figure 4 saved.")

# ============================================================
# FIGURE 5 — h enhancement % vs particle size
# ============================================================

fig5, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.5))

phi_colors  = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']
phi_markers = ['o', 's', '^', 'D']
phi_labels  = [r'$\phi$ = 0.5%', r'$\phi$ = 1%',
               r'$\phi$ = 2%',   r'$\phi$ = 4%']

for j, phi_val in enumerate(['20nm', '50nm', '100nm']):
    pass

for j in range(4):
    enh_Al2O3 = [h_enh_Al2O3['20nm'][j],
                 h_enh_Al2O3['50nm'][j],
                 h_enh_Al2O3['100nm'][j]]
    enh_Boron = [h_enh_Boron['20nm'][j],
                 h_enh_Boron['50nm'][j],
                 h_enh_Boron['100nm'][j]]
    ax1.plot(sizes, enh_Al2O3, color=phi_colors[j],
             marker=phi_markers[j], label=phi_labels[j])
    ax2.plot(sizes, enh_Boron, color=phi_colors[j],
             marker=phi_markers[j], label=phi_labels[j])

ax1.set_xlabel('Particle diameter (nm)')
ax1.set_ylabel(r'$h$ enhancement vs baseline (%)')
ax1.set_title(r'Al$_2$O$_3$/kerosene')
ax1.legend()
ax1.grid(True, linestyle=':', alpha=0.5)
ax1.set_xticks(sizes)

ax2.set_xlabel('Particle diameter (nm)')
ax2.set_ylabel(r'$h$ enhancement vs baseline (%)')
ax2.set_title(r'Boron/kerosene')
ax2.legend()
ax2.grid(True, linestyle=':', alpha=0.5)
ax2.set_xticks(sizes)

fig5.suptitle('Effect of particle size on heat transfer enhancement',
              fontsize=13)
plt.tight_layout()
plt.savefig('fig5_h_enh_vs_size.png')
plt.close()
print("Figure 5 saved.")

print("\nAll figures saved to current directory.")
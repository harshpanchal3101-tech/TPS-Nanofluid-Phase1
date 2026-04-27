import matplotlib.pyplot as plt

Re_vals = [5000, 10000, 15000, 20000]

h_enh_Boron    = [7.694, 9.875, 6.375, 6.346]
h_enh_Al2O3    = [6.591, 8.313, 4.788, 4.756]
dP_enh_Boron   = [6.531, 6.547, 6.524, 6.526]
dP_enh_Al2O3   = [2.467, 2.518, 2.508, 2.505]

plt.rcParams.update({
    'font.family':    'serif',
    'font.size':      11,
    'axes.labelsize': 12,
    'legend.fontsize':10,
    'lines.linewidth':1.8,
    'lines.markersize':6,
    'savefig.dpi':    300,
    'savefig.bbox':   'tight',
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.5))

ax1.plot(Re_vals, h_enh_Boron,  color='#ff7f0e', marker='s',
         label='Boron 20nm')
ax1.plot(Re_vals, h_enh_Al2O3,  color='#1f77b4', marker='o',
         label=r'Al$_2$O$_3$ 20nm')
ax1.set_xlabel('Reynolds number Re')
ax1.set_ylabel(r'$h$ enhancement vs baseline (%)')
ax1.set_title(r'Heat transfer enhancement at $\phi = 2\%$')
ax1.legend()
ax1.grid(True, linestyle=':', alpha=0.5)
ax1.set_xticks(Re_vals)

ax2.plot(Re_vals, dP_enh_Boron,  color='#ff7f0e', marker='s',
         label='Boron 20nm')
ax2.plot(Re_vals, dP_enh_Al2O3,  color='#1f77b4', marker='o',
         label=r'Al$_2$O$_3$ 20nm')
ax2.set_xlabel('Reynolds number Re')
ax2.set_ylabel(r'$\Delta P$ increase vs baseline (%)')
ax2.set_title(r'Pressure drop penalty at $\phi = 2\%$')
ax2.legend()
ax2.grid(True, linestyle=':', alpha=0.5)
ax2.set_xticks(Re_vals)

fig.suptitle('Effect of Reynolds number on nanofluid thermal-hydraulic performance',
             fontsize=13)
plt.tight_layout()
plt.savefig('fig6_Re_sensitivity.png')
plt.close()
print("Figure 6 saved.")

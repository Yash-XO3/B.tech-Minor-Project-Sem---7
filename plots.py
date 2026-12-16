import pandas as pd
import matplotlib.pyplot as plt
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, 'B0005_discharge_with_soc.csv')
df = pd.read_csv(csv_path)

# Single cycle for the first 3 plots
cycle1 = df[df['discharge_cycle_number'] == 1]

# Capacity fade across all cycles
cap_df = df.groupby('discharge_cycle_number')['capacity_Ahr'].first().reset_index()

# ---------- FIGURE 1: 4-panel exploration plot ----------
fig1, axes = plt.subplots(2, 2, figsize=(12, 9))

axes[0,0].plot(cycle1['Time'], cycle1['Voltage_measured'])
axes[0,0].set_xlabel('Time (s)')
axes[0,0].set_ylabel('Voltage (V)')
axes[0,0].set_title('Terminal Voltage during Discharge (Cycle 1)')

axes[0,1].plot(cycle1['Time'], cycle1['Temperature_measured'])
axes[0,1].set_xlabel('Time (s)')
axes[0,1].set_ylabel('Temperature (°C)')
axes[0,1].set_title('Temperature during Discharge (Cycle 1)')

axes[1,0].plot(cycle1['Time'], cycle1['SoC_percent'])
axes[1,0].set_xlabel('Time (s)')
axes[1,0].set_ylabel('SoC (%)')
axes[1,0].set_title('SoC via Coulomb Counting (Cycle 1)')

axes[1,1].plot(cap_df['discharge_cycle_number'], cap_df['capacity_Ahr'])
axes[1,1].axhline(1.4, color='red', linestyle='--', label='EOL threshold (1.4 Ahr)')
axes[1,1].set_xlabel('Discharge Cycle Number')
axes[1,1].set_ylabel('Capacity (Ahr)')
axes[1,1].set_title('Capacity Fade over Discharge Cycles')
axes[1,1].legend()

plt.tight_layout()
output_path1 = os.path.join(script_dir, 'B0005_full_exploration_plots.png')
plt.savefig(output_path1, dpi=150)

# ---------- FIGURE 2: Early vs Late life SoC curves (separate window) ----------
fig2 = plt.figure(figsize=(7, 6))

for cyc_num, color in [(1, 'blue'), (80, 'orange'), (160, 'red')]:
    cyc = df[df['discharge_cycle_number'] == cyc_num]
    plt.plot(cyc['Time'], cyc['SoC_percent'], label=f'Cycle {cyc_num}', color=color)

plt.xlabel('Time (s)')
plt.ylabel('SoC (%)')
plt.title('SoC Curve: Early vs Late Life Cycles')
plt.legend()

output_path2 = os.path.join(script_dir, 'B0005_early_vs_late_cycles.png')
plt.savefig(output_path2, dpi=150)

# ---------- Show both windows ----------
plt.show()

print(f"Saved to {output_path1}")
print(f"Saved to {output_path2}")
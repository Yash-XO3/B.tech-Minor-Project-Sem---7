import pandas as pd
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, 'B0005_discharge_data.csv')
df = pd.read_csv(csv_path)

def compute_soc_for_cycle(group):
    time_hr = group['Time'] / 3600
    current = group['Current_measured'].values
    capacity = group['capacity_Ahr'].iloc[0]

    charge_removed = [0]
    for i in range(1, len(group)):
        dt = time_hr.iloc[i] - time_hr.iloc[i-1]
        avg_current = (current[i] + current[i-1]) / 2
        charge_removed.append(charge_removed[-1] + abs(avg_current) * dt)

    soc = 100 * (1 - pd.Series(charge_removed, index=group.index) / capacity)
    print(soc)
    return soc.clip(0, 100)

soc_series = df.groupby(
    ['battery_id', 'discharge_cycle_number'],
    group_keys=False
).apply(compute_soc_for_cycle, include_groups=False)

df['SoC_percent'] = soc_series

print("Cycle 1 start:")
print(df[df['discharge_cycle_number']==1]['SoC_percent'].head())

print("\nCycle 50 start:")
print(df[df['discharge_cycle_number']==50]['SoC_percent'].head())

output_path = os.path.join(script_dir, 'B0005_discharge_with_soc.csv')
df.to_csv(output_path, index=False)
print(f"\nSaved to {output_path}")
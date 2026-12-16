import scipy.io as sio
import pandas as pd
import os

script_dir = os.path.dirname(os.path.abspath(__file__))

def extract_discharge_cycles(mat_filepath, battery_id):
    mat = sio.loadmat(mat_filepath)
    battery = mat[battery_id]
    cycles = battery[0,0]['cycle']
    
    all_rows = []
    discharge_count = 0
    
    for i in range(cycles.shape[1]):
        c = cycles[0, i]
        if c['type'][0] != 'discharge':
            continue
        
        discharge_count += 1
        data = c['data'][0,0]
        
        d = {}
        for field in data.dtype.names:
            if field != 'Capacity':
                d[field] = data[field][0]
        
        cycle_df = pd.DataFrame(d)
        cycle_df['battery_id'] = battery_id
        cycle_df['discharge_cycle_number'] = discharge_count
        cycle_df['capacity_Ahr'] = data['Capacity'][0,0]
        
        all_rows.append(cycle_df)
    
    return pd.concat(all_rows, ignore_index=True)


mat_path = os.path.join(script_dir, 'B0005.mat')
df = extract_discharge_cycles(mat_path, 'B0005')

print(df.head())
print(df.shape)
print("Total discharge cycles:", df['discharge_cycle_number'].nunique())

output_path = os.path.join(script_dir, 'B0005_discharge_data.csv')
df.to_csv(output_path, index=False)
print(f"Saved to {output_path}")
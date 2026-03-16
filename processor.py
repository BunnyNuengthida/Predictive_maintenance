import pandas as pd
import numpy as np
import re
import os

def parse_vibration_file(file_path):
    """Reads the vibration file and extracts Header and Amplitude data."""
    with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
        content = f.read()

    equipment = re.search(r"Equipment:\s+(.*)", content).group(1).strip()
    date_str = re.search(r"Date/Time:\s+(\d{2}-\w{3}-\d{2}\s+\d{2}:\d{2}:\d{2})", content).group(1)
    
    table_data = []
    lines = content.split('\n')
    for line in lines[8:]: 
        values = re.findall(r"[-+]?\d*\.\d+|\d+", line)
        if len(values) >= 2:
            amps = [float(values[i]) for i in range(1, len(values), 2)]
            table_data.extend(amps)

    return {
        'Equipment': equipment,
        'Timestamp': pd.to_datetime(date_str),
        'Amplitudes': np.array(table_data)
    }

def calculate_rms(amplitudes):
    """Calculates the Root Mean Square (RMS) value."""
    if len(amplitudes) == 0: return 0
    return np.sqrt(np.mean(np.square(amplitudes)))
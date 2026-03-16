import os
import pandas as pd
from processor import parse_vibration_file, calculate_rms
from analyzer import ISOAnalyzer
from trend_analyzer import TrendComparator

def run_system():
    data_dir = "./data"
    output_dir = "./analysis_results"
    
    print("=" * 75)
    print("📊 VIBRATION COMPARATIVE TREND SYSTEM (GROWTH ANALYSIS EDITION)")
    print("=" * 75)

    all_data = []
    if not os.path.exists(data_dir):
        print("❌ Error: 'data' folder not found."); return

    files = [f for f in os.listdir(data_dir) if f.endswith('.txt')]
    for f in files:
        data = parse_vibration_file(os.path.join(data_dir, f))
        rms = calculate_rms(data['Amplitudes'])
        all_data.append({'Equipment': data['Equipment'], 'Date': data['Timestamp'], 'RMS': rms})

    df = pd.DataFrame(all_data)
    analyzer = ISOAnalyzer()
    comparator = TrendComparator()
    report = []

    for eq in df['Equipment'].unique():
        eq_data = df[df['Equipment'] == eq].sort_values('Date')
        dates = eq_data['Date'].tolist()
        rms_vals = eq_data['RMS'].tolist()
        
        iso_status = analyzer.classify_status(rms_vals[-1])
        growth_pct, growth_note = comparator.analyze_growth_and_plot(dates, rms_vals, eq, output_dir)
        
        report.append({
            'Machine': eq,
            'Latest RMS': f"{rms_vals[-1]:.3f}",
            'ISO Status': iso_status.split(' ')[0],
            'Growth Rate': growth_pct,
            'Analysis Note': growth_note
        })

    report_df = pd.DataFrame(report)
    print(report_df.to_string(index=False))
    print("-" * 85)
    print(f"✅ Comparison complete. Plots saved in '{output_dir}'")

if __name__ == "__main__":
    run_system()
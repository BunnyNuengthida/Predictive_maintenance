import pandas as pd
import matplotlib.pyplot as plt
import os

class TrendComparator:
    def __init__(self, red_limit=7.1):
        self.red_limit = red_limit

    def analyze_growth_and_plot(self, dates, rms_values, equipment_name, save_dir="./analysis_results"):
        """Calculates growth rate and generates a comparison bar chart."""
        if len(dates) < 2:
            return "N/A", "Insufficient data"

        if not os.path.exists(save_dir):
            os.makedirs(save_dir)

        # Calculate growth rate from the first point to the latest point
        first_rms = rms_values[0]
        latest_rms = rms_values[-1]
        growth_rate = ((latest_rms - first_rms) / first_rms) * 100
        
        if growth_rate > 25:
            status = f"[DANGER] Growth: +{growth_rate:.1f}%"
        elif growth_rate > 0:
            status = f"[WARNING] Growth: +{growth_rate:.1f}%"
        else:
            status = f"[SAFE] Growth: {growth_rate:.1f}%"

        # Generate Bar Chart (Distinct style for Comparative Analysis)
        plt.figure(figsize=(10, 6))
        colors = ['#ff9999' if v > self.red_limit else '#66b3ff' for v in rms_values]
        plt.bar([d.strftime('%d-%b') for d in dates], rms_values, color=colors, edgecolor='black', alpha=0.8)
        
        plt.axhline(y=self.red_limit, color='red', linestyle='--', label=f'ISO Limit ({self.red_limit})')
        plt.title(f"Vibration Comparative Analysis: {equipment_name}", fontsize=12, fontweight='bold')
        plt.xlabel("Timeline")
        plt.ylabel("RMS Velocity (mm/s)")
        plt.legend()
        plt.grid(axis='y', linestyle=':', alpha=0.5)

        safe_name = str(equipment_name).replace(" ", "_").replace("/", "_")
        plt.savefig(os.path.join(save_dir, f"{safe_name}_growth_analysis.png"))
        plt.close()

        return f"{growth_rate:.1f}%", status
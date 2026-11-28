import os
import pandas as pd

print("🚀 Exporting datasets to CSV format...")

# Folder setup
csv_dir = "data/csv"
os.makedirs(csv_dir, exist_ok=True)

excel_path = "data/processed/fused_cricket_data.xlsx"

if not os.path.exists(excel_path):
    print("❌ Error: Excel file not found! Please run 'python generate_large_dataset.py' first.")
else:
    # 1. Export WITHOUT FUSION (Individual Entity Datasets)
    raw_sheets = ["Players", "Batting", "Bowling", "Matches", "Weather", "News"]
    
    for sheet in raw_sheets:
        df = pd.read_excel(excel_path, sheet_name=sheet)
        output_file = os.path.join(csv_dir, f"{sheet.lower()}_without_fusion.csv")
        df.to_csv(output_file, index=False)
        print(f"✅ Saved (Without Fusion): {output_file}")

    # 2. Export WITH FUSION (Unified Master Telemetry Dataset)
    df_fusion = pd.read_excel(excel_path, sheet_name="Final Fusion")
    fusion_output = os.path.join(csv_dir, "master_cricket_data_with_fusion.csv")
    df_fusion.to_csv(fusion_output, index=False)
    print(f"✅ Saved (With Fusion): {fusion_output}")

    print(f"\n✨ All CSV files successfully generated inside '{csv_dir}/' folder!")
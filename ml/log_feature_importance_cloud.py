"""
FreshChain AI — Azure Cloud Feature Importance Publisher
Extracts feature importance weights and publishes the visual artifact to Azure Blob Gold Tier.
"""

import os
import sys
import joblib
import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(PROJECT_ROOT, ".env"))

def extract_and_plot_feature_importance():
    model_path = os.path.join(PROJECT_ROOT, "ml", "saved_models", "freshchain_champion_pipeline.joblib")
    bundle = joblib.load(model_path)
    pipe = bundle["pipeline"]
    rf = pipe.named_steps["classifier"]
    pre = pipe.named_steps["preprocessor"]
    
    feature_names = [f.replace("num__", "").replace("cat__", "") for f in pre.get_feature_names_out()]
    importances = pd.Series(rf.feature_importances_, index=feature_names).sort_values(ascending=True)
    
    # Generate clean visual chart
    plt.figure(figsize=(10, 6))
    colors = ["#1976D2" if x in ["light_lux", "thi_index", "humidity_pct", "vpd_kpa"] else "#90CAF9" for x in importances.index]
    importances.plot(kind="barh", color=colors)
    plt.title("FreshChain AI — Random Forest Feature Importance (Controls Spoilage)", fontsize=12, fontweight="bold")
    plt.xlabel("Gini Feature Importance Weight", fontsize=10)
    plt.ylabel("Telemetry & Biophysical Features", fontsize=10)
    plt.tight_layout()
    
    out_dir = os.path.join(PROJECT_ROOT, "report", "figures")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "azure_feature_importance.png")
    plt.savefig(out_path, dpi=300)
    print(f"[OK] Feature importance figure saved to: {out_path}")
    
    # Upload to Azure Blob Storage Gold Tier
    try:
        if PROJECT_ROOT not in sys.path:
            sys.path.insert(0, PROJECT_ROOT)
        from src.cloud_storage import FreshChainStorageManager
        storage = FreshChainStorageManager()
        if storage.is_cloud:
            storage.upload_file(out_path, "freshchain-analytics", "figures/azure_feature_importance.png")
            print("[Azure Cloud] Feature Importance chart successfully published to Azure Gold Tier!")
    except Exception as e:
        print(f"[NOTE] Azure upload status: {e}")

if __name__ == "__main__":
    extract_and_plot_feature_importance()

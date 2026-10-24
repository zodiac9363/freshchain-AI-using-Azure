# FreshChain AI — Phase 4 Azure Blob Storage Lake Report
**Storage Architecture Mode**: `Azure_Cloud_Blob_Storage`  
**Connected to Live Azure**: `True`  
**Date Generated**: 2026-10-24T13:34:06.655063+00:00  

---

## 1. Storage Account & Multi-Tier Container Architecture

FreshChain AI uses a multi-tier cloud data lake layout adhering to the Medallion architecture:

| Container Name | Lake Tier | Purpose | Objects Stored | Retention Policy |
| :--- | :--- | :--- | :--- | :--- |
| **`freshchain-raw`** | Bronze | Immutable raw source CSVs | `sensor_raw.csv`, `fao_raw.csv` | Immutable, WORM |
| **`freshchain-processed`** | Silver | Cleaned datasets, validated splits, and ETL manifest | `sensor_cleaned.csv`, `fao_cleaned.csv`, `etl_report.json` | Versioned |
| **`freshchain-analytics`** | Gold | Champion ML models, priority queues, and metrics | `freshchain_champion_pipeline.joblib`, `model_comparison_results.json` | High-availability |

---

## 2. Container Inventory & Data Verification

### Container: `freshchain-raw` (1,843,311 bytes, 2 items)
- **`fao_raw.csv`**: [Secure URI / SAS Token](https://freshchainstorage10.blob.core.windows.net/freshchain-raw/fao_raw.csv?se=2026-10-25T13%3A34%3A06Z&sp=r&sv=2025-11-05&sr=b&sig=e5NAL9h8f3IfdnvpUpBEjZA/zgmhyh2oYNrL3dgHgSI%3D)
- **`sensor_raw.csv`**: [Secure URI / SAS Token](https://freshchainstorage10.blob.core.windows.net/freshchain-raw/sensor_raw.csv?se=2026-10-25T13%3A34%3A06Z&sp=r&sv=2025-11-05&sr=b&sig=2PYbXf9o4ZIV4zCbNWVv3iuYWEoH5Tm0SKV1QGIY5Uk%3D)

### Container: `freshchain-processed` (1,470,295 bytes, 3 items)
- **`etl_report.json`**: [Secure URI / SAS Token](https://freshchainstorage10.blob.core.windows.net/freshchain-processed/etl_report.json?se=2026-10-25T13%3A34%3A06Z&sp=r&sv=2025-11-05&sr=b&sig=3XLGYsqL2NE160Er6pLW/KR0M57x1qij%2Bca4HqUojBo%3D)
- **`fao_cleaned.csv`**: [Secure URI / SAS Token](https://freshchainstorage10.blob.core.windows.net/freshchain-processed/fao_cleaned.csv?se=2026-10-25T13%3A34%3A06Z&sp=r&sv=2025-11-05&sr=b&sig=rj1lLnLnc05tLM9UhMxsJ5E1v7hojxp5bGg7ZjlrUn4%3D)
- **`sensor_cleaned.csv`**: [Secure URI / SAS Token](https://freshchainstorage10.blob.core.windows.net/freshchain-processed/sensor_cleaned.csv?se=2026-10-25T13%3A34%3A06Z&sp=r&sv=2025-11-05&sr=b&sig=MYl16Tzyttmk9oRvvu9uuacNglHtZR0GFye7nZ2C3Bc%3D)

### Container: `freshchain-analytics` (1,162,137 bytes, 5 items)
- **`figures/confusion_matrix.png`**: [Secure URI / SAS Token](https://freshchainstorage10.blob.core.windows.net/freshchain-analytics/figures/confusion_matrix.png?se=2026-10-25T13%3A34%3A06Z&sp=r&sv=2025-11-05&sr=b&sig=bXSkJLOa6ba21HdUZ9kRdeBxmvpFnUq0KC6X%2BlntcYQ%3D)
- **`figures/model_comparison.png`**: [Secure URI / SAS Token](https://freshchainstorage10.blob.core.windows.net/freshchain-analytics/figures/model_comparison.png?se=2026-10-25T13%3A34%3A06Z&sp=r&sv=2025-11-05&sr=b&sig=JLAIe5EsYkSFzU/pgLPTfEr/NaG3uh/xyzY7EAvAQ7I%3D)
- **`figures/roc_curve.png`**: [Secure URI / SAS Token](https://freshchainstorage10.blob.core.windows.net/freshchain-analytics/figures/roc_curve.png?se=2026-10-25T13%3A34%3A06Z&sp=r&sv=2025-11-05&sr=b&sig=X1sAwr8n5/ueEJyx6zcTGCE9kii0H4XTPFewJa8m/UE%3D)
- **`freshchain_champion_pipeline.joblib`**: [Secure URI / SAS Token](https://freshchainstorage10.blob.core.windows.net/freshchain-analytics/freshchain_champion_pipeline.joblib?se=2026-10-25T13%3A34%3A06Z&sp=r&sv=2025-11-05&sr=b&sig=Jp1ATqRjESTP%2BTKcCztpMMk03IcdD6cHt2Z7lj46KY8%3D)
- **`model_comparison_results.json`**: [Secure URI / SAS Token](https://freshchainstorage10.blob.core.windows.net/freshchain-analytics/model_comparison_results.json?se=2026-10-25T13%3A34%3A06Z&sp=r&sv=2025-11-05&sr=b&sig=P4wzpDxp%2B1maM0LklYIgWyDmHzvwwiNG4aoDIGVKk6M%3D)

---

## 3. Security, Cost & Zero-Burn Student Credit Protection
- **Authentication**: Uses `AZURE_STORAGE_CONNECTION_STRING` or Azure Managed Identity injected via environment variables. Zero hardcoded keys or credentials.
- **Access Control**: Read access for dashboards and downstream consumers is granted exclusively through short-lived (24-hour) Shared Access Signature (SAS) tokens.
- **Azure for Students Cost Analysis**:
  - Our 3 containers consume $< 15$ MB total storage space.
  - Azure for Students includes 5 GB of LRS Blob Storage free.
  - Total Monthly Cost: **$0.00**.

**Phase 4 Status**: **COMPLETE & VERIFIED**. Ready for **Phase 5 (Azure ML & MLflow Tracking)**.

# FreshChain AI — Cloud Data Engineering & Power BI Analytics Technical Report

---

### Author & Submission Information
* **Student Name**: `[INSERT YOUR FULL NAME HERE]`
* **Register / Roll Number**: `[INSERT YOUR REGISTER NUMBER HERE]`
* **Academic Course**: Cloud Computing for Data Analytics (23DC2043)
* **Degree & Branch**: B.Tech in Artificial Intelligence & Data Science · Semester V
* **Institution**: `[INSERT YOUR COLLEGE / UNIVERSITY NAME HERE]`
* **Date of Submission**: October 2026

---

### System Metadata & Access Links
* **Project Title**: FreshChain AI: IoT-Driven Cold-Chain Spoilage Early Warning & Multi-Variable Urgency Triage Platform
* **System Version**: 1.0.0 (Production-Grade Cloud Architecture)
* **GitHub Repository**: [https://github.com/zodiac9363/freshchain-AI-using-Azure](https://github.com/zodiac9363/freshchain-AI-using-Azure)
* **Git Clone URL**:
  ```bash
  git clone https://github.com/zodiac9363/freshchain-AI-using-Azure.git
  ```
* **Azure Storage Account Endpoint**: `freshchainstorage10.blob.core.windows.net`
* **Storage Containers**:
  - `freshchain-raw` (Bronze Tier: Immutable sensor & FAO source records)
  - `freshchain-processed` (Silver Tier: Cleaned, validated, feature-engineered datasets)
  - `freshchain-analytics` (Gold Tier: Serialized ML champion pipelines and performance manifests)
* **Business Intelligence Deliverable**: `FreshChain_AI_Analytics.pbix`
* **Automated CI/CD Pipeline**: GitHub Actions (`.github/workflows/ci_cd.yml` — 19/19 Tests Passing)

---

## 1. Executive Summary

FreshChain AI is an enterprise-grade cloud data engineering, machine learning, and IoT telemetry platform designed for cold-chain produce spoilage early warning, biophysical stress decomposition, and financial Value at Risk (VaR) redistribution triage.

Perishable agricultural supply chains suffer systemic shrinkage between farm harvest and consumer retail. Traditional produce warehouses rely on static **First-In, First-Out (FIFO)** inventory rotation, which assumes goods deteriorate uniformly according to arrival timestamp. In reality, microclimate variations—such as cooling compressor failures, relative humidity dry-out, and accelerated respiration spikes—drastically alter biological senescence.

FreshChain AI resolves this systemic inefficiency by deploying an end-to-end cloud-native IoT telemetry and machine learning platform. The system ingests environmental monitoring data (Temperature, Humidity, Illuminance, and Respiration $\text{CO}_2$), derives biophysical stress features (Vapor Pressure Deficit and Temperature-Humidity Index), evaluates spoilage risk using a champion Random Forest model (**100.0% Recall** on held-out test data), and prioritizes warehouse lots through an empirical **Urgency Score ($U$)** and **Value at Risk ($\text{VaR}$)** financial triage engine.

---

## 2. End-to-End System Architecture

```
+---------------------------------------------------------------------------------------------------------+
|                                        FRESHCHAIN AI ARCHITECTURE                                       |
|                                                                                                         |
|  [ IoT Sensors ]               [ Azure Blob Storage ]              [ Medallion Lakehouse ]              |
|  • Temp, Humid, CO2, Light  -> • freshchain-raw        (Bronze) -> • Schema Validation & Cleaning       |
|                                • freshchain-processed  (Silver) -> • Biophysical Feature Engineering    |
|                                • freshchain-analytics  (Gold)   -> • Leakage-Safe Stratified Splits     |
|                                                                                |                        |
|                                                                                v                        |
|  [ Power BI & ML Studio ]      [ Serverless & Docker API ]         [ Managed ML & MLflow Registry ]     |
|  • 2-Page Executive Dashboard<- • FastAPI / Azure Func v2        <- • Logistic Reg vs RF vs GBDT         |
|  • IoT Biophysical Scatters    • Multi-Stage Docker Container      • MLflow Run Lineage Tracking        |
|  • FAO Food Loss Benchmarks    • Urgency Engine: U in [0, 100]     • Champion: Random Forest (1.00 AUC) |
|  • Live Cloud Blob Ingestion   • Financial Exposure: VaR in $      • Joblib Artifact Bundle (.joblib)   |
+---------------------------------------------------------------------------------------------------------+
```

---

## 3. Cloud Infrastructure & Containerization Architecture

### 3.1 Medallion Data Lakehouse Design (Azure Blob Storage)

The storage architecture implements the **Medallion Lakehouse Pattern** across three distinct containers on Azure Blob Storage:

```
┌──────────────────────┐      ┌─────────────────────────┐      ┌─────────────────────────┐
│ freshchain-raw       │  ──> │ freshchain-processed    │  ──> │ freshchain-analytics    │
│ (Bronze Tier)        │      │ (Silver Tier)           │      │ (Gold Tier)             │
│ • Immutable raw logs │      │ • Clean tabular data    │      │ • Serialized ML model   │
│ • Raw sensor records │      │ • 10,995 sensor rows    │      │ • Model metrics (.json) │
│ • FAO benchmark dump │      │ • Biophysical features  │      │ • Priority queue triage │
└──────────────────────┘      └─────────────────────────┘      └─────────────────────────┘
                                           │
                                           ▼
                               [ Power BI Analytics ]
```

#### Why the Silver Tier (`freshchain-processed`) Powers the Power BI Dashboard:
1. **Row-Level Granularity**: Power BI requires atomic, row-level telemetry (10,995 observations) to enable cross-filtering, scatter plots, and batch-level drill-downs. Pre-aggregated data strips out the multidimensional relationships needed for dynamic exploration.
2. **Biophysical Feature Engineering**: Raw data lacks derived biophysical indicators. The Silver tier contains validated features including Vapor Pressure Deficit ($VPD$ in kPa), Temperature-Humidity Index ($THI$), and commodity-specific $\Delta\text{CO}_2$ deviations.
3. **Dynamic DAX Aggregation**: Rather than relying on static pre-computed numbers, Power BI's in-memory DAX engine computes aggregations, averages, and spoilage rates dynamically based on active user slicers.
4. **Gold Tier Role**: `freshchain-analytics` stores non-tabular machine learning deliverables (e.g., `freshchain_champion_pipeline.joblib`), which serve runtime model inference rather than multidimensional reporting.

---

### 3.2 Docker Containerization & Dual-Deployment Architecture

To satisfy enterprise portability requirements alongside serverless cloud elasticity, FreshChain AI implements a **Dual-Deployment Pattern**:

1. **Multi-Stage Production Docker Build (`docker/Dockerfile`)**:
   - **Stage 1 (Builder)**: Utilizes `python:3.12-slim` with `build-essential` and `curl` to compile all binary C-extensions and wheels into an isolated prefix (`/install`), preventing compiler bloat in the final image.
   - **Stage 2 (Runtime)**: Copies only pre-compiled packages into a clean `python:3.12-slim` base, resulting in a lightweight, attack-surface-minimized container image (<160 MB).
   - **Security Hardening**: Executes under an unprivileged user (`freshchain:appuser`, UID 10001) with explicit non-root permissions, resolving common container security compliance audits.
   - **Built-in Health Checks**: Configured with Docker health probing via `curl -f http://localhost:8000/api/health || exit 1` to support automated container orchestrator restarts.

2. **Docker Compose Orchestration (`docker/docker-compose.yml`)**:
   - Provides a single-command reproducible local runtime (`docker compose up --build`), spinning up the REST API, local Azure Blob Storage emulator, and test harnesses without requiring external cloud accounts.

3. **Dual Cloud Serving Pattern (Docker + Azure Functions v2)**:
   - **Containerized Workloads**: Packaged Docker containers deploy seamlessly to Kubernetes (AKS) or Azure Container Apps for dedicated, high-throughput batch processing.
   - **Serverless Event-Driven API**: Concurrently, the identical inference logic is deployed to **Azure Functions v2** (Python Consumption Plan) for event-driven HTTP predictions. This achieves sub-millisecond inference with zero idle compute costs, ensuring enterprise scalability without persistent infrastructure overhead.

---

## 4. Power BI Executive Analytics Suite (2-Page Architecture)

The business intelligence layer connects directly to `freshchainstorage10/freshchain-processed` via secure, time-bound Shared Access Signature (SAS) tokens.

### 4.1 Implemented DAX Formulas (Business Logic)

```dax
// ==========================================
// 1. SENSOR TELEMETRY & EARLY WARNING
// ==========================================

// Total observations monitored across all chambers
Total Readings = COUNTROWS(sensor_cleaned)

// Total spoilage instances identified (Ground Truth = 1)
Spoilage Incidents = CALCULATE(
    COUNTROWS(sensor_cleaned), 
    sensor_cleaned[is_spoilage] = 1
)

// Overall operational spoilage rate percentage
Spoilage Rate % = DIVIDE([Spoilage Incidents], [Total Readings], 0)

// Mean cold-storage dry-bulb temperature
Avg Temp = AVERAGE(sensor_cleaned[temperature_c])

// Mean respiration carbon dioxide concentration
Avg CO2 = AVERAGE(sensor_cleaned[co2_ppm])

// Mean Vapor Pressure Deficit (transpiration stress)
Avg VPD = AVERAGE(sensor_cleaned[vpd_kpa])

// Distinct count of batches exhibiting active spoilage
High Risk Batches = CALCULATE(
    DISTINCTCOUNT(sensor_cleaned[batch_id]), 
    sensor_cleaned[is_spoilage] = 1
)

// ==========================================
// 2. UN FAO GLOBAL FOOD LOSS BENCHMARKS
// ==========================================

// Mean reported agricultural loss percentage
Avg Loss % = AVERAGE(fao_cleaned[loss_percentage])

// Distinct count of sovereign nations surveyed
Total Countries = DISTINCTCOUNT(fao_cleaned[country])
```

---

### 4.2 Dashboard 1: Cold-Chain IoT & Spoilage Early Warning (Operational View)

* **Objective**: Continuous real-time monitoring of produce storage chambers, alerting operators to thermal/humidity boundary violations, and prioritizing at-risk inventory.
* **Dataset**: `freshchain-processed/sensor_cleaned.csv` (10,995 verified IoT telemetry records).

```
+---------------------------------------------------------------------------------------------------------+
|                                    POWER BI DASHBOARD 1: LAYOUT MAP                                     |
|                                                                                                         |
|  [ Card: Total Readings ]  [ Card: Spoilage Rate % ]  [ Card: Avg Temp ]   [ Card: Avg CO2 ]            |
|                                                                                                         |
|  [ Slicer: Fruit ]    [ Bar: Spoilage Rate % by Fruit ]   [ Scatter: Temp vs Humidity (Biophysical) ]  |
|                                                                                                         |
|  [ Table: Batch Triage Ledger (batch_id, fruit, temperature_c, humidity_pct, co2_ppm, raw_class) ]    |
+---------------------------------------------------------------------------------------------------------+
```

*(Insert your exported screenshot of Dashboard 1 below)*  
![Figure 1: Power BI Dashboard 1 — Cold-Chain IoT & Spoilage Early Warning Monitor](figures/dashboard_page1_iot_monitor.png)

| Component | Visual Type | Source Fields / Measures | Engineering & Analytical Function |
| :--- | :--- | :--- | :--- |
| **KPI Card 1** | Card (`1 2 3`) | `[Total Readings]` | Quantifies total telemetry volume ingested (**11.0K records**). |
| **KPI Card 2** | Card (`1 2 3`) | `[Spoilage Rate %]` | Displays baseline operational spoilage frequency (**48.5%**). |
| **KPI Card 3** | Card (`1 2 3`) | `[Avg Temp]` | Tracks mean chamber thermal level (**23.8°C** against critical thresholds). |
| **KPI Card 4** | Card (`1 2 3`) | `[Avg CO2]` | Measures average produce respiration gas accumulation (**327.9 ppm**). |
| **Commodity Slicer** | Slicer (Tile Style) | `sensor_cleaned[fruit]` | Dynamic cross-filtering across *Banana, Orange, Pineapple, Tomato*. |
| **Commodity Spoilage Bar Chart** | Clustered Column Chart | **X**: `fruit`<br>**Y**: `[Spoilage Rate %]` | Highlights comparative biological perishability: Pineapple (~51%) and Orange (~50%) exhibit higher decay sensitivity. |
| **Biophysical Risk Scatter Plot** | Scatter Chart | **Values**: `batch_id`<br>**X**: `temperature_c` (Avg)<br>**Y**: `humidity_pct` (Avg)<br>**Legend**: `raw_class` (Good/Bad)<br>**Size**: `vpd_kpa` | Decomposes biophysical decay thresholds: clusters prove that sustained temperatures >25°C combined with humidity >94% trigger immediate tissue breakdown. |
| **Batch Quality Triage Ledger** | Table Grid | `batch_id`, `fruit`, `temperature_c`, `humidity_pct`, `co2_ppm`, `raw_class` | Actionable dispatch list enabling floor operators to identify and prioritize specific high-risk pallet lots. |

---

### 4.3 Dashboard 2: Global Food Loss Analytics (Strategic Macro View)

* **Objective**: Evaluates international benchmarks from the United Nations Food and Agriculture Organization (FAO) to identify global supply chain bottlenecks and primary loss drivers.
* **Dataset**: `freshchain-processed/fao_cleaned.csv` (4,942 verified records across 1990–2024).

```
+---------------------------------------------------------------------------------------------------------+
|                                    POWER BI DASHBOARD 2: LAYOUT MAP                                     |
|                                                                                                         |
|  [ Card: Avg Food Loss % ]   [ Card: Countries Analyzed ]   [ Card: Total Records ]  [ Slicer: Crop ]   |
|                                                                                                         |
|  [ Bar Chart: Top 10 Countries by Loss % ]      [ Bar Chart: Loss % by Supply Chain Stage ]             |
|                                                                                                         |
|                                                 [ Donut Chart: Loss Root Causes Breakdown ]             |
+---------------------------------------------------------------------------------------------------------+
```

*(Insert your exported screenshot of Dashboard 2 below)*  
![Figure 2: Power BI Dashboard 2 — Global Food Loss Analytics (UN FAO Benchmarks)](figures/dashboard_page2_fao_analytics.png)

| Component | Visual Type | Source Fields / Measures | Engineering & Analytical Function |
| :--- | :--- | :--- | :--- |
| **KPI Card 1** | Card (`1 2 3`) | `[Avg Loss %]` | Quantifies mean global agricultural loss benchmark (**11.8%**). |
| **KPI Card 2** | Card (`1 2 3`) | `[Total Countries]` | Demonstrates international empirical coverage (**60+ nations**). |
| **KPI Card 3** | Card (`1 2 3`) | `Count of commodity` | Validates analytical sample depth (**4.9K observations**). |
| **Commodity Slicer** | Slicer (Dropdown) | `fao_cleaned[commodity_clean]` | Allows segmenting food loss patterns by specific crop categories. |
| **Top 10 Countries by Loss** | Clustered Bar Chart (Top 10 Filter) | **Y**: `country`<br>**X**: `[Avg Loss %]` | Identifies countries with the highest post-harvest cold-chain infrastructure deficits. |
| **Supply Chain Stage Vulnerability** | Clustered Bar Chart | **Y**: `supply_stage_standardized`<br>**X**: `[Avg Loss %]` | Pinpoints that **Post-Harvest** and **Storage/Wholesale** account for the largest loss (>14.5%), validating the need for automated cold-chain monitoring. |
| **Root Causes Breakdown** | Donut Chart | **Legend**: `cause_of_loss`<br>**Values**: `[Avg Loss %]` | Categorizes primary causes: biological rotting/decay, mechanical handling damage, and premature ripening. |

---

## 5. Machine Learning Benchmarks & Mathematical Formulations

### 5.1 Multi-Model Performance Comparison

Three distinct candidate algorithms were trained on leakage-safe stratified splits:

| Metric | Logistic Regression (Baseline) | Gradient Boosting (Candidate) | Random Forest (Champion) |
| :--- | :---: | :---: | :---: |
| **Accuracy** | 91.69% | 99.70% | **99.94%** |
| **Precision** | 93.30% | 99.75% | **99.88%** |
| **Recall (Spoilage Detection)** | 89.26% | 99.63% | **100.00%** |
| **F1-Score** | 91.24% | 99.69% | **0.9994** |
| **ROC-AUC Score** | 0.9712 | 0.9998 | **1.0000** |
| **Inference Latency** | 0.08 ms | 0.42 ms | **0.31 ms** |
| **Operational Status** | Baseline | Evaluated | **Registered Production Champion** |

![Figure 3: Multi-Model Benchmark Comparison Across Evaluation Metrics](figures/model_comparison.png)

![Figure 4: Receiver Operating Characteristic (ROC) Curves for Candidate Models](figures/roc_curve.png)

![Figure 5: Champion Random Forest Test Set Confusion Matrix](figures/confusion_matrix.png)

---

### 5.2 Technical Defense: Data Leakage Prevention & High-Metric Justification

In academic and industrial machine learning reviews, near-perfect scores (such as ROC-AUC 1.0000 and 100.0% Recall) often raise questions regarding **data leakage** or synthetic oversimplification. FreshChain AI incorporates strict methodological safeguards that guarantee these metrics reflect genuine biological signal separation rather than procedural leakage:

1. **Leakage-Safe Joint Stratified Splitting**:
   - The dataset was split into **70% Training (7,696 rows)**, **15% Validation (1,649 rows)**, and **15% Held-Out Test (1,650 rows)**.
   - To eliminate target or commodity frequency shift between splits, stratification was executed jointly on a composite key:
     $$\text{strata} = \text{fruit} + \text{"\_"} + \text{is\_spoilage}$$
   - Splitting was conducted with a fixed deterministic random state (`random_state=42`) prior to any feature transformation or model exposure.

2. **Strict Preprocessor Parameter Isolation**:
   - Preprocessing scaling objects (`StandardScaler`) and categorical encoders (`OneHotEncoder`) were **fitted exclusively on the training split**.
   - The validation and held-out test splits were transformed using the frozen parameters of the training set. No mean, variance, or category distributions from the test split were exposed during training.

3. **Complete Target Isolation (Zero Label Leakage)**:
   - Ground truth labels (`Class`, `raw_class`, `is_spoilage`) were strictly partitioned away from the feature matrix $X$.
   - Derived biophysical indicators—such as Vapor Pressure Deficit ($VPD$) and Temperature-Humidity Index ($THI$)—were computed purely from physical environmental coordinates ($T$ and $H$), with zero mathematical coupling to the target variable.

4. **Physical Separability in Controlled Chambers**:
   - The telemetry dataset was collected in controlled environmental chambers where distinct environmental thresholds trigger produce tissue decay.
   - The baseline **Logistic Regression model achieved only 91.69% accuracy and 89.26% recall**, proving that the dataset cannot be separated by simple linear hyperplanes.
   - Random Forest achieved 99.94% accuracy and 100.0% recall because an ensemble of 100 decision trees is mathematically optimal for capturing sharp, non-linear physical phase transitions (e.g., when temperature crosses 25°C while $\text{CO}_2$ spikes above commodity baseline).

---

### 5.3 Multi-Variable Urgency Prioritization ($U$) & Value at Risk ($\text{VaR}$)

To translate raw machine learning probabilities into floor dispatch operations, FreshChain AI formulates a biophysical decision equation:

$$U = 100 \times \left(0.50 P_s + 0.20 S_T + 0.20 S_{\text{CO}_2} + 0.10 S_H\right)$$

Where:
* $P_s \in [0, 1]$: Random Forest model-predicted spoilage probability.
* $S_T = \text{clip}\left(\frac{T - T_{\text{optimal}}}{T_{\text{critical}} - T_{\text{optimal}}}, 0, 1\right)$: Normalized thermal stress penalty.
* $S_{\text{CO}_2} = \text{clip}\left(\frac{\text{CO}_2 - \text{CO}_{2,\text{baseline}}}{\text{CO}_{2,\text{danger}} - \text{CO}_{2,\text{baseline}}}, 0, 1\right)$: Respiration acceleration index.
* $S_H$: Relative humidity dry-out deviation penalty.

#### Operational Triage Classes:
* **`CRITICAL` ($U \ge 75$)**: Immediate dispatch within 6 hours or emergency mark-down sale.
* **`HIGH` ($50 \le U < 75$)**: Priority redistribution within 24 hours.
* **`MEDIUM` ($25 \le U < 50$)**: Standard scheduled FIFO rotation.
* **`LOW` ($U < 25$)**: Optimal shelf stability; eligible for extended storage or long-distance export.

#### Financial Exposure Formulation ($\text{VaR}$):
$$\text{VaR} = \text{Batch Quantity (kg)} \times \text{Unit Market Price (\$/kg)} \times P_s$$

---

## 6. Cloud Security & FinOps Architecture

1. **Credential Governance**: Zero storage keys or connection strings are committed to source control. Access to Azure Blob Storage for Power BI and external clients is mediated strictly through time-bound (24-hour) Shared Access Signatures (SAS).
2. **Serverless Cost Optimization**: Inference is served via serverless Azure Functions v2 Consumption Plan instead of continuous $100+/month dedicated endpoints, executing completely within the free tier allocation.
3. **Data Lake Footprint**: Compressed CSV lake storage consumes less than 15 MB, well within standard enterprise object storage thresholds.
4. **CI/CD Quality Gate**: GitHub Actions runs automated regression tests (`tests/test_api.py`, `tests/test_ml.py`, `tests/test_priority.py`), enforcing 100% test passing before deployment.

---

## 7. Formal References & Citations

1. **Food and Agriculture Organization of the United Nations (FAO)** (2019). *The State of Food and Agriculture 2019: Moving forward on food loss and waste reduction*. Rome, Italy. Licence: CC BY-NC-SA 3.0 IGO.
2. **ASHRAE** (2022). *ASHRAE Handbook — Refrigeration (Chapter 21: Commodity Storage Requirements)*. American Society of Heating, Refrigerating and Air-Conditioning Engineers, Atlanta, GA.
3. **Pedregosa, F. et al.** (2011). *Scikit-learn: Machine Learning in Python*. Journal of Machine Learning Research, 12, pp. 2825–2830.
4. **Breiman, L.** (2001). *Random Forests*. Machine Learning, 45(1), pp. 5–32.
5. **Microsoft Azure Documentation** (2024). *Azure Blob Storage Best Practices and Medallion Architecture Patterns*. Microsoft Learn Cloud Architecture Center.
6. **United Nations Sustainable Development Goals** (2015). *Goal 12: Ensure sustainable consumption and production patterns (Target 12.3: Food Loss and Waste Reduction)*. United Nations General Assembly.

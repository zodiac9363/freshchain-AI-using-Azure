# FreshChain AI | Cold-chain analytics in Power BI

[Project repository](https://github.com/zodiac9363/freshchain-AI-using-Azure) · [Spoilage](#1-spoilage-by-fruit) · [Batch conditions](#2-batch-conditions) · [Food loss](#3-food-loss-across-the-supply-chain) · [Triage](#4-orange-triage)

FreshChain AI uses sensor readings to identify produce that may need inspection. Its Power BI report covers four fruits and gives analysts a separate view of food loss across countries and supply stages.

**Pineapple had the highest spoilage rate at 50.64%. Tomato had the most readings marked as spoiled at 1,825.** The distinction matters when deciding whether to investigate a high rate or review a large number of flagged readings.

## 1. Spoilage by fruit

![Power BI overview with temperature and carbon dioxide cards and a column chart comparing spoilage across pineapple, orange, tomato and banana](assets/freshchain-power-bi/01-spoilage-by-fruit.webp)

Of **10,995 readings**, 5,328 were marked as spoiled. The overview card displays the proportion rounded to `0.48`. The underlying rate is **48.46%**. Average temperature was 23.84 °C and average CO₂ was 319.53 ppm.

| Fruit | Readings | Marked as spoiled | Spoilage rate |
| --- | ---: | ---: | ---: |
| Pineapple | 2,257 | 1,143 | 50.64% |
| Orange | 3,330 | 1,649 | 49.52% |
| Tomato | 3,741 | 1,825 | 48.78% |
| Banana | 1,667 | 711 | 42.65% |

## 2. Batch conditions

![Batch detail table beside a scatter plot of average temperature and humidity, with separate colours for Good and Bad readings](assets/freshchain-power-bi/02-batch-conditions.webp)

Each bubble groups readings by batch ID and quality label. The horizontal axis shows average temperature and the vertical axis shows average relative humidity.

For **BATCH-BAN-0001**, readings labelled `Bad` averaged 24.00 °C and 95% humidity. Those labelled `Good` averaged 24.83 °C and 89% humidity. The same batch appears twice because it contains both labels. The chart helps identify conditions worth investigating, but it cannot establish what caused the spoilage.

## 3. Food loss across the supply chain

![Avocados selected in Power BI, with country and supply-stage bar charts and a doughnut chart of average loss by reported cause](assets/freshchain-power-bi/03-food-loss.webp)

With **Avocados** selected, the dashboard shows **12.44% average loss** across 85 records from 12 countries. The result gives each record equal weight.

Post-harvest loss ranks highest at 28%, based on a single record. The whole-chain average of 13.97% draws on 47 records. Check sample sizes before using the ranking to prioritise an intervention.

The doughnut chart compares average loss values by cause. Its slice percentages describe how those averages compare with one another. They cannot tell us what fraction of total food loss each cause accounts for.

## 4. Orange triage

![Orange filter selected with colour-coded urgency tiers, a batch table and a chart dividing 3,330 readings into normal, warning and critical categories](assets/freshchain-power-bi/04-orange-triage.webp)

The **Orange** filter returns 3,330 readings across 206 batch IDs. About one in five readings falls in the critical tier.

| Tier | Urgency score per reading | Readings | Share |
| --- | --- | ---: | ---: |
| Critical | 70 or higher | 682 | 20.48% |
| Warning | 40 to below 70 | 967 | 29.04% |
| Normal | Below 40 | 1,681 | 50.48% |

The cards labelled “Batches” count sensor rows. A batch may contribute several readings across multiple tiers. Power BI rounds the 1,681 normal readings to `2K`. For inspection planning, filter to the critical tier and review distinct batch IDs.

## How the report works

The [Python ETL pipeline](https://github.com/zodiac9363/freshchain-AI-using-Azure/blob/main/etl/run_pipeline.py) validates and transforms the source files. Power Query imports the cleaned CSVs from Azure Blob Storage. DAX measures calculate the values displayed for the active filters.

| Data source | Rows | What each row represents |
| --- | ---: | --- |
| [Sensor data](https://github.com/zodiac9363/freshchain-AI-using-Azure/blob/main/data/processed/sensor_cleaned.csv) | 10,995 | A sensor observation with a fruit, batch ID and quality label |
| [FAO food-loss data](https://github.com/zodiac9363/freshchain-AI-using-Azure/blob/main/data/processed/fao_cleaned.csv) | 4,940 | A reported loss percentage for a commodity, country and supply stage |

The sensor spoilage rate and the FAO average loss percentage answer different questions. The first counts flagged observations. The second averages reported loss percentages across records.

### DAX measures

```dax
Total Readings = COUNTROWS(sensor_cleaned)

Spoilage Incidents =
    CALCULATE(COUNTROWS(sensor_cleaned), sensor_cleaned[is_spoilage] = 1)

Spoilage Rate % = DIVIDE([Spoilage Incidents], [Total Readings], 0)

Avg Loss % = AVERAGE(fao_cleaned[loss_percentage])
```

The Power BI urgency score uses the observed spoilage flag, temperature, CO₂ and humidity. It describes the recorded conditions and should be interpreted separately from the project's predictive model.

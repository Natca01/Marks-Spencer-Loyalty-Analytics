# M&S Sparks Loyalty: Enterprise Data Pipeline & Analytics

### 🚀 Project Overview
Developed an end-to-end data ecosystem replicating **Marks & Spencer’s (M&S)** Sparks loyalty program. The project bridges local Python development with Google Cloud (BigQuery) to identify customer churn and tier performance.

### 🛠️ Technical Stack
* **Python (PyCharm):** Synthetic data generation (10k+ records) using `Faker` and `Pandas`.
* **Google Cloud (BigQuery):** Architected a **Star Schema** with partitioned/clustered tables.
* **SQL:** Advanced analytics using Window Functions and conditional aggregations (`COUNTIF`).
* **Automation:** Engineered a programmatic ingestion pipeline via **Service Account** authentication.

### 📈 Business Impact (The "Insights")
* **Tier Misalignment:** Identified that 'Standard' members in the Food department are out-earning 'Gold' members by **27%**, signaling a need for tier-exclusive incentives.
* **Risk Mitigation:** Flagged **4 high-value (Gold)** customers as "At-Risk" due to low point accumulation, enabling targeted retention.
* **Efficiency:** Automated the ingestion process, reducing manual data entry requirements by **100%**.
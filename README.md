# PNR Data Validation & Upsert ETL Pipeline

## 🚀 Project Overview
This project is a modular **PySpark ETL Pipeline** designed to process airline Passenger Name Record (PNR) data. It migrates traditional SQL-based AWS Glue jobs into a scalable, object-oriented PySpark framework. 

The pipeline handles:
1. **Data Validation:** Identifying and separating Adult and Infant passenger records.
2. **Quality Checks:** Filtering invalid PNRs based on specific business rules.
3. **Upsert Logic:** Efficiently updating existing records and inserting new ones into the target data warehouse (Redshift).
4. **Archiving:** Unloading processed data into S3 in Parquet format for long-term storage.

---

## 🏗️ Project Structure
```text
pnr_etl_project/
├── config/             # YAML configurations for environments
├── data/               # Local mock data for testing
├── src/                # Source code
│   ├── jobs/           # ETL Logic (Validation & Creation)
│   └── utils/          # Spark & Logging utilities
├── tests/              # Unit tests for business logic
└── requirements.txt    # Python dependencies
# CMA Week 4 Log: Data Fundamentals, Cloud, Data Warehousing, ETL

## Weekly Epic

**From Cloud to Data Pipeline:** This week transitions trainees from database fundamentals into the modern data ecosystem. Starting with cloud computing concepts and major providers (AWS, Azure, GCP), they learn where data lives in the cloud. Big Data fundamentals introduce the scale and variety of modern data challenges. Data Warehousing concepts teach the difference between operational and analytical systems, culminating in hands-on BigQuery experience. Data modeling dives deep into dimensional design (Star/Snowflake schemas) and Slowly Changing Dimensions. The week closes with ETL/ELT pipeline fundamentals—the arteries of data engineering. By Friday, trainees will understand the full data journey from source to warehouse, rounded out with an introduction to FastAPI to understand how to build simple APIs to interact with data.

## Naming Convention

| Type | Prefix | Example |
|------|--------|---------|
| Written Content | `c` | `c153-topic-name.md` |
| Instructor Demo | `d` | `d024-name.md` |
| Trainee Exercise | `e` | `e016-name.md` |

## Content Numbering Reference

| Day | Content Range | Count |
|-----|---------------|-------|
| Monday | c153-c164 | 12 |
| Tuesday | c165-c175 | 11 |
| Wednesday | c176-c191 | 16 |
| Thursday | c192-c201 | 10 |
| Friday | c202-c210, c241-c246 | 15 |
| **Total** | c153-c210, c241-c246 | **64** |

---

## 1-Monday

### Written Content

- [x] Create `c153-cloud-computing-definition.md`: Define cloud computing, on-premise vs cloud, and the value proposition.
- [x] Create `c154-cloud-computing-model-types.md`: Cover deployment models (Public, Private, Hybrid, Multi-cloud).
- [x] Create `c155-cloud-computing-service-types.md`: Explain IaaS, PaaS, SaaS with examples and use cases.
- [x] Create `c156-iaas-deep-dive.md`: Infrastructure as a Service detailed concepts (compute, storage, networking).
- [x] Create `c157-paas-deep-dive.md`: Platform as a Service concepts (managed services, developer focus).
- [x] Create `c158-saas-deep-dive.md`: Software as a Service concepts (end-user applications, subscription model).
- [x] Create `c159-cloud-challenges.md`: Cover security, compliance, vendor lock-in, cost management challenges.
- [x] Create `c160-cloud-pricing-models.md`: Explain pay-as-you-go, reserved instances, spot pricing, cost optimization.
- [x] Create `c161-aws-data-services.md`: Overview of AWS data services (S3, RDS, Redshift, Glue, Athena).
- [x] Create `c162-azure-data-services.md`: Overview of Azure data services (Blob Storage, SQL Database, Synapse, Data Factory).
- [x] Create `c163-gcp-data-services.md`: Overview of GCP data services (Cloud Storage, BigQuery, Dataflow, Pub/Sub).
- [x] Create `c164-cloud-provider-comparison.md`: Compare AWS, Azure, GCP for data workloads.

### Instructor Demo

- [x] Create `d024-cloud-overview.md`: Visual walkthrough of cloud concepts with provider console tours.
- [x] Create `d025-gcp-setup.md`: Demo creating a GCP project, enabling BigQuery, navigating the console.

### Trainee Exercise

- [x] Create `e016-cloud-provider-comparison.md`: Research and compare cloud provider data services for a given scenario.

---

## 2-Tuesday

### Written Content

- [x] Create `c165-big-data-fundamentals.md`: Introduction to Big Data, the 5 V's (Volume, Velocity, Variety, Veracity, Value).
- [x] Create `c166-components-of-big-data.md`: Cover storage, processing, analytics, and visualization components.
- [x] Create `c167-big-data-architecture.md`: Explain Lambda and Kappa architectures, batch vs stream processing.
- [x] Create `c168-big-data-benefits.md`: Business value, competitive advantages, data-driven decision making.
- [x] Create `c169-big-data-challenges.md`: Scalability, data quality, security, talent gap, infrastructure costs.
- [x] Create `c170-data-lifecycle-stages.md`: Cover ingestion, storage, processing, analysis, visualization, archival.
- [x] Create `c171-structured-data.md`: Define structured data, examples (RDBMS, spreadsheets), characteristics.
- [x] Create `c172-semi-structured-data.md`: Define semi-structured data (JSON, XML, YAML), use cases.
- [x] Create `c173-unstructured-data.md`: Define unstructured data (text, images, video), storage challenges.
- [x] Create `c174-data-types-comparison.md`: Compare structured, semi-structured, unstructured data handling.
- [x] Create `c175-file-types-overview.md`: Cover CSV, JSON, Parquet, Avro, ORC formats and when to use each.

### Instructor Demo

- [x] Create `d026-data-formats.md`: Hands-on demo working with different file formats (CSV, JSON, Parquet) in Python.

### Trainee Exercise

- [x] Create `e017-data-classification.md`: Classify datasets and recommend appropriate storage/processing approaches.

---

## 3-Wednesday

### Written Content

- [x] Create `c176-data-warehousing-introduction.md`: Define data warehousing, history, and role in analytics.
- [x] Create `c177-data-store-vendors.md`: Overview of major DWH vendors (Snowflake, Redshift, BigQuery, Synapse).
- [x] Create `c178-oltp-systems.md`: Explain OLTP (Online Transaction Processing), characteristics, use cases.
- [x] Create `c179-olap-systems.md`: Explain OLAP (Online Analytical Processing), characteristics, use cases.
- [x] Create `c180-oltp-vs-olap.md`: Detailed comparison of OLTP and OLAP systems.
- [x] Create `c181-what-is-bigquery.md`: What is BigQuery, serverless architecture, key features.
- [x] Create `c182-bigquery-datasets-tables.md`: BigQuery datasets, table types, external tables.
- [x] Create `c183-bigquery-data-types.md`: BigQuery data types including ARRAY, STRUCT, complex types.
- [x] Create `c184-bigquery-sql-basics.md`: Basic SQL querying in BigQuery.
- [x] Create `c185-bigquery-functions.md`: BigQuery string, date, aggregate, window functions.
- [x] Create `c186-bigquery-loading-data.md`: Methods for loading data into BigQuery.
- [x] Create `c187-bigquery-partitioning-clustering.md`: Partitioning and clustering strategies.
- [x] Create `c188-bigquery-query-optimization.md`: Query optimization techniques.
- [x] Create `c189-bigquery-cost-management.md`: Cost management and monitoring.
- [x] Create `c190-bigquery-best-practices.md`: BigQuery best practices compilation.
- [x] Create `c191-bigquery-python-integration.md`: BigQuery Python client library usage.

### Instructor Demo

- [x] Create `d027-bigquery-intro.md`: Demo BigQuery setup, creating datasets, loading data.
- [x] Create `d028-bigquery-queries.md`: Live demo of basic and advanced BigQuery SQL.

### Trainee Exercise

- [x] Create `e018-bigquery-lab.md`: Hands-on BigQuery lab: create dataset, load data, run queries.

---

## 4-Thursday

### Written Content

- [x] Create `c192-dimensional-modeling-intro.md`: Introduction to dimensional modeling, Kimball methodology.
- [x] Create `c193-star-schema.md`: Explain Star Schema design, fact tables, dimension tables.
- [x] Create `c194-snowflake-schema.md`: Explain Snowflake Schema, normalized dimensions, trade-offs.
- [x] Create `c195-fact-tables.md`: Fact table types: transaction, periodic snapshot, accumulating.
- [x] Create `c196-dimension-tables.md`: Dimension table design, surrogate keys, patterns.
- [x] Create `c197-slowly-changing-dimensions.md`: SCD Types 1, 2, 3 with examples.
- [x] Create `c198-measures-aggregations.md`: Additive, semi-additive, non-additive measures.
- [x] Create `c199-conformed-dimensions.md`: Conformed dimensions for cross-process analysis.
- [x] Create `c200-galaxy-schema.md`: Galaxy schema with multiple fact tables.
- [x] Create `c201-data-modeling-best-practices.md`: Data modeling best practices compilation.

### Instructor Demo

- [x] Create `d029-dimensional-modeling.md`: Live design of a Star Schema for a business scenario.
- [x] Create `d030-scd-implementation.md`: Demo implementing SCD Type 2 in SQL.

### Trainee Exercise

- [x] Create `e019-dimensional-design.md`: Design a Star Schema for a given business case (Collaborative Project).

---

## 5-Friday

### Written Content

- [x] Create `c202-etl-pipeline-concepts.md`: Define ETL, the three stages, batch vs streaming.
- [x] Create `c203-elt-vs-etl.md`: Compare ETL and ELT, when to use each approach.
- [x] Create `c204-data-extraction-techniques.md`: Full, incremental extraction, CDC patterns.
- [x] Create `c205-data-transformation-patterns.md`: Cleaning, standardization, enrichment, aggregation.
- [x] Create `c206-data-loading-strategies.md`: Full refresh, append, upsert, merge patterns.
- [x] Create `c207-data-quality-pipelines.md`: Data quality validation in pipelines.
- [x] Create `c208-pipeline-orchestration.md`: DAGs, scheduling, Airflow, orchestration concepts.
- [x] Create `c209-pipeline-monitoring-logging.md`: Monitoring, logging, alerting best practices.
- [x] Create `c210-etl-elt-best-practices.md`: ETL/ELT best practices compilation.
- [x] Create `c241-fastapi-introduction.md`: What is FastAPI, key features, ASGI vs WSGI with Uvicorn.
- [x] Create `c242-fastapi-routes.md`: Creating a basic app, `@app.get("/")`, decorators, and routing.
- [x] Create `c243-fastapi-parameters.md`: Handling Path and Query parameters with type hinting.
- [x] Create `c244-fastapi-pydantic.md`: Data validation with Pydantic `BaseModel` for request bodies.
- [x] Create `c245-fastapi-docs.md`: Automatic documentation with Swagger UI (/docs) and ReDoc.
- [x] Create `c246-fastapi-data-integration.md`: Concept of returning warehouse data via API endpoints.

### Instructor Demo

- [x] Create `d031-etl-pipeline.md`: Build a simple ETL pipeline from source to BigQuery.
- [x] Create `d032-bigquery-scheduled.md`: Demo BigQuery scheduled queries and data transfers.
- [ ] Create `d039-fastapi-basics.md`: Live demo of a FastAPI server with routes, parameters, and Swagger tooling.

### Trainee Exercise

- [x] Create `e020-pipeline-design.md`: Design and implement an ELT pipeline to BigQuery.
- [ ] Create `e025-fastapi-api.md`: Build a simple FastAPI to serve static/mock data for an endpoint.

---

## Progress Summary

| Type | Total | Completed | Remaining |
|------|-------|-----------|-----------|
| Written Content | 64 | 64 | 0 |
| Instructor Demo | 10 | 9 | 1 |
| Trainee Exercise | 6 | 5 | 1 |
| **Total** | **80** | **78** | **2** |

## Notes

- **Content ID continuation**: Written content starts at c153 (continuing from Week 3's c075-c152)
- **Demo ID continuation**: Demos start at d024 (continuing from Week 3's d015-d023)
- **Exercise ID continuation**: Exercises start at e016 (continuing from Week 3's e011-e015)
- **BigQuery focus**: Wednesday and Friday heavily feature GCP BigQuery as the primary hands-on tool
- **Thursday Collaborative Project**: Dimensional Design exercise follows the Thursday Protocol
- **Prerequisites**: Assumes completion of Week 3 SQL content

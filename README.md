# AWS Glue + Athena ETL Pipeline

> Portfolio project by Naresh Pooskuri, Data Engineer. Built with sample data to demonstrate production-style data engineering patterns.

## Problem

Raw event files in S3 contain duplicates and null users, and are expensive to query in CSV form.

## Solution

An AWS Glue (PySpark) job cleans and deduplicates events and writes date-partitioned Parquet to a curated S3 bucket, which Amazon Athena queries serverlessly. Terraform provisions buckets, the Glue job, IAM role, and catalog database. A local mode supports testing.

## Architecture

```mermaid
flowchart LR
    A[S3 raw events] --> B[AWS Glue ETL]
    B --> C[S3 curated Parquet]
    C --> D[Glue Data Catalog]
    D --> E[Amazon Athena]
```

## Tech Stack

AWS Glue, Amazon Athena, S3, PySpark, Terraform, Python, SQL

## How to Run

```bash
python src/glue_job.py
pytest
cd terraform && terraform init && terraform apply
```

## Sample Output

```text
Wrote 3 curated events
```

## Author

Naresh Pooskuri — Data Engineer

- GitHub: https://github.com/nareshpooskuri
- LinkedIn: https://linkedin.com/in/naresh-pooskuri-202357200

"""AWS Glue ETL job (with a local pandas mode for testing).

Reads raw events from S3, cleans/deduplicates, writes partitioned
Parquet to the curated bucket for Athena querying.
"""
import os
import sys


def clean(rows):
    cleaned = {}
    for row in rows:
        if not row["user_id"] or not row["event_type"]:
            continue
        cleaned[row["event_id"]] = row
    return list(cleaned.values())


def run_local(input_path="data/events.csv", out_path="out/events_curated.csv"):
    import csv
    with open(input_path, newline="") as fh:
        rows = clean(list(csv.DictReader(fh)))
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return rows


def run_glue():
    from awsglue.context import GlueContext
    from awsglue.job import Job
    from awsglue.utils import getResolvedOptions
    from pyspark.context import SparkContext
    args = getResolvedOptions(sys.argv, ["JOB_NAME", "input_path", "output_path"])
    glue = GlueContext(SparkContext())
    job = Job(glue)
    job.init(args["JOB_NAME"], args)
    df = glue.create_dynamic_frame.from_options(
        connection_type="s3", connection_options={"paths": [args["input_path"]]}, format="csv",
        format_options={"withHeader": True},
    ).toDF().dropna(subset=["user_id", "event_type"]).dropDuplicates(["event_id"])
    df.write.mode("overwrite").partitionBy("event_date").parquet(args["output_path"])
    job.commit()


if __name__ == "__main__":
    if "--JOB_NAME" in sys.argv:
        run_glue()
    else:
        print(f"Wrote {len(run_local())} curated events")

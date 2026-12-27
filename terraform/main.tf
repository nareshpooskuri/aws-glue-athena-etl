terraform {
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.0" }
  }
}

provider "aws" { region = var.region }

variable "region" { default = "us-east-1" }
variable "bucket_prefix" { default = "naresh-data" }

resource "aws_s3_bucket" "raw" { bucket = "${var.bucket_prefix}-raw" }
resource "aws_s3_bucket" "curated" { bucket = "${var.bucket_prefix}-curated" }

resource "aws_glue_catalog_database" "analytics" { name = "analytics" }

resource "aws_iam_role" "glue" {
  name = "glue-etl-role"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{ Effect = "Allow", Principal = { Service = "glue.amazonaws.com" }, Action = "sts:AssumeRole" }]
  })
}

resource "aws_glue_job" "events_etl" {
  name     = "events-etl"
  role_arn = aws_iam_role.glue.arn
  command {
    name            = "glueetl"
    script_location = "s3://${aws_s3_bucket.raw.bucket}/scripts/glue_job.py"
    python_version  = "3"
  }
  default_arguments = {
    "--input_path"  = "s3://${aws_s3_bucket.raw.bucket}/events/"
    "--output_path" = "s3://${aws_s3_bucket.curated.bucket}/events/"
  }
}

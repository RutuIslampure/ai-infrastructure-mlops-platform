terraform {
  required_version = ">= 1.5.0"
}

provider "aws" {
  region = "ap-south-1"
}

resource "aws_s3_bucket" "mlops_artifacts" {
  bucket = "ai-mlops-artifacts-demo-2026"

  tags = {
    Name        = "AI MLOps Model Artifacts"
    Environment = "Development"
    Project     = "AI Infrastructure MLOps Platform"
  }
}
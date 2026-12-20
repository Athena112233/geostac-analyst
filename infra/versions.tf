terraform {
  required_version = ">= 1.6"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 6.0"
    }
  }
  # Uncomment after creating the state bucket (see infra/README.md):
  # backend "gcs" {
  #   bucket = "YOUR_PROJECT_ID-tfstate"
  #   prefix = "geostac"
  # }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

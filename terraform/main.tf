terraform {
  required_version = ">= 1.0"
}

provider "google" {
  project = "demo-project"
  region  = "europe-west1"
}

resource "google_bigquery_dataset" "dwh" {
  dataset_id = "dwh"
  location   = "EU"
}

resource "google_storage_bucket" "raw_data" {
  name     = "demo-raw-data-bucket"
  location = "EU"
}


terraform {
  required_version = ">= 1.5.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

module "dev_environment" {
  count      = var.environment == "dev" ? 1 : 0
  source     = "./environments/dev"
  project_id = var.project_id
  region     = var.region
}

module "prod_environment" {
  count      = var.environment == "prod" ? 1 : 0
  source     = "./environments/prod"
  project_id = var.project_id
  region     = var.region
}

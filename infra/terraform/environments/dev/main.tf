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

module "networking" {
  source       = "../../modules/networking"
  project_id   = var.project_id
  region       = var.region
  network_name = "socratic-dev-vpc"
  subnet_cidr  = "10.10.0.0/20"
}

module "confidential_space" {
  source       = "../../modules/confidential_space"
  project_id   = var.project_id
  region       = var.region
  zone         = var.zone
  machine_type = "n2d-standard-8"
  network_id   = module.networking.network_id
  subnet_id    = module.networking.subnet_id
}

module "gpu_pools" {
  source         = "../../modules/gpu_pools"
  project_id     = var.project_id
  region         = var.region
  zone           = var.zone
  gpu_type       = "nvidia-l4"
  gpu_count      = 1
  machine_type   = "g2-standard-8"
  instance_count = 1
  network_id     = module.networking.network_id
  subnet_id      = module.networking.subnet_id
}

module "milvus_cluster" {
  source     = "../../modules/milvus_cluster"
  project_id = var.project_id
  region     = var.region
  zone       = var.zone
  network_id = module.networking.network_id
  subnet_id  = module.networking.subnet_id
}

module "event_streaming" {
  source     = "../../modules/event_streaming"
  project_id = var.project_id
  region     = var.region
  zone       = var.zone
  network_id = module.networking.network_id
  subnet_id  = module.networking.subnet_id
}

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
  network_name = "socratic-prod-vpc"
  subnet_cidr  = "10.20.0.0/20"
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
  gpu_type       = "nvidia-tesla-a100"
  gpu_count      = 1
  machine_type   = "a2-highgpu-1g"
  instance_count = 2
  network_id     = module.networking.network_id
  subnet_id      = module.networking.subnet_id
}

module "milvus_cluster" {
  source       = "../../modules/milvus_cluster"
  project_id   = var.project_id
  region       = var.region
  zone         = var.zone
  machine_type = "n2-standard-8"
  network_id   = module.networking.network_id
  subnet_id    = module.networking.subnet_id
}

module "event_streaming" {
  source       = "../../modules/event_streaming"
  project_id   = var.project_id
  region       = var.region
  zone         = var.zone
  machine_type = "n2-standard-8"
  network_id   = module.networking.network_id
  subnet_id    = module.networking.subnet_id
}

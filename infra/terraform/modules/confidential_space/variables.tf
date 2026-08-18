variable "project_id" {
  description = "GCP Project ID"
  type        = string
}

variable "region" {
  description = "GCP Region"
  type        = string
  default     = "us-central1"
}

variable "zone" {
  description = "GCP Zone"
  type        = string
  default     = "us-central1-a"
}

variable "machine_type" {
  description = "Confidential VM Machine Type (must support SEV-SNP, e.g. n2d-standard-8)"
  type        = string
  default     = "n2d-standard-8"
}

variable "network_id" {
  description = "VPC Network ID"
  type        = string
}

variable "subnet_id" {
  description = "VPC Subnet ID"
  type        = string
}

variable "enclave_image" {
  description = "Confidential Space container image"
  type        = string
  default     = "gcr.io/confidentialspace-images/confidential-space:latest"
}

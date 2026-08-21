variable "project_id" {
  description = "GCP Project ID for development"
  type        = string
  default     = "sih-socratic-dev"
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

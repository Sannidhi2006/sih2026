variable "environment" {
  description = "Target deployment environment (dev or prod)"
  type        = string
  default     = "dev"
}

variable "project_id" {
  description = "GCP Project ID"
  type        = string
  default     = "sih-socratic-engine"
}

variable "region" {
  description = "Primary GCP Region"
  type        = string
  default     = "us-central1"
}

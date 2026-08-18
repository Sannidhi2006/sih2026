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

variable "gpu_type" {
  description = "NVIDIA GPU Accelerator Type (e.g. nvidia-l4, nvidia-tesla-a100, nvidia-h100-80gb)"
  type        = string
  default     = "nvidia-l4"
}

variable "gpu_count" {
  description = "Number of GPUs per instance"
  type        = number
  default     = 1
}

variable "machine_type" {
  description = "GCE Machine Type (e.g. g2-standard-8, a2-highgpu-1g)"
  type        = string
  default     = "g2-standard-8"
}

variable "network_id" {
  description = "VPC Network ID"
  type        = string
}

variable "subnet_id" {
  description = "VPC Subnet ID"
  type        = string
}

variable "instance_count" {
  description = "Target size of GPU instance group"
  type        = number
  default     = 1
}

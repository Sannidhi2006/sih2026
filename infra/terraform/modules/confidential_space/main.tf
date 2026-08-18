resource "google_service_account" "tee_enclave_sa" {
  account_id   = "tee-enclave-sa"
  display_name = "Confidential Space TEE Enclave Service Account"
  project      = var.project_id
}

resource "google_compute_instance" "confidential_enclave_node" {
  name         = "confidential-enclave-node"
  machine_type = var.machine_type
  zone         = var.zone
  project      = var.project_id

  # Enforce SMT = 0 (threads_per_core = 1) to mitigate side-channel / transient execution attacks
  advanced_machine_features {
    threads_per_core = 1
  }

  # Enable AMD SEV-SNP hardware memory encryption
  confidential_instance_config {
    enable_confidential_compute = true
    confidential_instance_type  = "SEV_SNP"
  }

  # Hardware hardening: vTPM, Secure Boot & CET Integrity Monitoring
  shielded_instance_config {
    enable_secure_boot          = true
    enable_vtpm                 = true
    enable_integrity_monitoring = true
  }

  boot_disk {
    initialize_params {
      image = "cos-cloud/cos-stable"
      size  = 50
      type  = "pd-ssd"
    }
  }

  network_interface {
    network    = var.network_id
    subnetwork = var.subnet_id
  }

  service_account {
    email  = google_service_account.tee_enclave_sa.email
    scopes = ["https://www.googleapis.com/auth/cloud-platform"]
  }

  metadata = {
    "tee-image-reference"          = var.enclave_image
    "tee-container-log-redirect"   = "true"
    "tee-restart-policy"           = "Always"
  }
}

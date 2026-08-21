resource "google_compute_instance" "milvus_standalone_node" {
  name         = "milvus-vector-node"
  machine_type = var.machine_type
  zone         = var.zone
  project      = var.project_id

  boot_disk {
    initialize_params {
      image = "cos-cloud/cos-stable"
      size  = 100
      type  = "pd-ssd"
    }
  }

  network_interface {
    network    = var.network_id
    subnetwork = var.subnet_id
  }

  metadata = {
    enable-oslogin = "TRUE"
  }
}

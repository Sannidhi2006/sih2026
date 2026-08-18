resource "google_compute_instance_template" "gpu_node_template" {
  name_prefix  = "gpu-inference-node-"
  machine_type = var.machine_type
  project      = var.project_id
  region       = var.region

  scheduling {
    on_host_maintenance = "TERMINATE"
    automatic_restart   = true
  }

  disk {
    source_image = "cos-cloud/cos-stable"
    auto_delete  = true
    boot         = true
    disk_size_gb = 100
    disk_type    = "pd-ssd"
  }

  guest_accelerator {
    type  = var.gpu_type
    count = var.gpu_count
  }

  network_interface {
    network    = var.network_id
    subnetwork = var.subnet_id
  }

  service_account {
    scopes = ["https://www.googleapis.com/auth/cloud-platform"]
  }

  metadata = {
    install-nvidia-driver = "True"
    enable-oslogin        = "TRUE"
  }

  lifecycle {
    create_before_destroy = true
  }
}

resource "google_compute_instance_group_manager" "gpu_pool_igm" {
  name               = "gpu-inference-igm"
  project            = var.project_id
  base_instance_name = "gpu-worker"
  zone               = var.zone
  target_size        = var.instance_count

  version {
    instance_template = google_compute_instance_template.gpu_node_template.id
  }
}

output "gpu_instance_group" {
  description = "Self-link of GPU instance group manager"
  value       = google_compute_instance_group_manager.gpu_pool_igm.instance_group
}

output "instance_template_id" {
  description = "ID of GPU instance template"
  value       = google_compute_instance_template.gpu_node_template.id
}

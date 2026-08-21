output "redpanda_endpoint" {
  description = "Private IP of Redpanda event streaming broker"
  value       = google_compute_instance.redpanda_node.network_interface[0].network_ip
}

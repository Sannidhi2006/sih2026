output "milvus_endpoint" {
  description = "Private IP of Milvus instance"
  value       = google_compute_instance.milvus_standalone_node.network_interface[0].network_ip
}

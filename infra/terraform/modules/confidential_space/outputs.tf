output "enclave_instance_id" {
  description = "ID of confidential compute instance"
  value       = google_compute_instance.confidential_enclave_node.id
}

output "enclave_private_ip" {
  description = "Private IP of confidential enclave instance"
  value       = google_compute_instance.confidential_enclave_node.network_interface[0].network_ip
}

output "service_account_email" {
  description = "Service account email for TEE enclave"
  value       = google_service_account.tee_enclave_sa.email
}

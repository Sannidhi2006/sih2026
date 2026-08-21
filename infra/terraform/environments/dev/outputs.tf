output "dev_vpc_id" {
  description = "Dev VPC Network ID"
  value       = module.networking.network_id
}

output "dev_enclave_ip" {
  description = "Dev Confidential Space Enclave IP"
  value       = module.confidential_space.enclave_private_ip
}

output "dev_milvus_ip" {
  description = "Dev Milvus IP"
  value       = module.milvus_cluster.milvus_endpoint
}

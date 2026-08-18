output "prod_vpc_id" {
  description = "Prod VPC Network ID"
  value       = module.networking.network_id
}

output "prod_enclave_ip" {
  description = "Prod Confidential Space Enclave IP"
  value       = module.confidential_space.enclave_private_ip
}

output "prod_milvus_ip" {
  description = "Prod Milvus IP"
  value       = module.milvus_cluster.milvus_endpoint
}

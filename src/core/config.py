"""
src/core/config.py
=================
Pydantic Settings for cloud, enclave, database, and telemetry endpoints.
"""

from pydantic_settings import BaseSettings


class AppSettings(BaseSettings):
    app_name: str = "Self-Sovereign Socratic Engine"
    environment: str = "dev"
    gcp_project_id: str = "sih-socratic-engine"
    gcp_region: str = "us-central1"
    
    # Enclave / TEE
    tee_attestation_endpoint: str = "http://localhost:8080/attestation"
    expected_pcr0_hash: str = "0000000000000000000000000000000000000000000000000000000000000000"
    
    # Databases
    milvus_uri: str = "http://localhost:19530"
    redis_uri: str = "redis://localhost:6379/0"
    postgres_uri: str = "postgresql://socratic:password@localhost:5432/socratic_db"
    
    # Secrets
    digilocker_secret_key: str = "socratic_secret_key_123"

    model_config = {
        "env_file": ".env",
        "extra": "ignore",
    }


settings = AppSettings()

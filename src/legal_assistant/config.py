from pathlib import Path

def find_project_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent/"pyproject.toml").exists():
            return parent


BASE_DIR = find_project_root()
DATA_DIR = BASE_DIR/ "data"

# AWS Config
BUCKET_NAME = "kp-master-bucket"
INGESTION_PATH="test/"
EMBEDDING_MODEL = "amazon.nova-2-multimodal-embeddings-v1:0"
EMBEDDING_DIMENSIONS = 1024



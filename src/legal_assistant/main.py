from config import BUCKET_NAME, INGESTION_PATH
from ingestion.loader import load_documents
from ingestion.chunker import chunker
from ingestion.emdedder import embedder
from utils.aws_client import get_s3_client



def main():

    s3_client = get_s3_client()
    response = s3_client.list_objects_v2(
        Bucket=BUCKET_NAME,
        Prefix=INGESTION_PATH
    )

    pdf_files = [
        obj["Key"]
        for obj in response.get("Contents", [])
        if obj["Key"].lower().endswith(".pdf")
    ]

    print(embedder("My name is Krishna"))
    
if __name__ == "__main__":
    main()
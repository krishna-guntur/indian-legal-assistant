from ingestion.loader import load_documents
from ingestion.chunker import chunker
from ingestion.emdedder import embedder
from utils.aws_client import get_s3_client, get_opensearch_client
from pathlib import Path
import json
import time
import os
from dotenv import load_dotenv
load_dotenv()


def main():

    opensearch = get_opensearch_client()
    pages = load_documents(Path(r"D:\code\projects\indian-legal-assistant\data"))
    chunks = chunker(pages)
    
    
    for chunk in chunks:
        emdebbing = embedder(chunk.get("content"))
        time.sleep(1)
        embed_dict = {
            "chunk_id": chunk["chunk_id"],
            "source": chunk["source"],
            "page_number": chunk["page_number"],
            "content": chunk["content"],
            "embedding": emdebbing,
        }

    
        opensearch.index(
            index="legal-judgements",
            id=embed_dict["chunk_id"],
            body=embed_dict
        )       
        

if __name__ == "__main__":
    main()
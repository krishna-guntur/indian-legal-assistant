from pathlib import Path
from config import DATA_DIR
from ingestion.loader import load_documents
from ingestion.chunker import chunker
from ingestion.emdedder import embedder


def main():
        
    docs = load_documents(DATA_DIR)
    chunks = chunker(docs)
    embedding = embedder(chunks[0].get("content"))
    print(embedding)

if __name__ == "__main__":
    main()
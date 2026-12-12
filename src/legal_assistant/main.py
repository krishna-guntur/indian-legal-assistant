from pathlib import Path
from config import DATA_DIR
from ingestion.loader import load_documents
from ingestion.chunker import chunker
import json

def main():
        
    docs = load_documents(DATA_DIR)
    chunks = chunker(docs)
    with open(file="chunking_test.json", mode='w') as test_file:
        for chunk in chunks:
            json.dump(chunk, test_file, indent=4)

if __name__ == "__main__":
    main()
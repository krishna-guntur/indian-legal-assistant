from ingestion.loader import load_documents
from ingestion.chunker import chunker
from ingestion.emdedder import embedder
from ingestion.opensearch_ingestion import put_opensearch
from pathlib import Path

def main():

    
    pages = load_documents(Path(r"D:\code\projects\indian-legal-assistant\data"))
    
    chunks = chunker(pages)    
    
    for chunk in chunks:
        emdebbing = embedder(chunk.get("content"))        
        embed_dict = {
            "chunk_id": chunk["chunk_id"],
            "source": chunk["source"],
            "page_number": chunk["page_number"],
            "content": chunk["content"],
            "embedding": emdebbing,
        }

    put_opensearch(embed_dict)

    print("Processing completed.")             
        

if __name__ == "__main__":
    main()
import uuid

def chunker(pages: list) -> list:

    print("Chunking the loaded documents")
    if not pages:
        print("Empty list received")
        return []

    chunks = []

    for page in pages:
        words = page['content'].split()

        chunk_size = 500
        overlap = 50
        stride = chunk_size-overlap
        start = 0
        

        while start < len(words):
            end = start+chunk_size
            chunk_words = words[start:end]
            text = " ".join(chunk_words)

            chunk = {
                "chunk_id":str(uuid.uuid4()),
                "source": str(page["source"]).replace("D:\\code\\projects\\indian-legal-assistant\\data\\", ""),
                "page_number": page["page_number"],
                "content": text
            }

            chunks.append(chunk)
            start = end - stride

    return chunks
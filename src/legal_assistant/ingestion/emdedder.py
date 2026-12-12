import ollama

def embedder(query: str) -> list:

    response = ollama.embed(
        model="embeddinggemma-2:740m",
        input=query
    )

    embedding = response["embeddings"][0]

    return embedding
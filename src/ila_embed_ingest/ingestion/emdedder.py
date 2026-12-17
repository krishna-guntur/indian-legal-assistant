from ila_embed_ingest.utils.aws_client import get_bedrock_client
import json
import os
from dotenv import load_dotenv
load_dotenv()

def embedder(query: str) -> list:

    request_body = {
        "taskType": "SINGLE_EMBEDDING",
        "singleEmbeddingParams": {
            "embeddingPurpose": "GENERIC_INDEX",
            "embeddingDimension": int(os.getenv("EMBEDDING_DIMENSIONS")),
            "text": {
                "truncationMode": "END",
                "value": query
            }
        }
    }

    bedrock_client = get_bedrock_client()
    response = bedrock_client.invoke_model(
        modelId=os.getenv("EMBEDDING_MODEL"),
        body=json.dumps(request_body),
        accept="application/json",
        contentType="application/json"
    )

    response_body = json.loads(response["body"].read())

    embedding = response_body["embeddings"][0]["embedding"]

    return embedding
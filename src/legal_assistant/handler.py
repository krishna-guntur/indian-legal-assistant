import json
from urllib.parse import unquote_plus

from utils.aws_client import get_s3_client

from ingestion.chunker import chunker
from ingestion.emdedder import embedder
from ingestion.loader import load_pdf
from ingestion.opensearch_ingestion import put_opensearch

s3_client = get_s3_client()

def lambda_handler(event, context):

    try:
        for sqs_record in event["Records"]:
            s3_event = json.loads(sqs_record["body"])
            for s3_record in s3_event["Records"]:
                bucket = s3_record["s3"]["bucket"]["name"]
                object_key = unquote_plus(s3_record["s3"]["object"]["key"])

            response = s3_client.get_object(
                Bucket=bucket,
                Key=object_key
            )

            pdf_content = response["Body"].read()
            pages = load_pdf(pdf_content)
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

    except Exception:
        raise

    return {"statusCode": 200}
import boto3
from opensearchpy import OpenSearch, RequestsHttpConnection, AWSV4SignerAuth
import os
from dotenv import load_dotenv
load_dotenv()

aws_session = boto3.Session()

def get_s3_client():
    s3_client = aws_session.client("s3", region_name="us-east-1")
    return s3_client

def get_bedrock_client():
    embed_model = aws_session.client("bedrock-runtime", region_name="us-east-1")
    return embed_model

def get_opensearch_client():
    credentials = aws_session.get_credentials()
    OPENSEARCH_HOST = os.getenv("OPENSEARCH_HOST")
    REGION = (
        os.getenv("AWS_REGION_NAME")
        or os.getenv("AWS_REGION")
        or aws_session.region_name
        or "us-east-1"
    )
    OPENSEARCH_SERVICE = os.getenv("OPENSEARCH_SERVICE") or "es"

    auth = AWSV4SignerAuth(
        credentials=credentials,
        region=REGION,
        service=OPENSEARCH_SERVICE
    )

    opensearch_client = OpenSearch(
        hosts=[{"host": OPENSEARCH_HOST, 
                "port":443}],
        http_auth=auth,
        use_ssl=True,
        verify_certs=True,
        connection_class=RequestsHttpConnection
    )

    return opensearch_client

def move_to_processed(bucket: str, objectKey: str):
    s3_client = aws_session.client("s3", region_name="us-east-1")
    filename = objectKey.split("/")[-1]
    print(f"Moving {objectKey} to processed folder")
    processed_path = (
        os.getenv("PROCESSED_PREFIX")
        or os.getenv("PROCESSED_PATH")
        or "processed/"
    )
    destination_key = f"{processed_path}{filename}"

    s3_client.copy_object(
        Bucket=bucket,
        CopySource={
            "Bucket":bucket,
            "Key":objectKey
        },
        Key=destination_key
    )

    s3_client.delete_object(
        Bucket=bucket,
        Key=objectKey
    )

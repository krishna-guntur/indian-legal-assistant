import boto3
from opensearchpy import OpenSearch, RequestsHttpConnection, AWSV4SignerAuth
import os
from dotenv import load_dotenv
load_dotenv()

def get_s3_client():
    s3_client = boto3.Session.client("s3", region_name="us-east-1")
    return s3_client

def get_bedrock_client():
    embed_model = boto3.Session.client("bedrock-runtime", region_name="us-east-1")
    return embed_model

def get_opensearch_client():
    credentials = boto3.Session.get_credentials()
    OPENSEARCH_HOST = os.getenv("OPENSEARCH_HOST")
    REGION = os.getenv("AWS_REGION_NAME")
    OPENSEARCH_SERVICE = os.getenv("OPENSEARCH_SERVICE")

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
    s3_client = boto3.Session.client("s3", region_name="us-east-1")
    filename = objectKey.split("/")[-1]
    processed_path=os.getenv('PROCESSED_PATH')
    destination_key=f"{processed_path}{filename}"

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
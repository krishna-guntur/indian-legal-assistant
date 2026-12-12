import boto3

aws_session = boto3.Session(profile_name="dev")

def get_s3_client():
    s3_client = aws_session.client("s3", region_name="us-east-1")
    return s3_client

def get_bedrock_client():
    embed_model = aws_session.client("bedrock-runtime", region_name="us-east-1")
    return embed_model
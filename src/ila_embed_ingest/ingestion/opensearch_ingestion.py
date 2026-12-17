from ila_embed_ingest.utils.aws_client import get_opensearch_client

def put_opensearch(embed_dict: dict):

    opensearch = get_opensearch_client()

    opensearch.index(
                index="legal-judgements",
                id=embed_dict["chunk_id"],
                body=embed_dict
            )
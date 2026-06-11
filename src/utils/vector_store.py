from opensearchpy import OpenSearch
import logging

logger = logging.getLogger(__name__)

def get_opensearch_client():
    client = OpenSearch(
        hosts=[{'host': 'localhost', 'port': 9200}],
        http_compress=True,
        use_ssl=False,
        verify_certs=False,
        ssl_assert_hostname=False,
        ssl_show_warn=False,
    )
    return client

def create_index(index_name="paper_chunks"):
    client = get_opensearch_client()
    
    # This is the "Schema". We tell OpenSearch that 'embedding' is a vector.
    settings = {
        "settings": {"index": {"knn": True}},
        "mappings": {
            "properties": {
                "embedding": {
                    "type": "knn_vector",
                    "dimension": 384, # Size for 'all-MiniLM-L6-v2' model
                    "method": {
                        "name": "hnsw",
                        "space_type": "l2",
                        "engine": "nmslib"
                    }
                },
                "text": {"type": "text"},
                "metadata": {"type": "object"}
            }
        }
    }
    
    if not client.indices.exists(index=index_name):
        client.indices.create(index=index_name, body=settings)
        logger.info(f"Created index: {index_name}")
    else:
        logger.info(f"Index {index_name} already exists.")

if __name__ == "__main__":
    create_index()
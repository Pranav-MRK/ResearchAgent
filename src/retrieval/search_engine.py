from src.utils.vector_store import get_opensearch_client
from sentence_transformers import SentenceTransformer
import logging

# Set logging to only show important stuff
logging.basicConfig(level=logging.ERROR)

model = SentenceTransformer('all-MiniLM-L6-v2')
client = get_opensearch_client()

def retrieve_context(query: str, top_k: int = 2):
    # 1. Convert user question to vector
    query_vector = model.encode(query).tolist()
    
    # 2. Query OpenSearch using KNN
    search_query = {
        "size": top_k,
        "query": {
            "knn": {
                "embedding": {
                    "vector": query_vector,
                    "k": top_k
                }
            }
        }
    }
    
    response = client.search(index="paper_chunks", body=search_query)
    
    results = []
    for hit in response['hits']['hits']:
        results.append({
            "score": hit["_score"],
            "text": hit["_source"]["text"],
            "title": hit["_source"]["metadata"]["title"]
        })
    return results

if __name__ == "__main__":
    user_question = "Is Role of Ai increaseing in Agriculture?"
    context_chunks = retrieve_context(user_question)
    
    print(f"\n--- Top {len(context_chunks)} Matches ---")
    for i, res in enumerate(context_chunks):
        print(f"\nResult {i+1} (Score: {res['score']:.4f})")
        print(f"Source: {res['title']}")
        print(f"Content: {res['text'][:300]}...")
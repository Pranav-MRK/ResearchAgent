from src.ingestion.arxiv_scraper import fetch_papers
from src.ingestion.processor import process_pdf
from src.utils.vector_store import get_opensearch_client
from sentence_transformers import SentenceTransformer
import uuid

# 1. Load the "Brain" that turns text into numbers
model = SentenceTransformer('all-MiniLM-L6-v2')
client = get_opensearch_client()

def run_pipeline(topic: str):
    # Step A: Fetch metadata
    print(f"Searching for papers on: {topic}")
    papers = fetch_papers(topic, max_results=2)
    
    for paper in papers:
        # Step B: Convert PDF to Markdown
        print(f"Processing content for: {paper['title']}")
        markdown_text = process_pdf(paper['url'])
        
        # Step C: Create the Vector (Embedding)
        # For now, we embed the whole summary. Later we will chunk the text!
        vector = model.encode(paper['summary']).tolist()
        
        # Step D: Upload to OpenSearch
        document = {
            "embedding": vector,
            "text": markdown_text[:2000], # Taking a slice for now
            "metadata": {
                "title": paper['title'],
                "url": paper['url'],
                "source": "arxiv"
            }
        }
        
        client.index(index="paper_chunks", body=document, id=str(uuid.uuid4()))
        print(f"Successfully indexed: {paper['title']}")

if __name__ == "__main__":
    run_pipeline("AI in Agriculture soil health crop prediction")
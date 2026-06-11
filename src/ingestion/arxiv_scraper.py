import arxiv
import logging

# Setup logging so we can see what's happening (Production Standard)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def fetch_papers(query: str, max_results: int = 10):
    """Fetches papers from ArXiv API based on a search query."""
    client = arxiv.Client()
    search = arxiv.Search(
        query=query,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.SubmittedDate
    )
    
    results = []
    for result in client.results(search):
        paper_data = {
            "title": result.title,
            "id": result.entry_id,
            "url": result.pdf_url,
            "published": result.published,
            "summary": result.summary
        }
        results.append(paper_data)
        logger.info(f"Fetched: {result.title}")
    
    return results

if __name__ == "__main__":
    # Test it with a query
    papers = fetch_papers("Agriculture AI")
    print(f"\nSuccess! Found {len(papers)} papers.")
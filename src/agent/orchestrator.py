import requests
import json
from src.retrieval.search_engine import retrieve_context

def generate_answer(question:str):
    # 1. Get the context from our OpenSearch Vector DB
    context_chunks = retrieve_context(question)
    # 2. Combine the chunks into one string
    combined_context = "\n\n".join([c['text'] for c in context_chunks])
    
    # 3. Create the prompt (The "Augmentation")
    prompt =f"""
    You are an AI Research Asistance. Use the provided context from research papers to answer the question.
    If the context doesn't contain the answer, say you don't know based on the provided papers.

    Context:
    {combined_context}
    
    Question: {question}
    
    Answer:     

    """
    # 4. Call Ollama (Running locally on your Mac)
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )
    return response.json()['response']

if __name__ == "__main__":
    q = "What are the core technical components of AnyRecon?"
    answer = generate_answer(q)
    print("\n--- AI RESEARCH ASSISTANT RESPONSE ---")
    print(answer)
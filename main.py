from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.agent.orchestrator import generate_answer
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Agri-AI Research Assistant")

# Enable CORS for React (Crucial for later!)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.get("/health")
def health_check():
    return {"status": "connected", "database": "opensearch_online"}

@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        # This triggers your RAG pipeline
        answer = generate_answer(request.message)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
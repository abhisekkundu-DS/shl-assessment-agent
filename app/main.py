from fastapi import FastAPI
from app.schemas import ChatRequest
from app.catalog_loader import load_catalog
from app.retrieval import CatalogRetriever
from app.recommender import RecommendationEngine

app = FastAPI()

catalog = load_catalog()
retriever = CatalogRetriever(catalog)
engine = RecommendationEngine(retriever)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(request: ChatRequest):
    messages = [m.dict() for m in request.messages]

    response = engine.chat(messages)

    return response
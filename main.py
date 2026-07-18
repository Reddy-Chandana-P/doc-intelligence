from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from api.routes import router

app = FastAPI(
    title="GenAI Document Understanding API",
    description="OCR + LLM pipeline for extracting structured insights from semi-structured documents.",
    version="1.0.0",
)

app.include_router(router, prefix="/api/v1/documents", tags=["Documents"])


@app.get("/health")
def health():
    return {"status": "ok"}

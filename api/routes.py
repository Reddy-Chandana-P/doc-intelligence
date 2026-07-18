import uuid
import os
import aiofiles
from fastapi import APIRouter, UploadFile, File, HTTPException
from models.schemas import UploadResponse, ProcessRequest, ExtractionResult, QueryRequest, QueryResponse
from core.pipeline import run_extraction, run_query

router = APIRouter()

UPLOAD_DIR = os.getenv("UPLOAD_DIR", "./uploads")
MAX_FILE_SIZE = int(os.getenv("MAX_FILE_SIZE_MB", 20)) * 1024 * 1024
ALLOWED_TYPES = {"application/pdf", "image/png", "image/jpeg", "image/tiff"}

# In-memory doc registry (replace with DB in production)
_doc_registry: dict[str, str] = {}


@router.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=415, detail=f"Unsupported file type: {file.content_type}")

    contents = await file.read()
    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File exceeds maximum allowed size.")

    doc_id = str(uuid.uuid4())
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    ext = os.path.splitext(file.filename)[1]
    dest = os.path.join(UPLOAD_DIR, f"{doc_id}{ext}")

    async with aiofiles.open(dest, "wb") as f:
        await f.write(contents)

    _doc_registry[doc_id] = dest
    return UploadResponse(doc_id=doc_id, filename=file.filename, message="Upload successful.")


@router.post("/process", response_model=ExtractionResult)
def process_document(req: ProcessRequest):
    file_path = _doc_registry.get(req.doc_id)
    if not file_path or not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Document not found.")

    try:
        return run_extraction(req.doc_id, file_path, req.extraction_fields)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/query", response_model=QueryResponse)
def query_document(req: QueryRequest):
    file_path = _doc_registry.get(req.doc_id)
    if not file_path or not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Document not found.")

    try:
        return run_query(req.doc_id, file_path, req.question)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

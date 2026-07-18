from pydantic import BaseModel, Field
from typing import Any


class UploadResponse(BaseModel):
    doc_id: str
    filename: str
    message: str


class ProcessRequest(BaseModel):
    doc_id: str
    extraction_fields: list[str] = Field(
        default=[],
        description="Specific fields to extract, e.g. ['invoice_number', 'total_amount']"
    )


class ExtractionResult(BaseModel):
    doc_id: str
    raw_text: str
    structured_data: dict[str, Any]
    confidence: str  # "high" | "medium" | "low"
    validation_notes: list[str] = []


class QueryRequest(BaseModel):
    doc_id: str
    question: str


class QueryResponse(BaseModel):
    doc_id: str
    answer: str

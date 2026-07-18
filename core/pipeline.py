from core.ocr import extract_text
from core.llm import extract_structured_data, answer_question
from core.validator import validate_extraction
from models.schemas import ExtractionResult, QueryResponse


def run_extraction(doc_id: str, file_path: str, fields: list[str]) -> ExtractionResult:
    """Full pipeline: OCR → LLM extraction → validation."""
    raw_text = extract_text(file_path)
    structured = extract_structured_data(raw_text, fields)
    confidence = structured.pop("confidence", "medium")
    notes = validate_extraction(structured, fields)

    return ExtractionResult(
        doc_id=doc_id,
        raw_text=raw_text,
        structured_data=structured,
        confidence=confidence,
        validation_notes=notes,
    )


def run_query(doc_id: str, file_path: str, question: str) -> QueryResponse:
    """Pipeline for free-form document Q&A."""
    raw_text = extract_text(file_path)
    answer = answer_question(raw_text, question)
    return QueryResponse(doc_id=doc_id, answer=answer)

import json
from openai import OpenAI
from typing import Any
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = os.getenv("OPENAI_MODEL", "gpt-4o")

EXTRACTION_SYSTEM_PROMPT = """You are a document intelligence assistant.
Extract structured data from the provided OCR text.
Always respond with valid JSON only — no markdown, no explanation.
If a field cannot be found, set its value to null.
Include a "confidence" key with value "high", "medium", or "low" based on text clarity."""


def extract_structured_data(raw_text: str, fields: list[str]) -> dict[str, Any]:
    """Use LLM to extract structured fields from OCR text."""
    field_list = ", ".join(fields) if fields else "all key information"
    user_prompt = f"""Extract the following fields: {field_list}

Document text:
\"\"\"
{raw_text[:8000]}
\"\"\"

Respond with JSON only."""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": EXTRACTION_SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0,
        response_format={"type": "json_object"},
    )

    return json.loads(response.choices[0].message.content)


def answer_question(raw_text: str, question: str) -> str:
    """Answer a free-form question about the document."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful document analyst. Answer questions based solely on the document text provided.",
            },
            {
                "role": "user",
                "content": f"Document:\n\"\"\"\n{raw_text[:8000]}\n\"\"\"\n\nQuestion: {question}",
            },
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content.strip()

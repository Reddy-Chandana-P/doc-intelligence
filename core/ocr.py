import pytesseract
from PIL import Image
from pdf2image import convert_from_path
from pathlib import Path


def extract_text(file_path: str) -> str:
    """Extract raw text from image or PDF using Tesseract OCR."""
    path = Path(file_path)
    ext = path.suffix.lower()

    if ext == ".pdf":
        pages = convert_from_path(file_path, dpi=300)
        return "\n\n".join(
            pytesseract.image_to_string(page, config="--psm 6") for page in pages
        )

    elif ext in {".png", ".jpg", ".jpeg", ".tiff", ".bmp"}:
        image = Image.open(file_path)
        return pytesseract.image_to_string(image, config="--psm 6")

    else:
        raise ValueError(f"Unsupported file type: {ext}")

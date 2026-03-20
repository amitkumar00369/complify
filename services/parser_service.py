import re
import json
import fitz
from docx import Document
from services.llm_service import call_llm


def is_structured(text: str):
    return any([
        "Certificate" in text,
        "Product" in text,
        "IEC" in text
    ])


def simple_parse(text: str):
    product = re.search(r"Product[:\- ]+([A-Za-z0-9 ]+)", text)
    standard = re.search(r"(IEC\s?\d+)", text, re.IGNORECASE)

    return {
        "product": product.group(1).strip() if product else None,
        "standard": standard.group(1) if standard else None,
        "issuer": None
    }


def parse_with_llm(text: str):
    prompt = f"""
    Extract structured information from the text below and return JSON format.

    Text:
    {text}

    Output JSON:
    {{
      "product": "",
      "standard": "",
      "issuer": ""
    }}
    """

    result = call_llm(prompt)

    try:
        return json.loads(result)
    except:
        return {
            "product": None,
            "standard": None,
            "issuer": None,
            "error": "LLM parsing failed"
        }


def parse_text(text: str):
    parsed = simple_parse(text)

    # If structured enough → don't use LLM
    if parsed["product"] or parsed["standard"]:
        return parsed

    return parse_with_llm(text)


def extract_text_from_pdf(file):
    pdf = fitz.open(stream=file.file.read(), filetype="pdf")
    text = ""
    for page in pdf:
        text += page.get_text("text")
    return text


def extract_text_from_doc(file):
    doc = Document(file.file)
    return "\n".join([p.text for p in doc.paragraphs])
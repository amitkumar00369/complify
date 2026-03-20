from services.ocr_service import extract_text
from services.parser_service import parse_text
import os
from services.parser_service import extract_text_from_pdf, extract_text_from_doc
from services.ocr_service import extract_text_from_image
from services.embedding_service import generate_embeddings
from services.vector_service import store_vectors

async def process_image(file):
    text = extract_text(file)
    
    parsed_data = parse_text(text)

    return {
        "raw_text": text,
        "parsed": parsed_data
    }
    


async def process_file(file):
    filename = file.filename
    ext = filename.split(".")[-1].lower()

    # STEP 1: Extract text
    if ext in ["pdf"]:
        text = extract_text_from_pdf(file)
    elif ext in ["doc", "docx"]:
        text = extract_text_from_doc(file)
    elif ext in ["png", "jpg", "jpeg"]:
        text = extract_text_from_image(file)
    elif ext in ["txt"]:
        text = (await file.read()).decode()
    else:
        return {"error": "Unsupported file type"}

    # STEP 2: Chunk text
    chunks = split_text(text)

    # STEP 3: Embedding
    embeddings = generate_embeddings(chunks)
    # print("embeddings",embeddings)

    # STEP 4: Store in vector DB
    store_vectors(chunks, embeddings)

    return {
        "message": "Processed successfully",
        "chunks": len(chunks)
    }


def split_text(text, chunk_size=300):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunks.append(" ".join(words[i:i+chunk_size]))
    return chunks
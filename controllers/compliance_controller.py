from controllers.ingestion_controller import split_text
from services.embedding_service import generate_embeddings
from services.llm_service import call_llm
from services.vector_service import search

from services.promt import generate_answer
from services.rule_engine import run_compliance

def check_compliance(data):
    result = run_compliance(data)
    return result

def query_ai(data):
    # query = data["query"]
    print("query ----------",data['query'])
    query = data['query']
    # chunks = split_text(data['query'])
    embeddings = generate_embeddings(query)
    
    
    context_chunks = search(embeddings)
    context = " ".join(context_chunks)
    print("embeddings ----------",context)
    

    promt = generate_answer(context, data['query'])
    answer =  call_llm(promt)
    answer = answer.replace("\n", " ").strip()

    return {
        "query": query,
        "context": context_chunks,
        "answer": answer
    }
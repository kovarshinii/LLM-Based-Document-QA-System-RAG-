from fastapi import FastAPI
import numpy as np

from app.services.pdf_service import (
    extract_text,
    chunk_text
)

from app.services.embedding_service import (
    generate_embeddings
)

from app.services.retrieval_service import (
    create_faiss_index,
    search_query
)

from app.services.llm_service import (
    generate_answer
)

app = FastAPI()


@app.get("/")
def home():

    return {
        "message": "LLM QA System Running"
    }


@app.get("/ask")
def ask_question():

    pdf_path = "uploaded_docs/Activity 3.pdf"

    question = "What are the KPIs mentioned in the document?"

    # Extract text
    text = extract_text(pdf_path)

    # Chunk text
    chunks = chunk_text(text)

    # Create embeddings
    embeddings = generate_embeddings(chunks)

    # Create vector index
    index = create_faiss_index(embeddings)

    # Embed question
    query_embedding = generate_embeddings([question])

    # Search relevant chunks
    indices = search_query(
        np.array(query_embedding),
        index
    )

    # Retrieve chunks
    retrieved_chunks = []

    for idx in indices[0]:

        retrieved_chunks.append(chunks[idx])

    # Combine context
    context = " ".join(retrieved_chunks)

    # Generate answer
    answer = generate_answer(
        context,
        question
    )

    return {
        "question": question,
        "answer": answer
    }
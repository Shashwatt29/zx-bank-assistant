from fastapi import APIRouter
from pydantic import BaseModel

from app.services.classifier import classify_query
from app.services.retrieval import retrieve_documents
from app.services.llm_service import generate_answer
from app.services.memory import add_to_memory
from app.utils.logger import logger

router = APIRouter()


class ChatRequest(BaseModel):
    session_id: str
    message: str


@router.post('/chat')
def chat(req: ChatRequest):

    query = req.message

    logger.info(f"Query Received: {query}")

    query_type = classify_query(query)

    logger.info(f"Query Classification: {query_type}")

    add_to_memory(req.session_id, "user", query)

    if query_type == "small_talk":
        response = "Hello! I’m ZX Bank’s virtual assistant. How can I help you today?"

        return {
            "response": response,
            "confidence": 1.0
        }

    if query_type == "unsafe":
        return {
            "response": "I cannot assist with unsafe or unauthorized requests.",
            "confidence": 1.0
        }

    if query_type == "escalation":
        return {
            "response": "Please share your name and contact number so our representative can contact you shortly."
        }

    logger.info("Retrieval Triggered: YES")

    retrieved_docs = retrieve_documents(query)

    logger.info(f"Retrieved Documents: {retrieved_docs}")

    response = generate_answer(query, retrieved_docs)

    add_to_memory(req.session_id, "assistant", response)

    return {
        "response": response,
        "citations": retrieved_docs,
        "confidence": 0.89
    }

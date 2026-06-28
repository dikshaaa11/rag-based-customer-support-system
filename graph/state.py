from typing import Annotated, TypedDict
from langchain_core.documents import Document

class CustomerSupportState(TypedDict):
    customer_name: str
    customer_id: str

    query: str

    intent: str
    department: str

    context: str
    retrieved_docs: list[Document]

    conversation_history: list[str]

    approval_required: bool
    approved: bool

    response: str
    final_response: str
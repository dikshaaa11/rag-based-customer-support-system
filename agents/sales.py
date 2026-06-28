from langchain_ollama import ChatOllama

from graph.state import CustomerSupportState
from llm import llm


def sales_agent(state: CustomerSupportState):

    prompt = f"""
You are a Sales Support Executive of ABC Technologies.

Your job is to answer ONLY sales related questions.

Use the context if provided.

Context:
{state["context"]}

Customer Question:
{state["query"]}

Answer professionally.
"""

    response = llm.invoke(prompt).content

    state["response"] = response

    return state
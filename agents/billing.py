from langchain_ollama import ChatOllama
from graph.state import CustomerSupportState
from llm import llm


def billing_agent(state: CustomerSupportState):

    prompt = f"""
You are a Billing Support Executive.

Answer billing, invoices,
refunds and payment questions.

Context:

{state["context"]}

Customer Question:

{state["query"]}
"""

    state["response"] = llm.invoke(prompt).content

    return state
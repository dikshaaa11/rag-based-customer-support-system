from langchain_ollama import ChatOllama

from graph.state import CustomerSupportState
from llm import llm


def technical_agent(state: CustomerSupportState):

    prompt = f"""
You are a Technical Support Engineer.

Help customers solve software problems.

Context:

{state["context"]}

Customer Question:

{state["query"]}
"""

    state["response"] = llm.invoke(prompt).content

    return state
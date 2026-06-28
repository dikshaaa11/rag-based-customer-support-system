from langchain_ollama import ChatOllama

from graph.state import CustomerSupportState
from llm import llm


def account_agent(state: CustomerSupportState):

    prompt = f"""
You are an Account Support Executive.

Help with:

Password Reset

Account Activation

Profile Update

Login Issues

Context:

{state["context"]}

Customer Question:

{state["query"]}
"""

    state["response"] = llm.invoke(prompt).content

    return state
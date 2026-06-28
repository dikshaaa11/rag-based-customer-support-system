from langchain_ollama import ChatOllama
from graph.state import CustomerSupportState
from llm import llm
from rag.retriever import retriever
from memory.sqlite_memory import save_conversation
from memory.sqlite_memory import get_last_issue
def classify_intent(state: CustomerSupportState):

    prompt = f"""
        You are an intent classifier.

        Possible intents:

        Sales
        Technical
        Billing
        Account
        Memory

        Return ONLY one word.

        Customer Query:
        {state["query"]}
        """

    intent = llm.invoke(prompt).content.strip()

    state["intent"] = intent
    state["department"] = intent

    return state


def retrieve_documents(state: CustomerSupportState):

    docs = retriever.invoke(state["query"])

    state["retrieved_docs"] = docs
    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    state["context"] = context

    print("="*70)
    print("Retrieved Context")
    print(state["context"])
    print("="*70)

    return state


def save_memory(state):

    save_conversation(

        state["customer_name"],

        state["department"],

        state["query"],

        state["response"]

    )

    return state


def memory_node(state):

    previous = get_last_issue(

        state["customer_name"]

    )

    state["response"] = previous

    return state

def approval_node(state: CustomerSupportState):

    query = state["query"].lower()

    approval_keywords = [

        "refund",

        "cancel",

        "cancellation",

        "close account",

        "delete account",

        "compensation",

        "manager",

        "management"

    ]

    if any(

        keyword in query

        for keyword in approval_keywords

    ):

        state["approval_required"] = True

    else:

        state["approval_required"] = False

    return state

def human_approval(state):

    print()

    print("="*60)

    print("HUMAN APPROVAL REQUIRED")

    print("="*60)

    print(state["query"])

    choice = input(

        "\nApprove? (y/n): "

    )

    state["approved"] = (

        choice.lower() == "y"

    )

    return state

def supervisor(state):

    if state["approval_required"]:

        if state["approved"]:

            state["final_response"] = (

                state["response"]

                +

                "\n\n"

                "Approved by supervisor."

            )

        else:

            state["final_response"] = (

                "Your request has not been approved."

            )

    else:

        state["final_response"] = state["response"]

    return state
from langgraph.graph import StateGraph, END
from graph.state import CustomerSupportState
from graph.routing import (
    route_query,
    approval_route
)
from agents.sales import sales_agent
from agents.billing import billing_agent
from agents.technical import technical_agent
from agents.account import account_agent
from rag.retriever import retriever
from graph.nodes import (
    classify_intent,
    retrieve_documents,
    memory_node,
    supervisor,
    approval_node,
    human_approval,
    save_memory
)


workflow = StateGraph(CustomerSupportState)

workflow.add_node(
    "intent_classifier",
    classify_intent
)   
workflow.add_node(
    "retrieve",
    retrieve_documents
)
workflow.add_node("sales", sales_agent)

workflow.add_node("billing", billing_agent)

workflow.add_node("technical", technical_agent)

workflow.add_node("account", account_agent)

workflow.add_node("memory", memory_node)
workflow.add_node("save_memory", save_memory)
workflow.add_node("supervisor", supervisor)
workflow.add_node("approval",approval_node)
workflow.add_node("human",human_approval)

workflow.set_entry_point(
    "intent_classifier"
)

workflow.add_edge(
    "intent_classifier",
    "retrieve"
)

workflow.add_conditional_edges(
    "retrieve",
    route_query,
    {
        "sales": "sales",
        "billing": "billing",
        "technical": "technical",
        "account": "account",
        "memory": "memory",
        "supervisor": "supervisor"
    }
)
workflow.add_edge("sales","approval")
workflow.add_edge("billing","approval")
workflow.add_edge("technical","approval")
workflow.add_edge("account","approval")

workflow.add_conditional_edges(
    "approval",
    approval_route,
    {
        "human": "human",
        "supervisor": "supervisor"
    }
)
workflow.add_edge("human", "supervisor")
workflow.add_edge("supervisor", "save_memory")
workflow.add_edge("save_memory", END)
workflow.add_edge("memory", END)

graph = workflow.compile()


if __name__ == "__main__":

    query = "What are your pricing plans?"

    docs = retriever.invoke(query)

    print("="*60)

    print("Retrieved Documents")

    print("="*60)

    for i, doc in enumerate(docs, start=1):

        print(f"\nDocument {i}")

        print(doc.metadata)

        print(doc.page_content)

        print("-"*60)

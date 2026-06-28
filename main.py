from graph.graph import graph
from llm import llm

state = {

    "customer_name":"Sia",

    "customer_id":"103",

    "query":"What was my previous support issue?",

    "intent":"",

    "department":"",

    "context":"",

    "retrieved_docs":[],

    "conversation_history":[],

    "approval_required":False,

    "approved":False,

    "response":"",

    "final_response":""

}

result = graph.invoke(state)

print(result["final_response"])
print("Intent:",result["intent"] )


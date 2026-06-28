from graph.state import CustomerSupportState

def route_query(state: CustomerSupportState):

    intent = state["intent"]

    if intent == "Sales":
        return "sales"

    elif intent == "Technical":
        return "technical"

    elif intent == "Billing":
        return "billing"

    elif intent == "Account":
        return "account"

    elif intent == "Memory":
        return "memory"

    return "supervisor"


def approval_route(state: CustomerSupportState):

    if state["approval_required"]:
        return "human"

    return "supervisor"
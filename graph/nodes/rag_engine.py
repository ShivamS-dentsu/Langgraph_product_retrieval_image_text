from services.vector import retrieve_docs


def rag_node(state):
    context = retrieve_docs(state["user_input"])
    state["rag_context"] = context
    return state
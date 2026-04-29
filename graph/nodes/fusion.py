from services.llm import call_fusion_llm


def fusion_node(state):
    response = call_fusion_llm(
        state["user_input"],
        state.get("sql_results", []),
        state.get("rag_context", "")
    )

    state["final_response"] = response
    return state
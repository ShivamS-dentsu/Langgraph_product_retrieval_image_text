from services.llm import call_text_llm


def text_parser_node(state):
    filters = call_text_llm(state["user_input"])
    state["structured_filters"] = filters
    return state
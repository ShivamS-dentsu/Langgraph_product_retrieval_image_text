def intent_node(state):
    if state.get("image_url"):
        state["intent"] = "image_search"
    else:
        state["intent"] = "text_search"
    return state
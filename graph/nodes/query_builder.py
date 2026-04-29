def query_builder_node(state):
    filters = {}

    if state.get("image_features"):
        filters.update(state["image_features"])

    if state.get("structured_filters"):
        filters.update(state["structured_filters"])

    state["structured_filters"] = filters
    return state
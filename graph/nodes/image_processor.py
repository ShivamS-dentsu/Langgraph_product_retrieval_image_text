from services.llm import call_vision_llm


def image_processor_node(state):
    features = call_vision_llm(state["image_url"])
    state["image_features"] = features
    return state
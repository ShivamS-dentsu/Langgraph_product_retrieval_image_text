from langgraph.graph import StateGraph, END

from graph.states import GraphState

from graph.nodes.intent import intent_node
from graph.nodes.image_processor import image_processor_node
from graph.nodes.text_parser import text_parser_node
from graph.nodes.query_builder import query_builder_node
from graph.nodes.sql_engine import sql_node
from graph.nodes.rag_engine import rag_node
from graph.nodes.fusion import fusion_node


def build_graph():
    graph = StateGraph(GraphState)

    graph.add_node("intent", intent_node)
    graph.add_node("image", image_processor_node)
    graph.add_node("text", text_parser_node)
    graph.add_node("query_builder", query_builder_node)
    graph.add_node("sql", sql_node)
    graph.add_node("rag", rag_node)
    graph.add_node("fusion", fusion_node)

    graph.set_entry_point("intent")

    graph.add_conditional_edges(
        "intent",
        lambda state: state["intent"],
        {
            "image_search": "image",
            "text_search": "text"
        }
    )

    graph.add_edge("image", "query_builder")
    graph.add_edge("text", "query_builder")

    graph.add_edge("query_builder", "sql")
    graph.add_edge("sql", "rag")
    graph.add_edge("rag", "fusion")

    graph.add_edge("fusion", END)

    return graph.compile()
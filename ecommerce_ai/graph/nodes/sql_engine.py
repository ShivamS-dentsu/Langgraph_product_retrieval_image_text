from services.db import run_query

def sql_node(state):
    filters = state.get("structured_filters", {})

    results = run_query(filters)

    state["sql_results"] = results
    state["sql_query"] = str(filters)

    return state
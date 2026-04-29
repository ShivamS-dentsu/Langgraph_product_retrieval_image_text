from typing import TypedDict, Optional, Dict, Any, List


class GraphState(TypedDict):
    user_input: str
    image_url: Optional[str]

    intent: Optional[str]

    structured_filters: Dict[str, Any]
    image_features: Dict[str, Any]

    sql_query: Optional[str]
    sql_results: Optional[List]

    rag_context: Optional[str]

    final_response: Optional[str]
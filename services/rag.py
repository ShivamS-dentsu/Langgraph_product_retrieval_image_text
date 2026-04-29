def get_rag_context(query: str, products: list):
    if not products:
        return "No relevant products found."

    summaries = []
    for p in products[:3]:
        summaries.append(
            f"{p.get('name')} - {p.get('color')} - ₹{p.get('price')}"
        )

    return "Top matching products:\n" + "\n".join(summaries)
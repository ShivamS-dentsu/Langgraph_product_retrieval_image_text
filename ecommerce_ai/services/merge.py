def merge_filters(text_filters: dict, image_features: dict):
    merged = {}

    # Priority: text > image
    merged["category"] = text_filters.get("category") or image_features.get("category")
    merged["color"] = text_filters.get("color") or image_features.get("color")
    merged["size"] = text_filters.get("size")
    merged["price_max"] = text_filters.get("price_max")

    return merged
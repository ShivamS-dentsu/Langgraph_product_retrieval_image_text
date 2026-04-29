from supabase import create_client
import os

supabase = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY")
)

def run_query(filters):
    query = supabase.table("products").select("*")

    if filters.get("category"):
        query = query.ilike("category", f"%{filters['category']}%")

    if filters.get("color"):
        query = query.ilike("color", f"%{filters['color']}%")

    if filters.get("size"):
        query = query.eq("size", filters["size"])

    if filters.get("price_max"):
        query = query.lte("price", filters["price_max"])

    return query.limit(10).execute().data
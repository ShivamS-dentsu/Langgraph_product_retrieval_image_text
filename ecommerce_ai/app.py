from fastapi import FastAPI
from graph.graph_builder import build_graph
import os 

from fastapi.staticfiles import StaticFiles
from fastapi import UploadFile, File
import shutil


from services.llm import call_text_llm, call_vision_llm, call_fusion_llm
from services.db import run_query
from services.rag import get_rag_context
from services.merge import merge_filters

app = FastAPI()
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

graph = build_graph()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/query")
def query(payload: dict):
    user_query = payload.get("query")
    image_url = payload.get("image_url")

    # 🔹 Step 1: Text → filters
    text_filters = call_text_llm(user_query) if user_query else {}

    # 🔹 Step 2: Image → features
    image_features = call_vision_llm(image_url) if image_url else {}

    # 🔹 Step 3: Merge
    final_filters = merge_filters(text_filters, image_features)

    # 🔹 Step 4: SQL
    products = run_query(final_filters)

    # 🔹 Step 5: RAG context
    context = get_rag_context(user_query, products)

    # 🔹 Step 6: Final LLM response
    response = call_fusion_llm(user_query, products, context)

    return {
        "filters": final_filters,
        "products": products,
        "response": response
    }

@app.get("/")
def root():
    return {"message": "Ecommerce AI is running 🚀"}

@app.get("/test")
def test():
    from services.llm import call_text_llm
    print("TEST ENDPOINT HIT")
    return call_text_llm("black shirt under 2000 size M")



UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


from fastapi import UploadFile, File
import shutil
import os
from services.llm import call_vision_llm

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

from services.llm import call_vision_llm

@app.post("/image-features")
def image_features(payload: dict):
    image_url = payload.get("image_url")

    if not image_url:
        return {"error": "image_url is required"}

    print("IMAGE URL:", image_url)

    try:
        features = call_vision_llm(image_url)
    except Exception as e:
        return {"error": str(e)}

    return {
        "image_url": image_url,
        "features": features
    }


from fastapi.responses import HTMLResponse

@app.post("/query-ui", response_class=HTMLResponse)
def query_ui(payload: dict):
    result = query(payload)  # reuse your existing logic

    products = result["products"]

    html = "<h2>Products</h2>"

    for p in products:
        html += f"""
        <div style="margin:20px; border:1px solid #ccc; padding:10px">
            <img src="{p.get('image_url')}" width="150"/><br>
            <b>{p.get('name')}</b><br>
            Price: ₹{p.get('price')}<br>
            Color: {p.get('color')}
        </div>
        """

    return html
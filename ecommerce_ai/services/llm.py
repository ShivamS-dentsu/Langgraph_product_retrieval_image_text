import requests
import json
import re
from dotenv import load_dotenv
import os

load_dotenv()

# 🔐 ONLY URL from env (keep this dynamic)
CHAT_URL = os.getenv("CHAT_URL")


# ✅ HARD-CODED HEADERS (exact match from your TS code)
HEADERS = {
    "x-service-line": "cxm",
    "x-brand": "dentsu",
    "x-project": "aiassistant",
    "api-version": "v15",
    "Content-Type": "application/json",
    "Ocp-Apim-Subscription-Key": os.getenv("CHAT_API_KEY"),  # keep key secure
}


# 🔹 GENERIC LLM CALL
def call_llm(messages):
    payload = {
        "messages": messages
    }

    print("\n===== LLM REQUEST =====")
    print("URL:", CHAT_URL)
    print("HEADERS:", HEADERS)
    print("PAYLOAD:", json.dumps(payload, indent=2))

    response = requests.post(
        CHAT_URL,
        headers=HEADERS,
        json=payload,
        timeout=30
    )

    print("\n===== LLM RESPONSE =====")
    print("STATUS:", response.status_code)
    print("BODY:", response.text)

    if response.status_code != 200:
        raise Exception(f"LLM Error: {response.text}")

    return response.json()


# 📝 TEXT → FILTERS
def call_text_llm(query: str):
    messages = [
        {
            "role": "system",
            "content":  """
Extract filters as STRICT JSON.

Return ONLY ONE JSON object.
Do NOT return a list.
Do NOT use markdown.

Format:
{
  "category": "",
  "color": "",
  "size": "",
  "price_max": 0
}
"""
        },
        {
            "role": "user",
            "content": query
        }
    ]

    result = call_llm(messages)
    content = result["choices"][0]["message"]["content"]

    return safe_json_load(content)


# 📸 IMAGE → FEATURES
def call_vision_llm(image_url: str):
    messages = [
        {
            "role": "system",
            "content": """
Extract clothing features as STRICT JSON.

Return ONLY ONE JSON object.
Do NOT return a list.
Do NOT use markdown.

Format:
{
  "category": "",
  "color": "",
  "material": "",
  "fit": "",
  "gender": ""
}
"""
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Analyze this clothing image"},
                {"type": "image_url", "image_url": {"url": image_url}}
            ]
        }
    ]

    result = call_llm(messages)
    content = result["choices"][0]["message"]["content"]

    return safe_json_load(content)


# 🧠 FINAL RESPONSE (SQL + RAG)
def call_fusion_llm(user_query, sql_results, rag_context):
    messages = [
        {
            "role": "system",
            "content": "You are a helpful ecommerce assistant. Combine product results with context and give a natural response."
        },
        {
            "role": "user",
            "content": f"""
User Query:
{user_query}

SQL Results:
{json.dumps(sql_results, indent=2)}

RAG Context:
{rag_context}
"""
        }
    ]

    result = call_llm(messages)
    return result["choices"][0]["message"]["content"]


def safe_json_load(text):
    import json
    import re

    try:
        # ✅ Remove markdown wrappers like ```json ```
        text = re.sub(r"```json|```", "", text).strip()

        data = json.loads(text)

        # ✅ If LLM returns list → take first item
        if isinstance(data, list):
            return data[0]

        return data

    except Exception:
        # ✅ Fallback: extract JSON object manually
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            return json.loads(match.group())

        raise Exception(f"Invalid JSON from LLM: {text}")
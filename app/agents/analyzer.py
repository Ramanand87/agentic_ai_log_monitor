import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

def analyze_error(message: str):

    prompt = f"""
You are an expert DevOps engineer.

Analyze the following error log and return ONLY JSON.

Error:
{message}

Return JSON in this format:
{{
  "error_type": "...",
  "severity": "Low | Medium | High",
  "suggested_fix": "...",
  "confidence": 0-100
}}

Return ONLY valid JSON. No explanation.
"""

    response = client.chat.completions.create(
        model="nvidia/nemotron-3-super-120b-a12b:free",
        messages=[
            {"role": "system", "content": "You are a DevOps expert."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        extra_body={"reasoning": {"enabled": True}}
    )

    # 🔥 API error check
    data = response.model_dump()
    if "error" in data:
        print("API Error:", data["error"])
        return {
            "error_type": "API Error",
            "severity": "Low",
            "suggested_fix": "Check API or model",
            "confidence": 50
        }

    try:
        # 🔥 safety check
        if not response.choices:
            return {
                "error_type": "NoResponse",
                "severity": "Low",
                "suggested_fix": "AI returned empty response",
                "confidence": 40
            }

        content = response.choices[0].message.content.strip()

        # 🔥 clean markdown properly
        if content.startswith("```"):
            content = content.strip("`")
            content = content.replace("json", "").strip()

        result = json.loads(content)

    except Exception as e:
        print("Parsing failed:", e)
        print("Raw output:", response.model_dump())

        result = {
            "error_type": "Unknown",
            "severity": "Low",
            "suggested_fix": "Check logs manually.",
            "confidence": 50
        }

    return result
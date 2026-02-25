import os
import json
from google import genai

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not set.")

client = genai.Client(api_key=GEMINI_API_KEY)


def synthesize_earnings(company, retrieved_chunks, mode="quick"):

    if not retrieved_chunks:
        return {"error": "No transcript chunks found."}

    context = "\n\n".join(retrieved_chunks)
    max_tokens = 1500 if mode == "quick" else 4000

    prompt = f"""
You are a professional equity research analyst.

Below are transcript excerpts from {company}'s earnings call.

Analyze them and produce a structured research summary.

Return ONLY valid JSON. No markdown. No explanation.

Transcript:
{context}

Required JSON structure:

{{
  "operational_risks": [],
  "macroeconomic_risks": [],
  "margin_commentary": "",
  "growth_drivers": [],
  "management_tone": "",
  "forward_guidance_direction": "",
  "overall_assessment": ""
}}
"""

    response = client.models.generate_content(
        model="gemini-1.5-pro-latest",
        contents=prompt,
        config={
            "temperature": 0.2,
            "max_output_tokens": max_tokens,
            "response_mime_type": "application/json",
        }
    )

    return json.loads(response.text)
import os
import base64
import json
from datetime import datetime
from dotenv import load_dotenv
from groq import Groq

# ✅ Load environment variables
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = Groq(api_key=GROQ_API_KEY)


def analyze_leaf_image(image_bytes):

    # Convert image to base64
    base64_image = base64.b64encode(image_bytes).decode("utf-8")

    prompt = """
You are an AI plant disease detection system.

Analyze the given plant leaf image and return STRICT JSON format:

{
  "plant_name": "Name of plant (e.g., Tomato, Potato, Mango, Rose)",
  "disease_detected": true/false,
  "disease_name": "name",
  "disease_type": "fungal/bacterial/viral/healthy",
  "severity": "Low/Moderate/High/None",
  "confidence": number_between_70_and_99,
  "symptoms": ["symptom1", "symptom2"],
  "possible_causes": ["cause1", "cause2"],
  "treatment": ["treatment1", "treatment2"],
  "explanation": "Explain why the model predicted this disease"
}

Return ONLY valid JSON.
"""

    try:
        response = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/png;base64,{base64_image}"
                            },
                        },
                    ],
                }
            ],
            temperature=0.2,
            max_tokens=800,
        )

        raw_output = response.choices[0].message.content

        # ✅ Extract JSON safely
        start = raw_output.find("{")
        end = raw_output.rfind("}") + 1

        if start != -1 and end != -1:
            json_string = raw_output[start:end]
            result = json.loads(json_string)
        else:
            raise ValueError("No valid JSON found in model response.")

        result["analysis_timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        return result

    except Exception as e:
        return {
            "plant_name": "Unknown",
            "disease_detected": False,
            "disease_name": "Error",
            "disease_type": "unknown",
            "severity": "None",
            "confidence": 0,
            "symptoms": [],
            "possible_causes": [],
            "treatment": [],
            "analysis_timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "explanation": f"Groq API Error: {str(e)}"
        }
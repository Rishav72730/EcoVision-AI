import os
import cv2
import json
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def detect_condition(cropped_image, material):

    prompt = f"""
    Analyze this waste object.

    YOLO detected material: {material}

    Identify the actual object, its material, and its visible condition.

    Verify the material independently using the image.
    Do not blindly trust the YOLO predicted material.

    Select material from:
    - BIODEGRADABLE
    - CARDBOARD
    - GLASS
    - METAL
    - PAPER
    - PLASTIC
    - Unknown

    If the object is food waste, fruit, vegetable,
    or vegetable peel, classify it as BIODEGRADABLE.

    For biodegradable food waste, suggest composting
    where appropriate and return an empty reuse_ideas list.

    If the material cannot be identified confidently,
    return Unknown.

    Provide a practical recommendation and 2-3
    object-specific reuse ideas if suitable for reuse.

    Rules:
    - Do not suggest food or drinking water storage.
    - Do not suggest unsafe or impractical reuse ideas.
    - Do not suggest reuse for broken or contaminated objects.
    - For damaged objects, provide safe disposal or recycling advice.
    - If uncertain, return Unknown.
    - Do not assume that visible cleanliness guarantees safety.
    - If not suitable for reuse, return an empty reuse_ideas list.
    - Do not suggest reuse involving fire, heat, or electricity.
    - Do not suggest cutting, drilling, or modifying sharp edges.
    - Suggest only safe, practical, and simple household reuse ideas.

    Return JSON with this structure:

    {{
        "object_name": "",
        "material": "",
        "condition": "",
        "recommendation": "",
        "reuse_ideas": []
    }}
    """

    try:

        success, encoded_image = cv2.imencode(
            ".jpg", cropped_image
        )

        if not success:
            raise ValueError("Image encoding failed")

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=[
                prompt,
                types.Part.from_bytes(
                    data=encoded_image.tobytes(),
                    mime_type="image/jpeg"
                )
            ],
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            )
        )

        result = json.loads(response.text)

        return result

    except Exception as e:

        print("Condition Detection Error:", e)

        return {
            "object_name": "Unknown",
            "material": "Unknown",
            "condition": "Unknown",
            "recommendation": "Unable to analyze this object.",
            "reuse_ideas": []
        }



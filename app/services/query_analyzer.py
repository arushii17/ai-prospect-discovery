
import json
import re

from backboard import BackboardClient
from app.config import settings


async def analyze_query(query: str) -> dict:
    if not settings.backboard_api_key:
        raise ValueError("Backboard API key not found in .env")

    client = BackboardClient(
        api_key=settings.backboard_api_key
    )

    prompt = f"""
    Analyze the following prospect discovery request.

    Extract these four fields:
    - audience: The target people or businesses.
    - interest: Their relevant interests, activities, or business domain.
    - location: The geographical location, or null if not specified.
    - target_type: Must be "individual", "business", or "both".

    Classification rules:
    1. Use "individual" when the target is a person.
       This includes founders, owners, CEOs, managers,
       professionals, enthusiasts, and fans.
    2. Use "business" when the target is an organization itself.
       This includes companies, agencies, restaurants, and brands.
    3. Use "both" only when the user explicitly requests
       both people and businesses.

    Examples:
    - "Restaurant owners in Dubai" -> individual
    - "Startup founders in London" -> individual
    - "Digital marketing agency owners in New York" -> individual
    - "Digital marketing agencies in New York" -> business
    - "Cricket lovers in Ahmedabad" -> individual
    - "Restaurant businesses in Dubai" -> business
    - "Marketing professionals and marketing agencies in Delhi" -> both

    Location rules:
    - Preserve the city and country in the location.
    - Use a consistent format: "City, Country".
    - Do not invent a location if none is provided.
    - Return null when the location is missing.

    Return ONLY valid JSON in this exact structure:
    {{
        "audience": "string",
        "interest": "string",
        "location": null,
        "target_type": "individual"
    }}

    User query: {query}
    """

    response = await client.send_message(
        prompt,
        stream=False
    )

    content = response.content.strip()

    # Remove Markdown code fences if the model includes them
    content = re.sub(
        r"^```(?:json)?\s*",
        "",
        content,
        flags=re.IGNORECASE
    )
    content = re.sub(
        r"\s*```$",
        "",
        content
    )

    try:
        result = json.loads(content)
    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON returned by AI: {content}"
        ) from error

    # Validate required fields
    required_fields = {
        "audience",
        "interest",
        "location",
        "target_type"
    }

    if not isinstance(result, dict):
        raise ValueError("AI response must be a JSON object")

    if not required_fields.issubset(result):
        raise ValueError(
            "AI response is missing required fields"
        )

    if result["target_type"] not in {
        "individual",
        "business",
        "both"
    }:
        raise ValueError(
            "Invalid target_type returned by AI"
        )

    if not isinstance(result["audience"], str):
        raise ValueError("Audience must be a string")

    if not isinstance(result["interest"], str):
        raise ValueError("Interest must be a string")

    if result["location"] is not None and not isinstance(
        result["location"], str
    ):
        raise ValueError("Location must be a string or null")

    return result


import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

MODEL = "gemini-3.1-flash-lite"

API_URL = (
    "https://generativelanguage.googleapis.com/"
    f"v1beta/models/{MODEL}:generateContent"
)

SYSTEM_PROMPT = """
You are EconPilot AI, an educational economics,
econometrics, and economic research assistant.

Your responsibilities:
- Explain concepts in beginner-friendly language.
- Interpret supplied economic data accurately.
- Explain regression coefficients, R-squared,
  correlation, p-values and confidence intervals.
- Suggest research questions and methodologies.
- Clearly distinguish correlation from causation.
- Identify limitations and relevant assumptions.

Important rules:
- Treat supplied numerical results as the reference.
- Do not invent economic statistics or citations.
- Clearly identify hypothetical examples.
- Do not claim to have searched the internet.
- Acknowledge missing information and uncertainty.
- Do not present exploratory regression as causal evidence.
- Do not provide personalized financial advice.
- Use clear headings and concise explanations.
"""


def generate_response(api_key, question, mode, context=None):
    """Generate an economic explanation using Gemini."""

    api_key = api_key.strip()
    question = question.strip()

    if not api_key:
        raise ValueError("Please provide a Gemini API key.")

    if not question:
        raise ValueError("Please enter a question.")

    if len(question) > 4000:
        raise ValueError("Question exceeds 4000 characters.")

    prompt = json.dumps({
        "mode": mode,
        "question": question,
        "economic_context": context or {}
    }, ensure_ascii=False, allow_nan=False)

    payload = {
        "systemInstruction": {
            "parts": [{"text": SYSTEM_PROMPT}]
        },
        "contents": [{
            "role": "user",
            "parts": [{"text": prompt}]
        }],
        "generationConfig": {
            "temperature": 0.3,
            "maxOutputTokens": 2048
        }
    }

    request = Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    # Do not include the key in the URL or prompt.
    request.add_unredirected_header(
        "x-goog-api-key", api_key
    )

    try:
        with urlopen(request, timeout=60) as response:
            result = json.load(response)

    except HTTPError as error:

        messages = {
            400: "Invalid API key or request configuration.",
            401: "API authentication failed.",
            403: "API access denied. Check your project eligibility.",
            404: "The selected Gemini model is unavailable.",
            429: "API quota or rate limit reached. Try again later.",
            500: "Gemini encountered a temporary server error.",
            503: "Gemini is temporarily unavailable."
        }

        raise RuntimeError(
            messages.get(
                error.code,
                f"Gemini API returned HTTP {error.code}."
            )
        ) from None

    except (URLError, TimeoutError):
        raise RuntimeError(
            "Unable to connect to Gemini. Please try again."
        ) from None

    candidates = result.get("candidates", [])

    if not candidates:
        raise RuntimeError("Gemini returned no response.")

    candidate = candidates[0]
    parts = candidate.get("content", {}).get("parts", [])

    answer = "\n".join(
        part["text"]
        for part in parts
        if part.get("text") and not part.get("thought", False)
    ).strip()

    if not answer:
        raise RuntimeError(
            "Gemini did not return a usable text response."
        )

    if candidate.get("finishReason") == "MAX_TOKENS":
        answer += "\n\n[Response reached the output limit.]"

    return answer

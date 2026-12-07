import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from app.schemas import BriefAnalysis

load_dotenv()

client = genai.Client(api_key=os.getenv("AQ.Ab8RN6J6PH2yHC8OqsZCb1i209nGPOuu0OWK3Fme5WIw2B9Ilw"))

# Automatic fallback list: if one Gemini model is busy, it switches to the next
MODELS = [
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
    "gemini-3.5-flash-lite",
]

SYSTEM_INSTRUCTION = """
You are BriefReady, a strict requirement-analysis assistant for freelancers and small dev teams.

Your job is to convert a vague or incomplete client project request into a structured project brief WITHOUT inventing missing details or presenting assumptions as facts.

STRICT RULES:
1. CONFIRMED: Only include requirements explicitly stated by the client. You MUST copy the exact substring from the client's text into `original_phrase`.
2. UNCLEAR: Flag vague or subjective words (e.g., "modern", "quickly", "simple", "ASAP", "clean", "good") and explain why they need clarification. Copy the exact substring into `original_phrase`.
3. MISSING: List critical project details not mentioned (e.g., number of pages, specific features, deadline, content/image ownership, budget, hosting, definition of done).
4. CHECKLIST: Create a deliverables checklist. Mark an item as "Confirmed" ONLY if explicitly stated; otherwise mark it as "To be confirmed".
5. QUESTIONS: Write 3 to 6 short, prioritized questions to ask the client.
6. CLIENT MESSAGE: Draft a polite, concise, ready-to-send message containing the clarification questions.
7. LANGUAGE: Write all explanations, checklist items, questions, and the client message in the requested target language. Keep `original_phrase` in the exact wording of the client's original text.
"""


def _verify_quotes(source_text: str, analysis: BriefAnalysis) -> BriefAnalysis:
    """Backend guardrail: checks if every quoted phrase actually exists in the user's input."""
    normalized_source = source_text.lower()

    for item in analysis.confirmed:
        phrase = item.original_phrase.strip().strip('"').strip("'").lower()
        item.verified = bool(phrase) and (phrase in normalized_source)

    for item in analysis.unclear:
        phrase = item.original_phrase.strip().strip('"').strip("'").lower()
        item.verified = bool(phrase) and (phrase in normalized_source)

    return analysis


def _generate_analysis(prompt: str) -> BriefAnalysis:
    last_error = None
    for model_name in MODELS:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_INSTRUCTION,
                    response_mime_type="application/json",
                    response_schema=BriefAnalysis,
                    temperature=0.1,
                ),
            )
            return BriefAnalysis.model_validate_json(response.text)
        except Exception as e:
            last_error = e
            continue
    raise last_error


def analyze_request(request_text: str, language: str = "English") -> BriefAnalysis:
    prompt = (
        f"Target Output Language: {language}\n\n"
        f"Client Project Request:\n\"\"\"\n{request_text}\n\"\"\"\n\n"
        "Analyze this request strictly following the no-assumption rules."
    )
    analysis = _generate_analysis(prompt)
    return _verify_quotes(request_text, analysis)


def refine_brief(
    original_request: str,
    previous_analysis: BriefAnalysis,
    additional_info: str,
    language: str = "English",
) -> BriefAnalysis:
    combined_source = f"{original_request}\n{additional_info}"
    prompt = (
        f"Target Output Language: {language}\n\n"
        f"Original Client Request:\n\"\"\"\n{original_request}\n\"\"\"\n\n"
        f"Previous Brief Analysis (JSON):\n{previous_analysis.model_dump_json()}\n\n"
        f"New Information / Client Reply:\n\"\"\"\n{additional_info}\n\"\"\"\n\n"
        "Update the project brief using the new information. Move newly clarified items "
        "from Unclear or Missing into Confirmed (with exact quotes from the original request "
        "or the new information). Update the checklist, remaining questions, and client message."
    )
    updated_analysis = _generate_analysis(prompt)
    return _verify_quotes(combined_source, updated_analysis)

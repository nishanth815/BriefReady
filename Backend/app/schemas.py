from pydantic import BaseModel, Field
from typing import List, Literal

SupportedLanguage = Literal[
    "English",
    "Hindi",
    "Tamil",
    "Telugu",
    "Bengali",
    "Malayalam",
    "Spanish",
    "French",
    "German",
]


# --- Input Models (What Frontend sends to Backend) ---

class AnalyzeRequest(BaseModel):
    request_text: str = Field(..., min_length=3, max_length=5000)
    language: SupportedLanguage = "English"


class RefineRequest(BaseModel):
    session_id: str
    additional_info: str = Field(..., min_length=2, max_length=3000)
    language: SupportedLanguage = "English"


# --- Output Models (What Gemini & Backend return) ---

class ConfirmedItem(BaseModel):
    requirement: str = Field(..., description="Clear requirement explicitly stated by the client")
    original_phrase: str = Field(..., description="Exact quote copied from the client's request")
    verified: bool = Field(default=True, description="Set by backend quote-verification guardrail")


class UnclearItem(BaseModel):
    issue: str = Field(..., description="Why this requirement is ambiguous or needs clarification")
    vague_term: str = Field(..., description="The vague word or phrase used, e.g., 'modern', 'quickly'")
    original_phrase: str = Field(..., description="Exact quote copied from the client's request")
    verified: bool = Field(default=True, description="Set by backend quote-verification guardrail")


class ChecklistItem(BaseModel):
    deliverable: str = Field(..., description="Deliverable name, e.g., 'Website pages'")
    status: Literal["Confirmed", "To be confirmed"] = Field(
        ..., description="Confirmed only if explicitly stated; otherwise 'To be confirmed'"
    )


class BriefAnalysis(BaseModel):
    project_type: str = Field(..., description="Short project type, e.g., 'Website', 'Mobile App'")
    confirmed: List[ConfirmedItem] = Field(default_factory=list)
    unclear: List[UnclearItem] = Field(default_factory=list)
    missing: List[str] = Field(default_factory=list, description="Important missing decisions")
    questions: List[str] = Field(default_factory=list, description="Short, prioritized questions for the client")
    checklist: List[ChecklistItem] = Field(default_factory=list)
    client_message: str = Field(..., description="Polite, ready-to-send clarification message for the client")


class BriefResponse(BaseModel):
    session_id: str
    original_request: str
    language: str
    analysis: BriefAnalysis

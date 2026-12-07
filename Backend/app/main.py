import uuid
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import AnalyzeRequest, RefineRequest, BriefResponse
from app.ai_service import analyze_request, refine_brief

app = FastAPI(
    title="BriefReady API",
    description="Converts vague client project requests into structured, no-assumption briefs.",
    version="1.0.0",
)

# Allow React frontend (local + Vercel) to call this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # You can lock this to your Vercel URL before final submission
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Simple in-memory session store for conversational refinement
sessions: dict[str, dict] = {}


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "BriefReady Backend"}


@app.post("/api/analyze", response_model=BriefResponse)
def analyze_project_request(payload: AnalyzeRequest):
    cleaned_text = payload.request_text.strip()
    if not cleaned_text:
        raise HTTPException(status_code=400, detail="Project request cannot be empty.")

    try:
        analysis = analyze_request(
            request_text=cleaned_text,
            language=payload.language,
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to analyze project request: {str(e)}",
        )

    session_id = str(uuid.uuid4())
    sessions[session_id] = {
        "original_request": cleaned_text,
        "analysis": analysis,
        "language": payload.language,
    }

    return BriefResponse(
        session_id=session_id,
        original_request=cleaned_text,
        language=payload.language,
        analysis=analysis,
    )


@app.post("/api/refine", response_model=BriefResponse)
def refine_project_brief(payload: RefineRequest):
    session = sessions.get(payload.session_id)
    if not session:
        raise HTTPException(
            status_code=404,
            detail="Session not found. Please analyze a project request first.",
        )

    cleaned_info = payload.additional_info.strip()
    if not cleaned_info:
        raise HTTPException(status_code=400, detail="Additional info cannot be empty.")

    try:
        updated_analysis = refine_brief(
            original_request=session["original_request"],
            previous_analysis=session["analysis"],
            additional_info=cleaned_info,
            language=payload.language,
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to refine project brief: {str(e)}",
        )

    # Update session with the latest brief and combined context
    session["original_request"] = f"{session['original_request']}\n{cleaned_info}"
    session["analysis"] = updated_analysis
    session["language"] = payload.language

    return BriefResponse(
        session_id=payload.session_id,
        original_request=session["original_request"],
        language=payload.language,
        analysis=updated_analysis,
    )
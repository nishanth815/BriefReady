# 🚀 BriefReady – AI-Powered Project Brief Generator

**Transform unclear client requests into clear, concise and actionable project briefs.**

BriefReady is an AI-powered web application designed to help freelancers, developers and small development teams understand client requirements before starting a project.

It uses Google Gemini AI to analyse client requests, identify confirmed requirements, unclear instructions and missing information, and generate clarification questions and structured deliverables.

## 🎯 Problem Statement

Freelancers and development teams often receive incomplete project requirements from clients. Vague instructions and missing details can lead to misunderstandings, repeated changes, wasted time and additional development work.

BriefReady solves this problem by converting unstructured client requests into organised and actionable project briefs.

## ✨ Features

### 1. AI-Powered Requirement Analysis
- Analyse incomplete client project requests using Google Gemini.
- Identify confirmed requirements.
- Highlight unclear instructions.
- Detect missing project information.

### 2. Multilingual Support
- Supports English, Hindi and Tamil for analysis.
- Provides multilingual voice input.
- Converts speech into editable text.
- Allows users to review transcriptions before analysis.

### 3. Automatic Clarification Questions
- Generates relevant questions for clients.
- Identifies details that require further explanation.
- Helps prevent misunderstandings before development begins.

### 4. Deliverables Checklist
- Generates a structured checklist.
- Helps developers organise project requirements.
- Allows users to track deliverables.

### 5. Editable Client Messages
- Generates professional follow-up messages.
- Allows users to edit generated messages.
- Provides copy functionality for client communication.

### 6. Project History and User Profiles
- Google Sign-In authentication.
- Individual user profiles.
- Save and reopen previous project briefs.
- Compare different brief versions.

### 7. Conflict Detection
- Identifies contradictory client instructions.
- Highlights conflicting requirements.
- Helps developers request clarification before implementation.

### 8. Smart Task Manager
- Create tasks from project requirements.
- Add task names and descriptions.
- Assign deadlines.
- Set priorities: High, Medium and Low.
- Track progress: Pending, In Progress and Completed.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| AI Integration | Google Gemini API |
| Data Validation | Pydantic |
| Authentication | Google Sign-In |
| Frontend Hosting | Vercel |
| Backend Hosting | Render |
| Version Control | Git and GitHub |

## 🏗️ System Architecture

```text
             USER
               |
               v
       BRIEFREADY FRONTEND
        HTML, CSS, JavaScript
               |
               v
          FASTAPI BACKEND
             (Render)
               |
               v
        GOOGLE GEMINI API
               |
               v
       AI REQUIREMENT ANALYSIS
               |
       ---------------------
       |         |         |
       v         v         v
   Confirmed   Unclear   Missing
       |         |         |
       ---------------------
               |
               v
       PYDANTIC VALIDATION
               |
               v
       STRUCTURED JSON RESPONSE
               |
               v
        BRIEFREADY FRONTEND
               |
       ---------------------
       |         |         |
       v         v         v
    Questions Checklist  Client
                         Message
```

## 🔄 Application Workflow

1. User enters or dictates a client project request.
2. User selects the preferred analysis language.
3. Frontend sends the request to the FastAPI backend.
4. Backend communicates with Google Gemini.
5. Gemini analyses and classifies project requirements.
6. Backend validates the structured response.
7. BriefReady displays confirmed, unclear and missing requirements.
8. Users review clarification questions and the deliverables checklist.
9. Users edit and copy the generated client message.
10. Users can save briefs, compare versions and create tasks.

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks backend availability. |
| POST | `/api/analyze` | Analyses a new client project request. |
| POST | `/api/refine` | Updates an existing brief with additional client information. |

**API Documentation:** FastAPI Swagger UI is available at `/docs` on the deployed backend.

## 🚀 Deployment

BriefReady uses separate frontend and backend deployments.

- **Frontend:** Deployed using Vercel.
- **Backend:** Deployed using Render.
- **AI Service:** Integrated using Google Gemini API.

Add your actual deployment URLs below:

- **Live Website:** 
- **Backend API:**  
- **API Documentation:**  

## 🔐 Security and Reliability

- Protect API keys and credentials using environment configuration.
- Validate AI-generated responses using Pydantic.
- Verify quoted requirements against the original client request.
- Use individual Google-authenticated accounts.
- Identify unclear requirements instead of treating assumptions as confirmed.
- Include fallback model handling for temporary Gemini availability errors.

## 🛣️ Future Development Roadmap

1. **Expanded Language Support:** Add more regional Indian and international languages.
2. **Team Collaboration:** Allow multiple team members to review and manage shared project briefs.
3. **PDF and Word Export:** Allow users to download and share structured project briefs.
4. **Enhanced User Testing:** Improve the platform using feedback from real freelancers and developers.

## 👥 Team Ctrl Alt Elite

| Team Member | Role |
|---|---|
| Nishanth S V | Team Lead, Testing, Integration and Deployment |
| Naveen C | Backend Developer |
| Nihal Muhammed | Frontend Developer |
| Prateek Kumar Pandey | AI Integration and Analysis |

**Competition:** CodeAstra – Round 3

## 💡 Expected Impact

- Reduces misunderstandings between clients and developers.
- Identifies missing requirements before development.
- Improves project communication.
- Saves time spent on repeated clarification.
- Helps developers organise tasks and project deliverables.

## 📌 Our Vision

To make every project start with clear communication, well-defined requirements and a shared understanding between clients and developers.

---

**Built with ❤️ by Team Ctrl Alt Elite**

*BriefReady – Clear Requirements, Better Projects.*

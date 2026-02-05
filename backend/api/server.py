from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from backend.crew import crew

app = FastAPI(
    title="Startup Business Plan Generator API",
    version="1.0.0"
)

# ✅ ADD THIS BLOCK
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # Next.js frontend
    ],
    allow_credentials=True,
    allow_methods=["*"],        # allows POST, OPTIONS, etc.
    allow_headers=["*"],        # allows Content-Type
)

# -----------------------------
# Schemas
# -----------------------------
class BusinessPlanRequest(BaseModel):
    business_idea: str
    target_market: str
    budget: str


class BusinessPlanResponse(BaseModel):
    result: str


# -----------------------------
# Endpoint
# -----------------------------
@app.post("/api/generate-plan", response_model=BusinessPlanResponse)
def generate_business_plan(request: BusinessPlanRequest):
    result = crew.kickoff(
        inputs={
            "business_idea": request.business_idea,
            "target_market": request.target_market,
            "budget": request.budget,
        }
    )

    return BusinessPlanResponse(result=str(result))

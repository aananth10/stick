from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incoming payload model
class Idea(BaseModel):
    idea_name: str
    problem: str
    why_problem_exists: str
    target_audience: str
    market: str
    solution: str
    key_features: str
    uniqueness: str
    revenue_model: str
    expected_users: str
    region: str
    extra_notes: str | None = None

@app.post("/validate")
async def validate(idea: Idea):

    # 🚀 Your AI logic will go here (Gemini, Serper, Firecrawl)
    # But for now, return a working sample output for frontend

    result = {
        "summary": f"Your startup '{idea.idea_name}' solves an important problem in {idea.market}.",
        
        "scores": {
            "market_fit": 0.82,
            "competition_risk": 0.40,
            "revenue_potential": 0.75
        },

        "competitorList": [
            {"name": "Competitor A", "note": "Large presence but weak innovation"},
            {"name": "Competitor B", "note": "Strong app but limited geography"}
        ],

        "actions": [
            {
                "title": "Build MVP demo",
                "notes": "Start with core features only",
                "owner": "Founder",
                "due_date": "2025-12-15"
            },
            {
                "title": "Run market survey",
                "notes": "Target 100 respondents",
                "owner": "Marketing",
                "due_date": "2025-12-28"
            }
        ]
    }

    return result

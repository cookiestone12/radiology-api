
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Any, Dict

app = FastAPI()

class PreviousExam(BaseModel):
    case_id: str
    study_id: str
    text: str | None = None

class CurrentExam(BaseModel):
    case_id: str
    text: str | None = None

class Case(BaseModel):
    case_id: str
    current_examination: Dict[str, Any]
    previous_examinations: List[Dict[str, Any]]

class RequestModel(BaseModel):
    cases: List[Case]

class Prediction(BaseModel):
    case_id: str
    study_id: str
    predicted_is_relevant: bool

def simple_relevance(current_text: str, prev_text: str) -> bool:
    # lightweight heuristic baseline:
    # mark relevant if any overlap of key words
    if not current_text or not prev_text:
        return False
    c = set(current_text.lower().split())
    p = set(prev_text.lower().split())
    overlap = len(c.intersection(p))
    return overlap >= 2

@app.post("/predict")
def predict(req: RequestModel):
    results = []
    for case in req.cases:
        current_text = case.current_examination.get("text", "")
        for prev in case.previous_examinations:
            prev_text = prev.get("text", "")
            results.append({
                "case_id": case.case_id,
                "study_id": prev.get("study_id"),
                "predicted_is_relevant": simple_relevance(current_text, prev_text)
            })
    return {"predictions": results}
